# Decision log

*Plain language: every ruling that shapes OpenStorm US, who made it and when. The pipeline reads these decisions from the files named in each entry; this log is the human-readable record.*

| Date | Decision | By | Where it is applied |
|---|---|---|---|
| 2026-10-12 | Author block: Independent Researcher, Arlington, TX. Scope: US city and county governments; utilities and districts kept as a separate group. v1.0 = full census plus the 50 strongest publishers fully reviewed. Schema drafted from Esri LGIM storm naming plus the five key attributes. Code MIT, data CC BY 4.0. | Elorm (accepted suggested defaults) | `docs/BUILD_SPEC.md`, `AUTHORS.json`, `LICENSE` |
| 2026-10-15 | Outfalls carry material and diameter. | Elorm | `openstorm_qa/schema/openstorm_v1.json` (v1.0.0-rc1), `docs/SCHEMA_REVIEW.csv` |
| 2026-10-15 | The v1.0 set of 50 publishers is accepted as selected and locked. | Elorm | `data/processed/v1_locked.json`, `v1_selection.csv` |
| 2026-10-15 | Ditches are not counted as storm infrastructure. Channels, swales, laterals and privately owned assets are counted. Ditch-only layers are skipped; in mixed layers (ditches plus culverts) only the ditch features are removed. | Elorm | `code/025_layer_registry.py`, `data/processed/layer_registry.csv` |
| 2026-10-15 | Schema: all other fields, allowed values, scoring weights and tolerances kept as drafted (the defaults). | Elorm (accepted defaults) | `openstorm_qa/schema/openstorm_v1.json` (v1.0.0-rc1), `docs/SCHEMA_REVIEW.csv` |
| 2026-10-15 | Crosswalk for the 50 v1.0 publishers: drafted mappings accepted in bulk. Claude checked each mapping against the data first; a mapping is accepted only if the data does not contradict it, and where two fields compete for one target the one with more valid values is used. Mappings that failed the check are left unaccepted and listed. | Elorm (bulk accept); data checks by Claude | `data/processed/crosswalk/<geoid>.csv` (reviewer_note on every row), `docs/AUTO_CHECK_FLAGS.csv` |
| 2026-10-15 | Value maps: default rules. Coded-value domains published by each layer are decoded first. Material text is read by keyword (for example "Reinforced Concrete Pipe" = RCP). Condition words map Excellent/Very Good = 1, Good = 2, Fair = 3, Poor = 4, Very Poor/Failed/Critical = 5; numeric 1 to 5 is read as 1 = best (PACP direction). Numeric condition scales outside 1 to 5 are left unmapped because their direction is unknown. Undecoded numeric material codes count as missing. | Elorm ("go with default and what works best"); rules by Claude | `openstorm_qa/values.py`, `code/035_apply_review_defaults.py`, `data/processed/value_maps_v1.csv`, `data/processed/condition_scales.csv` |
| 2026-10-15 | Refinements found by the data check, under "what works best": (a) codes 888, 999, 8888, 99999 added to the numeric "not recorded" list; (b) PACP quick ratings (for example "3100") read by their first digit, "0000" = 1; (c) repeated values in a field literally named as the asset ID are kept as the ID and reported as a data-quality finding; (d) line layers of roads, curbs, fences, routes and watercourses are not counted as pipes; (e) underscores in layer names are read as spaces, so "Storm_Channel_Ditch" is caught by the ditch rule. Also fixed a bug: dates stored as ArcGIS timestamps between 1966 and 1973 were read as invalid. | Claude (rules), within Elorm's instruction | `openstorm_qa/values.py`, `openstorm_qa/crosswalk.py`, `code/025_layer_registry.py`, `code/035_apply_review_defaults.py` |
| 2026-10-15 | Further refinements under "what works best": (f) cross-section width or height fields (for example XSectionWidth) map to diameter, not shape; (g) a data-pattern pass maps an unmapped field when its values plainly are materials, install years or pipe sizes (for example PipeType = DIP/PVC/RCP), only where no accepted mapping exists for that attribute in that layer, and only for install years when the field name says built, installed or constructed. Every such mapping is listed in `docs/DATA_PATTERN_MAPPINGS.csv` (29 in v1.0). | Claude (rules), within Elorm's instruction | `openstorm_qa/crosswalk.py`, `code/035_apply_review_defaults.py` |
| 2026-10-15 | Condition fields on a 0 to 100 scale: 100 = best. Bins: 80-100 = 1, 60-79 = 2, 40-59 = 3, 20-39 = 4, below 20 = 5; -1 and 0 = not rated. Applied to 5 fields (Sioux Falls SD, Mercer Island WA, Minot ND and two layers of one other city). Round Rock TX's -3 to 6 scale stays unscored. | Elorm | `openstorm_qa/values.py` (SCALE_0_100), `code/035_apply_review_defaults.py`, `data/processed/condition_scales.csv` |
| 2026-10-15 | Two fixes found while preparing the checklist: (h) size fields whose name or alias says feet (for example "Height (ft)") are converted to inches; this corrected King County WA pipe sizes, which had been read 12 times too small; (i) a field is not accepted as diameter when most of its values carry many decimals (for example 71.844302), since nominal pipe sizes do not; this refused Addison TX `Size_1`. | Claude (rules), within Elorm's instruction | `openstorm_qa/crosswalk.py`, `code/035_apply_review_defaults.py` |
| 2026-10-19 | Author block: Elorm Adjoa Gomli, ORCID 0009-0004-8796-1214, Independent Researcher, Arlington, TX. | Elorm | `AUTHORS.json`, `CITATION.cff`, `LICENSE` |
| 2026-10-19 | Zenodo v1.0 contents (Option A): census, schema, crosswalk, value maps, scores, QA report and the code that rebuilds the harmonized data from each live portal; no copies of the cities' features (only Sioux Falls SD states a fully open license; Novi MI's terms restrict sale and marketing use). | Elorm (accepted recommendation) | `code/06_release.py`, `docs/SOURCE_TERMS.md` |
| 2026-10-19 | Provisional scores for the publishers outside the 50 are not released in v1.0; they come in v1.1 after review. | Elorm (accepted recommendation) | `code/06_release.py` |
| 2026-10-19 | Round Rock TX condition field (-3 to 6 scale) stays unscored in v1.0. | Elorm (accepted recommendation) | `data/processed/condition_scales.csv` |
| 2026-10-19 | Plan wording for the author's role: "every schema decision, and field-by-field QA on a random sample of the crosswalk, with automated data checks on every mapping." | Elorm (accepted recommendation) | profile plan (outside this repository) |
| 2026-10-19 | Reproducibility check: reviewed scores rebuilt from the raw backup in a fresh folder with no cached results; all 31 headline statistics and all 1,250 score cells match the release. | Claude (run at Elorm's request) | `docs/REBUILD_2026-10-19.txt` |
| 2026-10-20 | Novi MI terms are restricted, not open: "public domain" is qualified by "cannot be sold or used for marketing without the express written consent of the City of Novi". Of the 50 v1.0 publishers, 1 states a fully open license (Sioux Falls SD) and 5 state restrictions. Restriction wording now outranks open wording in the terms rule. No effect on the release, which carries no city features. | Elorm | `code/02_fetch_layers.py`, `data/processed/source_terms.csv` (elorm_decision), `docs/SOURCE_TERMS.md` |
| 2026-10-20 | Open conveyances (layers named as swales, bioswales, channels, open drains, canals, flumes or ditches) count as storm infrastructure, but pipe diameter does not apply to them: diameter is left out of their score (no credit, no penalty) and no width field is used as diameter. Judged by the layer's own name, not the service name. 19 layers among the 50. Found by Elorm's Part 3 check (King County swale width 20 ft scored as a 240 in pipe). | Elorm | `code/common.py` (is_open_conveyance), `code/04_score.py`, `openstorm_qa/score.py` (not_applicable), `code/035_apply_review_defaults.py` |
| 2026-10-20 | Data-pattern review: 27 of 29 kept; struck King County WA `Width` → diameter (swale widths) and Fuquay-Varina NC manhole `description` → material (general description field). | Elorm | `data/processed/crosswalk/C53033.csv`, `P3725300.csv` (REJECT rows), `docs/DATA_PATTERN_MAPPINGS_reviewed_2026-10-20.csv` |
| 2026-10-20 | For diameter, a height/rise field is preferred when it is filled at least 90% as often as the width field (schema: diameter = rise for non-round pipe). Where a city fills height only for its non-round pipes (Dublin OH, Norwalk CT), width is kept; see LIMITATIONS. | Claude (rule), within the schema definition | `code/035_apply_review_defaults.py` |
| 2026-10-20 | Verification: Part 2 (sources and terms) checked; Part 3: 13 records compared by hand with the live records, 12 match and the King County swale does not, which led to the open-conveyance rule (of the 15 checklist items, Pontiac had no record to check and the King County layer-count item was left blank; count corrected 2026-12-24, first logged as "15 records"); Part 4 (30 randomly sampled field mappings) all judged right. | Elorm | `docs/VERIFY_CHECKLIST.md` |
| 2026-10-20 | Reproducibility re-checked on the final numbers: all statistics and all 1,250 score cells match. | Claude (at Elorm's request) | `docs/REBUILD_2026-10-20.txt` |
| 2026-10-21 | Project summary (README and Zenodo description): the author's professional 154-word version, in `docs/SUMMARY.md`. The release build checks its numbers against `report/stats.json` and stops if they ever disagree. | Elorm | `docs/SUMMARY.md`, `README.md`, `code/06_release.py` |

## 2026-10-21: release approval and final build

- Elorm approved publication in her own words: "Publish it" (2026-10-21), after completing every verification checklist item.
- Draft stamps removed (`06_release.py --final`). Draft wording removed from LIMITATIONS, CODEBOOK, GLOSSARY, values.py, common.py, AUTHORS.json.
- Publish gate: the "[n" placeholder rule matched ordinary Python (`[None, None]`, `[n // 2]`); narrowed to the single letter n alone in square brackets. Draft-marker hits tolerated only in three places: the gate's own pattern list, `06_release.py` (defines the stamp), and two data files where the text is the publishers' own (a layer named "FINAL_DRAFT_FOR_PUBLIC_REVIEW"; a UK catalog entry whose copyright line still holds an "insert year" placeholder in square brackets).
- Release date, Zenodo DOI and GitHub URL are written into CITATION.cff only from the real values at deposit time (`06_release.py --final --date --doi --repo-url`), never invented.

## 2026-10-22: pre-publication double check (requested by Elorm)

- Every headline number recomputed independently from data/scores_v1.csv: all match report/stats.json and the summary.
- Scores reproduced from the release package alone: new script `code/restore_v1_review.py` puts the reviewed crosswalk and the 50-publisher set back where the pipeline reads them; re-scoring gave 1,250 of 1,250 cells identical. The download step was smoke-tested from the release folder.
- Schema label changed from 1.0.0-rc1 to 1.0.0 at release; content unchanged (confirmed by the identical re-score).
- pyproject.toml: PyPI name `openstorm-qa` checked free on 2026-10-22 (not yet uploaded). The publish gate now also scans .toml files.
- README: test count corrected (26 tests); release README gained "How to rebuild" and "Check your own layer".

## 2026-10-23: custodian field and new-user guide (Elorm)

- Elorm: "Maintained by should be mapped to custodian." New schema field `custodian` (who maintains the asset; may differ from the owner). Maintainer synonyms (maintby, maint_by, maintained_by) moved from `owner` to `custodian`; drafting rule added.
- Applied to the 50 v1.0 publishers: 17 rows previously accepted as owner (Fitchburg, Novi, Perris, Round Rock) are now CHANGE → custodian; 84 unaccepted suggestions re-targeted to custodian and left unaccepted. Full list: `docs/CUSTODIAN_CHANGES_2026-10-23.csv`. Other publishers' draft crosswalks are corrected at the v1.1 redraft.
- Scores unchanged (owner and custodian are not scored attributes): re-score gave an identical scores_reviewed.csv and stats.json.
- Release README gained a "Start here" guide (which file answers which question, how to read a score row and a crosswalk row). crosswalk_v1.csv gained `final_target` and `used_in_scores` columns. Glossary: removed a template sentence.

## 2026-10-23: v1.0.0 published

- Zenodo: https://doi.org/10.5281/zenodo.23608127 (version DOI); concept DOI 10.5281/zenodo.23608126. File openstorm-us-v1.0.0.zip, md5 27c934da808868ff2f98df678e836009 (matches the local build).
- GitHub: https://github.com/elormgomli/openstorm-us, release tag v1.0.0, identical to the Zenodo package.
- Practice record on sandbox.zenodo.org (625072) was reviewed before publishing.

## 2026-12-07: v1.0.1 correction

- Found while preparing the preprint: layer file names were cut to 90 characters, so layers of one service could overwrite each other (998 layers across the census; 38 at 10 of the 50). Elorm: "go ahead and fix it". File names made unique (`layer_base`), existing files renamed (`docs/LAYER_ID_RENAMES_v1.0.1.csv`), missing layers downloaded again on 2026-12-07.
- Recovered layers and the review state: the October crosswalk decisions for existing layers were kept unchanged (checked row by row); the recovered layers' fields were drafted and checked with the same rules as on 2026-10-15. In a duplicate tie the layer already used in v1.0 is kept.
- Layer review of the 50 (`docs/LAYER_REVIEW_v1.0.1.csv`): Elorm accepted the recommendations ("Go ahead with recommendations", 2026-12-07). Before applying them Claude re-checked each duplicate pair by shared locations and asset IDs; two recommendations were corrected (Round Rock culverts are not copies of its channels; Pueblo's CDOT culverts are separate assets) and Mercer Island's "Sewer Main" was confirmed sanitary (identical to the sanitary layer: asbestos-cement pipe, SS- node IDs). Result: 51 layers excluded at 21 publishers; recorded as `elorm_override` in `layer_registry.csv`.
- Census rules tightened to match: sanitary names and services, drainage-area polygons, plan layers, fencing, and copies with the same fields and counts within 1 percent. The rules reproduce all 24 non-copy exclusions of the hand review.
- Summary wording approved by Elorm: "1.8 million features", "about 90 percent", "15 of the 50".
- Schema scoring note corrected from "PROPOSED" to "accepted 2026-10-15" (content unchanged).

## 2026-12-15: reviewer-readiness checks (requested by Elorm)

- Added sensitivity checks (docs/SENSITIVITY.md). Connectivity at 1 m from the new script equals the published values exactly (validation). Ranking is robust to the connectivity distance (Spearman 0.975 to 0.996) and to dropping positional quality (0.984), less so to strong reweighting; individual mid-table ranks should not be over-read.
- Independent crosswalk check prepared (review_check/OpenStorm_US_crosswalk_check.docx: 50 used mappings and 20 unmapped fields drawn at random, seed 20261215); results to be reported when returned.
- 2026-12-15: summary wording kept as "published online by U.S. cities and counties" (Elorm; reverts a GitHub README edit of 2026-12-07 that read "for"). v1.0.1 restores "by" in the README on GitHub as well.

## 2026-12-16: v1.0.1 published

- Zenodo blocked automated uploads from Claude's network ("unusual traffic"), so Elorm created the new version in her browser, reserved DOI 10.5281/zenodo.25279083 and uploaded the package Claude built with it (md5 fa49b71b30ff49502ab3822ccbe2dd35, checked on the draft page). Published 2026-12-16; all-versions DOI 10.5281/zenodo.23608126.
- GitHub: v1.0.1 pushed on top of Elorm's README edit of 2026-12-07 (commit 5748e5c, tag v1.0.1, release marked latest). The README again reads "published online by".
- Both DOIs resolve through doi.org (checked 2026-12-16).

## 2026-12-24: v1.0.2 documentation corrections

A recheck of how the human checks are described, made while the author was writing the preprint, found four statements that overstated them. No data, mapping, rule or score changed.

- The 20 October hand check covered 13 records, not 15 (above).
- The v1.0.1 layer review of the 50 publishers: the layers were inspected and flagged by Claude, and the author accepted the recommendations on 7 December 2026 (`docs/LAYER_REVIEW_v1.0.1.csv`: 51 DROP and 24 KEEP marked "accepted recommendations"). LIMITATIONS 14 had said every layer "was reviewed by the author".
- The automated data check refuses 70 mappings in the v1.0.1 crosswalk (and accepts 13 with a warning); LIMITATIONS 15 had said 78. In October the check refused 64.
- README: "every crosswalk mapping is made and checked by the author" replaced; the mappings were drafted by code, checked automatically, accepted by the author in bulk and checked by hand on a sample.
- The files those statements point to (`AUTO_CHECK_FLAGS.csv`, `DATA_PATTERN_MAPPINGS.csv` and its 20 October review, `VERIFY_CHECKLIST.md`) are now in the release, without the raw sample values.

- `condition_scales.csv`: the 19 October Round Rock ruling (row above) is written into the file, whose `elorm_rule` column had been left blank; the column is renamed `decision`, and re-runs keep it (`code/035_apply_review_defaults.py`).

Decided by: Elorm ("generate the final corrections to be the V1.0.2" and "first option", 2026-12-24); found and written by Claude.
