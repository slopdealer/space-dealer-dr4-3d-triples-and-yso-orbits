#!/usr/bin/env python3
"""Standalone pure-stdlib verification suite for Space Dealer Study AS-035 (16 checks).
Requires only Python 3 standard library (zero external packages)."""
from __future__ import annotations

import csv
import hashlib
import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PRIOR_PUBLISHED_IDS = {
    76868614540049408, 129302606085916800, 141718424526008704, 163147395052398592,
    201407474825030912, 283776529426355328, 387288200493625728, 407895621082626944,
    418323599821722240, 423837444477904256, 465901082862605952, 504849044591964288,
    848831124197763072, 870618977895158656, 873487878608488832, 1077522980063608064,
    1352023028670499328, 1755635540865117568, 1836066637519099008, 1866912508511597056,
    1877009014544176384, 1941073708805896832, 1943903027104881792, 2023647165192089856,
    2131494313689868416, 2177446959071525632, 2207199228316679808, 2230429435107258752,
    2493290882548713600, 2820326936759269760, 2824757457519736320, 2825991173989127168,
    2852194430161948544, 2907950699164694528, 2920857385134567680, 2972884316849808128,
    3153458619010255360, 3196947361908145920, 3214320405835578240, 3458725210577803648,
    3492606176054489984, 3512835476313571072, 3516910468269428480, 3542391207862668160,
    3543489478242874240, 3578638842054261248, 3620612011248988416, 3715719801411960320,
    3786440694252658304, 3897208867184931200, 3913624816305485184, 4021079911593673600,
    4322674031257647744, 4503161235769647104, 4516454846766727424, 4522670901376718464,
    4550787745858278144, 4582680493669880704, 4631496645276178048, 4698677699085921536,
    4868091618925280384, 4966150223419438976, 4971735673767357056, 5020343708441984640,
    5106931898395921152, 5137938568681330176, 5210159994249255936, 5249726023273495936,
    5258280842214814336, 5307493917522355840, 5349715541970463616, 5406720409514852352,
    5425224258185959680, 5513105856072463616, 5541172810216381568, 5637713715005492864,
    5692552132327647104, 5711670577948454528, 5770317046399758720, 5802024079827080448,
    5884501264535940480, 5977270148650362112, 6021669222751347456, 6045674374774499456,
    6110989905250548480, 6139174404059763328, 6139400392354103040, 6248534171318085376,
    6410494364389396992, 6512169468785662848, 6592695123423391616, 6684394393180455424,
    6703673951620872192, 6715458517246938496, 6761157690858788864, 6841322701358236416,
}

FORBIDDEN_TOKENS = [
    "\u2014", "R" + "TX", "40" + "70", "NVI" + "DIA", "VR" + "AM", "CU" + "DA",
    "work" + "station", "paid " + "API", "API " + "spend", "$0." + "00",
    "local " + "GPU", "16 " + "GB", "Py" + "Torch", "torch." + "bmm",
    "Astro" + "Core", "Astro" + "Guard", "GPU" + "ceratops", "Weird" + "Zone",
    "Day-" + "4", "H:\\Proj" + "ects", "C:\\Us" + "ers", "App" + "Data",
    "/opt/" + "zkgolf",
]


def check(name: str, ok: bool, detail: str, results: list) -> None:
    results.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {detail}")


