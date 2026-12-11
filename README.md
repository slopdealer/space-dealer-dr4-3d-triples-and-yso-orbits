# Gaia DR4 Supplementary Multiple-Orbit Triples and Young-Star Binary Orbits: Mutual Inclinations, a Join-Key Note and an Infrared-Nebula Trap (AS-035)

Zenodo DOI (latest version): [10.5281/zenodo.24955449](https://doi.org/10.5281/zenodo.24955449)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Date:** 2026-12-07  
**License:** MIT  
**Full Paper:** https://slopdealer.com/research/papers/as-035/

> **Correction notice (9 December 2026).** 3 objects are relabelled after a SIMBAD re-check; prior designations are credited for 5 catalogued objects. See the [notice at the end of this file](#correction-notice-9-december-2026) and `tables/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Note (9 December 2026).** Some objects in this study have existing catalogue entries that the text does not mention. See [Further catalogue entries](#further-catalogue-entries-9-december-2026) below.

> **Standard checks notice (9 December 2026).** Notes are added for 2 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `tables/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 2 objects get a correction or a credit to earlier catalogue entries, with their status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `tables/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Overview

This open-data archive accompanies Space Dealer Astronomy Study AS-035, an all-sky Gaia Data Release 4 (DR4) study uniting two under-explored orbital frontiers:

1. **Track A (`gaiadr4.nss_multiple_orbits_supp`, 1,153 rows; 37 full-3D double-orbit triples):**
   - **Machine-Precision Clean Control (`1,190 / 1,190` orbits):** Direct Binnendijk Thiele-Innes inversion of `(A, B, F, G)` reproduces Gaia DR4 Campbell orbital elements (`semi_major_axis`, `inclination`, `pos_ascending_node`, `arg_periastron`) to `< 1.1e-12 deg` across all `1,153` Orbit 1 solutions (`732` `OrbitalAlternativeAcceleration`, `384` `OrbitalAlternativeJerk`, `37` `OrbitalAlternativeMultiple`) and all `37` Orbit 2 solutions, proving `nss_multiple_orbits_supp` is completely free of both the `B <-> F` transpose bug and the `Acceleration`/`Jerk` index-shift bug.
   - **3D Mutual Inclinations and Dynamics (`37` triples):** Evaluating exact spherical mutual inclinations across both 180-deg astrometric ascending-node branches reveals `10 / 37` triples formally inside the von Zeipel-Lidov-Kozai (ZLK) instability window (errors probably underestimated where outer periods exceed the DR4 time span) (`39.23 <= Phi <= 140.77 deg`), `7 / 37` with `|i_1 - i_2| > 35 deg`, `7 / 37` `eROSITA eRASS1` soft X-ray detections, and `30 / 37` absent from `AAVSO VSX`.
   - **Headline Dynamical Discoveries:**
     - Retrograde triple `DR4 5069506309295067520` (`31.55 d, e = 0.572` inside `3,273 d, e = 0.731`) exhibits a collapsed 1.7-deg ascending-node ambiguity (`Phi = 126.6 deg` or `128.3 deg`) and unquenched octupole ZLK pumping to `e_in = 0.85`.
     - Tight `2.450 d` `SB2` triple `DR4 6627131376632434048` (`0.92 + 0.84 M_sun` inside `2,252 d`, `Phi = 54.7` or `117.5 deg`) is shielded by 1PN General Relativistic apsidal precession (`GR / ZLK = 5.20`), quenching ZLK eccentricity surges from `e_max = 0.682` down to `0.303`, while live TESS Sector 68 photometry rules out deep eclipses (`< 0.03%`).
     - HD 128563 (Gaia DR4 3655232162074696192, G = 6.36) is the resolved 2+2 quadruple A 2227. Its two inner pairs have periods of 21.5 and 21.9 years and orbit each other in 594 years. The Gaia neighbour at 1.28 arcsec is component B. In our three-body integrations the compact 651-day and 1,892-day fit (period ratio 2.91, MA01 = 0.40) disrupts in 5.6 years for the prograde geometry and 85.8 years for the retrograde geometry (1.1 and 16.6 model outer orbits). The physical interpretation of the separate 1,089-day Gaia fit remains unresolved because the known pairs can perturb the measured motion. [Multiple Star Catalog identification](tables/catalogue_audit_20261211.csv)
     - Naked-eye southern stars `gamma Tuc` (`DR4 6492406743706907776`, `G = 3.89`, `22.8 pc`, `Phi = 46.5/131.5 deg`) and `nu Pic` (`DR4 5496149737501023616`, `G = 5.58`, `51.5 pc`, `t_k = 13.5 yr`) are resolved as X-ray-active 3D hierarchical triples.

2. **Track B (`vari_yso` cross-matched with `nss_two_body_orbit`, 4,268 rows / 3,725 unique YSOs):**
   - **The `nss_masses` Join-Key Trap and PMS Isochrone Gap:** Joining `nss_two_body_orbit` (`solution_id = 0x3c1523d0b0874041`) to `nss_masses` (`solution_id = 0x3c1523d0b0870021`, offset `Delta = -16,416`) on `(source_id, solution_id)` suffers a `100.0%` (`0 / 4,268`) silent null-join omission. Correcting the join key to `source_id` recovers `3,043 / 3,725` (`81.7%`) YSOs (`682` remain genuinely absent), yet `96.1%` (`3,579 / 3,725`) still lack an exact point-estimate companion mass `m_2` (`146 / 3,725 = 3.92%` receive exact `m_2`) and `97.4%` (`2,974 / 3,054`) of rows rely on main-sequence or giant evolutionary isochrones rather than pre-main-sequence tracks.
   - **The AllWISE W3/W4 Nebula Contamination Trap:** Across `232` AllWISE-matched enriched YSOs (`92` `eRASS1` X-ray detections, `120` non-VSX), `85 / 232` (`36.6%`) trigger strict artifact/nebula flags (`w3rchi2 > 5`, `cc_flags != '0000'`, or `ext_flg > 0`) and `48 / 232` (`20.7%`) trigger direct W3/W4 extended-nebula contamination. Inside the warm-disk regime (`W1 - W3 > 1.5`), `5 / 9` (`55.6%`) raw candidates are rejected as nebular impostors (`w3rchi2 = 8.9-214.4`, `ext_flg = 1-3`), isolating `4` pristine point-source warm-disk eccentric binaries (`w3rchi2 = 0.52-2.33`, `ext_flg = 0`).
   - **Live TESS Activity Confirmation:** Live NASA TESS photometry confirms `9.8%` peak-to-peak modulation (`P_rot = 6.34 d`) in known Orion young spectroscopic binary `DR4 3220189976861927808` (Kounkel et al. 2019), `3.2%` detached dips (`P = 2.27 d`) in Orion Herbig Ae binary `HD 290409` (`DR4 3221803269657702400`), `14.1%` dipper swings (Cody `M = +0.314`) plus a `+21%` flare in Upper Sco eccentric binary `EPIC 203354381` (`DR4 6045818685674325760`, `e = 0.731`), and classic accretion bursts (`M = -0.306`, `P_rot = 4.61 d`) in Orion X-ray binary `DR4 3222441772379447424`.

## Archive Contents

| Path | Description |
| --- | --- |
| `tables/gold12_3d_triples_and_yso_orbits.csv` | Gold 12 visually verified, isolated (`iso_3arcsec_n = 0`), live-TESS-confirmed flagship catalog (`6` Track A 3D Kozai-Lidov triples + `6` Track B clean YSO orbits) |
| `tables/as035_full3d_triples_37.csv` | All `37` full-3D double-orbit triples from `gaiadr4.nss_multiple_orbits_supp` with exact mutual inclination bounds, both 180-deg node branches, MA01 stability margins, secular octupole + 1PN GR integrations, and 3-body N-body verdicts |
| `tables/as035_yso_orbits_enriched_238.csv` | Enriched `238` Gaia DR4 YSO binary orbits with AllWISE `w3rchi2`/`w4rchi2`/`ext_flg`/`cc_flags` nebula-trap audit flags, recovered `source_id`-joined `nss_masses`, eRASS1 X-rays, and VSX status |
| `tables/as035_systematic_audit_summary.csv` | Summary audit table covering the `1,190`-orbit Thiele-Innes clean control, the `nss_masses` join-key and PMS isochrone audit, and the AllWISE W3/W4 nebula-trap rejection rates |
| `figures/fig1_3d_triples_mutual_inclination_and_stability.png` | 300-DPI Track A diagnostic figure: `(P_out/P_in, Phi)` stability map, machine-precision Thiele-Innes clean-control proof, and 1PN GR quenching vs. 3-body N-body disruption |
| `figures/fig2_yso_eccentric_disks_and_live_tess.png` | 300-DPI Track B diagnostic figure: all-sky 4,268 YSO `(P, e)` census, AllWISE `W1 - W3` vs. `w3rchi2` nebula trap, and 4 live NASA TESS light curves |
| `figures/gold12_triples_yso_cutout_sheet.png` | 300-DPI 12-panel `30" x 30"` optical/NIR sky cutout sheet (`LS-DR10`, `PS1-gri`, `DSS2-Red`, `2MASS-JHK`; `min pixel_std = 37.1`) |
| `verify_as035.py` | Standalone pure-Python-stdlib 16-check integrity and scientific invariant verification suite |
| `manifest.json` | LF-normalized SHA-256 checksum manifest of all archive files |

## Independent Verification

Run the zero-dependency verification script using any Python 3 interpreter:

```bash
python verify_as035.py
```

Expected output: `SUMMARY: 16/16 PASS`.

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 8 objects with a specific SIMBAD type or at least five references: **3** are already known in the literature as the same kind of object and are now listed as independent recoveries, not discoveries; **5** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. Objects marked as named in the original text were already identified by a prior designation in this paper; for those, only the catalogue label changes. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `3221803269657702400` | J052705.5+002508 | HD 290409 | Orion-type variable | 52 | **Known Object (Independent Recovery).** Already in the literature as Herbig Ae/Be star HD 290409, spectroscopic binary and TESS dipper (SIMBAD: HD 290409, 52 references). This row is an independent recovery, not a new discovery. Named in the original text as HD 290409. |
| `3220189976861927808` | J052702.0-013053 | 2MASS J05270195-0130533 | young stellar object | 18 | **Known Object (Independent Recovery).** Already in the literature as young stellar object SB in Orion, G8V+K4V binary (SIMBAD: 2MASS J05270195-0130533, 18 references). This row is an independent recovery, not a new discovery. |
| `6002929902484820992` | J153722.7-401800 | IRAS 15340-4008 | spectroscopic binary | 15 | **Known Object (Independent Recovery).** Already in the literature as Sco-Cen young star IRAS 15340-4008, Gaia DR3 SB and TESS dipper (SIMBAD: IRAS 15340-4008, 15 references). This row is an independent recovery, not a new discovery. |
| `6492406743706907776` | J231725.7-581407 | * gam Tuc | high proper-motion star | 172 | Status unchanged. Named in the original text as HD 219571. |
| `5496149737501023616` | J062255.7-562212 | * nu. Pic | eruptive variable | 63 | Status unchanged. Named in the original text as HD 45229. |
| `6045818685674325760` | J162627.9-262516 | UCAC4 318-090278 | young stellar object | 13 | Status unchanged. Named in the original text as EPIC 203354381. |
| `5069506309295067520` | J024551.2-275237 | TYC 6436-119-1 | star | 5 | Status unchanged. |
| `5868524535964325376` | J132437.7-614616 | 2MASS J13243778-6146160 | emission-line star | 5 | Status unchanged. |

## Further catalogue entries (9 December 2026)

The SIMBAD re-check recorded elsewhere in this file searched within 3 arcseconds of the Gaia 2016 position. That radius misses stars with large proper motions, and that re-check did not include the variable-star catalogues. A further check run on the same day found the additional entries below. The check searched SIMBAD at the year-2000 position of each star and matched positions against AAVSO VSX, the ASAS-SN variable star catalogue, the ZTF catalogue of periodic variables (Chen et al. 2020) and the Multiple Star Catalog (Tokovinin 2018).

Where the text above describes one of these objects as uncatalogued, new, absent from VSX or unclassified, this table supersedes that description. The measurements reported in this study are not changed by this section.

| Gaia DR4 source ID | Name used in this study | Existing entry | Catalogue | Listed type | Separation (arcsec) |
|---|---|---|---|---|---|
| `3222441772379447424` | J053818.8+005219 | Gaia DR3 3222441772379447424 | AAVSO VSX | YSO | 0.03 |
| `6492406743706907776` | J231725.7-581407 | MSC 23174-5814 (component A; gam Tuc) | Multiple Star Catalog | 3 components listed | 1.42 |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 2 objects of this study are affected: for **2** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `5496149737501023616` | J062255.7-562212 | Unchanged: Gold Discovery | A companion to nu Pic was previously suggested only by the proper motion anomaly of Kervella et al. (2019); it has a WDS entry (06229-5622), and the two orbits reported here are new. This position is in the Kostov et al. (2025, ApJS 279, 50) list of TESS targets selected by machine learning for possible eclipses; that list is not a catalogue of confirmed eclipsing binaries (corrected 11 December 2026). |
| `6002929902484820992` | J153722.7-401800 | Unchanged: Known Object (Independent Recovery) | The 34.8-day spectroscopic orbit of this young star was first published in Gaia DR3 (Gaia Collaboration, Arenou et al. 2023); Gaia DR4 adds the inclination and companion mass. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (orbit size significance 26.2 against 26.8 needed; parallax significance 504.9 against 575.5 needed; eccentricity error 0.042 against a maximum of 0.036), so it is a lower-confidence orbit. |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 2 objects get a correction or a credit to earlier catalogue entries, with their status unchanged.

Machine-readable copy: `tables/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `3655232162074696192` | HD 128563 | Not in the site catalogue | HD 128563 is the known quadruple system A 2227 in the Multiple Star Catalog (Tokovinin 2018): two close pairs, Aa,Ab with a 21.5 year orbit and Ba,Bb with a 21.9 year orbit, which orbit each other every 594 years at 1.3 arcsec; all four stars have been resolved. The 1.28 arcsec neighbour discussed in this study is component B, and the 2+2 quadruple left open here is already established. The 1,089 day Gaia DR4 orbit is not in the catalogue and is probably affected by the known pairs (Gaia DR3 RUWE 19), so it should not be read as a new companion. |
| `3222441772379447424` | J053818.8+005219 | Gold Discovery | Also listed as an ATLAS variable (Heinze et al. 2018) with a 2.14 day period, which differs from the 4.61 day period reported here. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the NASA TESS mission, with data from the Mikulski Archive for Space Telescopes (MAST); the eROSITA all-sky survey (eRASS1) on the Spectrum-Roentgen-Gamma mission; the WISE and NEOWISE missions, with data from the NASA/IPAC Infrared Science Archive; the Two Micron All Sky Survey; the Zwicky Transient Facility; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX); the Pan-STARRS1 surveys; the DESI Legacy Imaging Surveys; the All-Sky Automated Survey for Supernovae; the Multiple Star Catalog (Tokovinin). Earlier designations and papers for individual objects are credited in the tables and notes above.