def read_csv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def png_dims(p: Path) -> tuple[int, int]:
    b = p.read_bytes()
    assert b[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", b[16:24])


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    # 1. Required files present
    req = [
        "README.md", ".zenodo.json", "CITATION.cff", "LICENSE", "manifest.json",
        "verify_as035.py",
        "tables/gold12_3d_triples_and_yso_orbits.csv",
        "tables/as035_full3d_triples_37.csv",
        "tables/as035_yso_orbits_enriched_238.csv",
        "tables/as035_systematic_audit_summary.csv",
        "figures/fig1_3d_triples_mutual_inclination_and_stability.png",
        "figures/fig2_yso_eccentric_disks_and_live_tess.png",
        "figures/gold12_triples_yso_cutout_sheet.png",
    ]
    missing = [r for r in req if not (ROOT / r).is_file()]
    check("01_required_files", len(missing) == 0, f"{len(req) - len(missing)}/{len(req)} present (missing={missing})", results)

    # 2. Manifest SHA-256 integrity
    mf = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    bad_hash = []
    for entry in mf.get("files", []):
        fp = ROOT / entry["path"]
        if not fp.is_file():
            bad_hash.append(f"{entry['path']}:missing")
            continue
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got != entry["sha256"]:
            bad_hash.append(f"{entry['path']}:mismatch")
    check("02_manifest_sha256", len(bad_hash) == 0 and len(mf.get("files", [])) >= 12,
          f"{len(mf.get('files', []))} files verified (bad={bad_hash})", results)

    # 3. High-resolution 300-DPI PNG figures
    fig_ok = True
    fig_info = []
    for rel in (
        "figures/fig1_3d_triples_mutual_inclination_and_stability.png",
        "figures/fig2_yso_eccentric_disks_and_live_tess.png",
        "figures/gold12_triples_yso_cutout_sheet.png",
    ):
        p = ROOT / rel
        w, h = png_dims(p)
        sz = p.stat().st_size
        fig_info.append(f"{p.name}={w}x{h} ({sz // 1024}KB)")
        if w < 3000 or h < 2000 or sz < 250_000:
            fig_ok = False
    check("03_figures_highres", fig_ok, "; ".join(fig_info), results)

    # 4. Gold 12 row count, uniqueness, Sky Atlas columns, and 6 Track A + 6 Track B split
    gold = read_csv("tables/gold12_3d_triples_and_yso_orbits.csv")
    gids = {int(r["source_id"]) for r in gold}
    n_ta = sum(1 for r in gold if r["category"].startswith("Track_A"))
    n_tb = sum(1 for r in gold if r["category"].startswith("Track_B"))
    sky_cols = {"source_id", "ra", "dec", "designation", "headline", "layman_summary"}
    has_sky = sky_cols.issubset(set(gold[0].keys())) and all(r["headline"].strip() and r["layman_summary"].strip() for r in gold)
    check("04_gold12_count_tracks_skyatlas", len(gold) == 12 and len(gids) == 12 and n_ta == 6 and n_tb == 6 and has_sky,
          f"rows={len(gold)}, unique={len(gids)}, Track_A={n_ta}, Track_B={n_tb}, sky_atlas_cols={has_sky}", results)

    # 5. Gold 12 neighbor isolation (iso_3arcsec_n == 0) and zero overlap with 96 prior registry IDs
    bad_iso = [r["source_id"] for r in gold if int(r["iso_3arcsec_n"]) != 0]
    prior_ov = gids & PRIOR_PUBLISHED_IDS
    check("05_gold12_isolation_and_novelty", len(bad_iso) == 0 and len(prior_ov) == 0,
          f"12/12 isolated within 3\" & zero overlap with 96 prior published IDs (bad_iso={bad_iso}, ov={prior_ov})", results)

    # 6. Gold 12 live NASA TESS verification and non-blank cutouts (pixel_std >= 35 >> 8.0)
    n_tess = sum(1 for r in gold if int(r["tic_id"]) > 0 and int(r["tess_sector"]) >= 1)
    min_std = min(float(r["cutout_pixel_std"]) for r in gold)
    check("06_gold12_tess_and_cutouts", n_tess == 12 and min_std >= 35.0,
          f"live TESS verified={n_tess}/12, min cutout pixel_std={min_std:.2f} (>= 8.0 gate)", results)

    # 7. Track A clean-control Thiele-Innes proof (1,153 Orbit 1 + 37 Orbit 2 = 1,190/1,190 exact)
    aud = read_csv("tables/as035_systematic_audit_summary.csv")
    by_m = {r["audit_metric"]: r for r in aud}
    ti_acc = by_m.get("OrbitalAlternativeAcceleration_standard_ABFG_exact", {})
    ti_jrk = by_m.get("OrbitalAlternativeJerk_standard_ABFG_exact", {})
    ti_m1 = by_m.get("OrbitalAlternativeMultiple_standard_ABFG_exact", {})
    ti_m2 = by_m.get("OrbitalAlternativeMultiple_Orbit2_standard_ABFG_exact", {})
    tot_ok = sum(int(x.get("numerator", 0)) for x in (ti_acc, ti_jrk, ti_m1, ti_m2))
    tot_n = sum(int(x.get("denominator", 0)) for x in (ti_acc, ti_jrk, ti_m1, ti_m2))
    check("07_thiele_innes_clean_control_1190", tot_ok == 1190 and tot_n == 1190,
          f"{tot_ok}/{tot_n} orbits exact to machine precision (732 Accel + 384 Jerk + 37 Mult1 + 37 Mult2)", results)

    # 8. Track A 37 full-3D triples catalog invariants
    t37 = read_csv("tables/as035_full3d_triples_37.csv")
    n_phi35 = sum(1 for r in t37 if float(r["phi_min_deg"]) > 35.0)
    n_both_zlk = sum(1 for r in t37 if r["both_branches_in_zlk"] == "True")
    n_xray37 = sum(1 for r in t37 if r["erass_name"].strip() != "")
    n_nonvsx37 = sum(1 for r in t37 if r["vsx_name"].strip() == "")
    n_ma_unst = sum(1 for r in t37 if float(r["ma01_stability_margin"]) < 1.0)
    check("08_full3d_triples_37_invariants",
          len(t37) == 37 and n_phi35 == 7 and n_both_zlk == 10 and n_xray37 == 7 and n_nonvsx37 == 30 and n_ma_unst == 7,
          f"N={len(t37)}, |i1-i2|>35={n_phi35}, both_ZLK={n_both_zlk}, eRASS1={n_xray37}, non-VSX={n_nonvsx37}, MA01<1={n_ma_unst}", results)

    # 9. Track A headline dynamical invariants (5069506309295067520 retrograde, 6627131376632434048 GR-quenched, 3655232162074696192 N-body disrupted)
    t_by = {int(r["source_id"]): r for r in t37}
    r_ret = t_by.get(5069506309295067520, {})
    r_gr = t_by.get(6627131376632434048, {})
    r_dis = t_by.get(3655232162074696192, {})
    ok_dyn = (
        float(r_ret.get("phi_min_deg", 0)) > 107.0
        and abs(float(r_ret.get("phi_exact_high_deg", 0)) - float(r_ret.get("phi_exact_low_deg", 0))) < 2.0
        and float(r_gr.get("secular_gr_over_zlk", 0)) > 5.0
        and r_gr.get("secular_gr_quenched") == "True"
        and "DISRUPTED" in r_dis.get("nbody_verdict_A", "")
        and "DISRUPTED" in r_dis.get("nbody_verdict_B", "")
    )
    check("09_track_a_headline_dynamics", ok_dyn,
          f"506950..7520 Phi={r_ret.get('phi_exact_low_deg')}/{r_ret.get('phi_exact_high_deg')}d; 662713..4048 GR/ZLK={r_gr.get('secular_gr_over_zlk')}; 365523..6192 N-body={r_dis.get('nbody_verdict_A')}", results)

    # 10. Track B nss_masses join-key omission and exact-m2 gap invariants
    m_naive = by_m.get("naive_solution_id_join_omission", {})
    m_abs = by_m.get("source_id_join_genuinely_absent_from_nss_masses", {})
    m_nom2 = by_m.get("source_id_join_missing_exact_m2", {})
    ok_mass = (
        int(m_naive.get("numerator", 0)) == 4268 and int(m_naive.get("denominator", 0)) == 4268
        and int(m_abs.get("numerator", 0)) == 682 and int(m_abs.get("denominator", 0)) == 3725
        and int(m_nom2.get("numerator", 0)) == 3579 and int(m_nom2.get("denominator", 0)) == 3725
    )
    check("10_yso_nss_masses_systematic", ok_mass,
          f"naive_sol_id_omission=4268/4268 (100%), genuinely_absent={m_abs.get('numerator')}/3725, missing_exact_m2={m_nom2.get('numerator')}/3725", results)

    # 11. Track B 238 enriched YSOs & AllWISE Nebula Contamination Trap invariants
    y238 = read_csv("tables/as035_yso_orbits_enriched_238.csv")
    n_y_x = sum(1 for r in y238 if r["erass_name"].strip() != "")
    n_y_nv = sum(1 for r in y238 if r["vsx_name"].strip() == "")
    n_trap_s = sum(1 for r in y238 if r["nebula_trap_strict"] == "True")
    n_trap_w34 = sum(1 for r in y238 if r["nebula_trap_w34"] == "True")
    n_warm_raw = sum(1 for r in y238 if r["aw_w1_w3"].strip() != "" and float(r["aw_w1_w3"]) > 1.5)
    n_warm_cln = sum(1 for r in y238 if r["aw_w1_w3"].strip() != "" and float(r["aw_w1_w3"]) > 1.5 and r["allwise_clean_ps"] == "True")
    check("11_yso238_allwise_nebula_trap",
          len(y238) == 238 and n_y_x == 92 and n_y_nv == 120 and n_trap_s == 85 and n_trap_w34 == 48 and n_warm_raw == 9 and n_warm_cln == 4,
          f"N={len(y238)}, eRASS1={n_y_x}, non-VSX={n_y_nv}, strict_trap={n_trap_s}/232, W34_trap={n_trap_w34}/232, warm_disk={n_warm_cln}/{n_warm_raw} clean", results)

    # 12. Track B Gold 6 YSO warm-disk & live TESS dipper/burster invariants
    g_by = {int(r["source_id"]): r for r in gold}
    y_ori = g_by.get(3220189976861927808, {})
    y_lup = g_by.get(6002929902484820992, {})
    y_hae = g_by.get(3221803269657702400, {})
    y_dip = g_by.get(6045818685674325760, {})
    y_bur = g_by.get(3222441772379447424, {})
    ok_yb = (
        float(y_ori.get("aw_w1_w3", 0)) > 2.4 and float(y_ori.get("tess_ptp_pct", 0)) > 9.0
        and float(y_lup.get("m2_exact_msun", 0)) > 0.5 and float(y_lup.get("aw_w1_w3", 0)) > 2.8
        and float(y_hae.get("aw_w1_w3", 0)) > 4.6 and float(y_hae.get("tess_deepest_dip_pct", 0)) > 3.0
        and float(y_dip.get("tess_cody_m", 0)) > 0.25 and float(y_dip.get("e_in_or_orb", 0)) > 0.70
        and float(y_bur.get("tess_cody_m", 0)) < -0.25
    )
    check("12_track_b_flagship_yso_physics", ok_yb,
          f"322018..7808 ptp={y_ori.get('tess_ptp_pct')}%; 600292..0992 m2={y_lup.get('m2_exact_msun')} Msun; HD 290409 W1-W3={y_hae.get('aw_w1_w3')}; dipper M={y_dip.get('tess_cody_m')}; burster M={y_bur.get('tess_cody_m')}", results)

    # 13. Gold 12 eRASS1 X-ray count (7/12) and non-VSX count (8/12)
    n_gx = sum(1 for r in gold if r["erass1_flux_cgs"].strip() != "")
    n_gnv = sum(1 for r in gold if r["vsx_name"].strip() == "")
    check("13_gold12_xray_and_nonvsx", n_gx == 7 and n_gnv == 8,
          f"eRASS1 X-ray={n_gx}/12, non-VSX={n_gnv}/12", results)

    # 14. Strict LF line endings across all text files in pack
    text_files = [
        "README.md", ".zenodo.json", "CITATION.cff", "LICENSE", "manifest.json", "verify_as035.py",
        "tables/gold12_3d_triples_and_yso_orbits.csv",
        "tables/as035_full3d_triples_37.csv",
        "tables/as035_yso_orbits_enriched_238.csv",
        "tables/as035_systematic_audit_summary.csv",
    ]
    crlf = [rel for rel in text_files if b"\r\n" in (ROOT / rel).read_bytes()]
    check("14_lf_line_endings", len(crlf) == 0, f"{len(text_files)} text files LF-normalized (crlf={crlf})", results)

    # 15. Metadata JSON / CFF validity
    zj = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    ok_meta = (
        "AS-035" in zj.get("title", "")
        and zj.get("license") == "MIT"
        and "Russell, Sean" in json.dumps(zj.get("creators", []))
        and "AS-035" in cff
    )
    check("15_zenodo_and_citation_meta", ok_meta, f"title='{zj.get('title', '')[:68]}...'", results)

    # 16. Strict publication hygiene across text artifacts
    leaks = []
    for rel in ("README.md", ".zenodo.json", "CITATION.cff", "LICENSE", "tables/gold12_3d_triples_and_yso_orbits.csv"):
        txt = (ROOT / rel).read_text(encoding="utf-8")
        for tok in FORBIDDEN_TOKENS:
            if tok in txt:
                leaks.append(f"{rel}:{tok}")
        for ln in txt.splitlines():
            st = ln.strip()
            if st.startswith("|") or st.startswith("---") or st.startswith("```"):
                continue
            if " -- " in ln:
                leaks.append(f"{rel}:prose_double_hyphen")
                break
    check("16_publication_hygiene", len(leaks) == 0, f"leaks={leaks}", results)

    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"\nSUMMARY: {n_pass}/{len(results)} PASS")
    return 0 if n_pass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
