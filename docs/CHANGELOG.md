# Changelog

## v1.0.2 (documentation correction, December 2026)

No field mapping, rule or score changed. Every file in `data/` is identical to v1.0.1 except `condition_scales.csv` (below). v1.0.2 corrects how the human checks are described, so that the documents state exactly what the author checked by hand and what was checked automatically or recommended by Claude.

- The October hand check compared 13 records with the publishers' live records (12 matched), not 15 (`docs/DECISIONS.md`).
- The v1.0.1 layer review: layers were inspected and flagged by Claude, and the author accepted the recommendations (LIMITATIONS 14).
- The automated data check refuses 70 mappings in the v1.0.1 crosswalk, not 78 (LIMITATIONS 15).
- README: the AI-assistance note no longer says every mapping was checked by the author.
- `data/condition_scales.csv`: the author's 19 October ruling on Round Rock TX (-3 to 6 scale stays unscored) is now written in the file; the column, blank in v1.0.0 and v1.0.1, is renamed from `elorm_rule` to `decision`. The field was already unscored, so no score changes.
- Added to the release: `docs/AUTO_CHECK_FLAGS.csv`, `docs/DATA_PATTERN_MAPPINGS.csv`, `docs/DATA_PATTERN_MAPPINGS_reviewed_2026-10-20.csv` (raw sample values removed) and `docs/VERIFY_CHECKLIST.md` (as completed on 20 October 2026).

## v1.0.1 (correction release, December 2026)

v1.0.1 corrects two problems found in v1.0.0 while the data were being prepared for a preprint. Every number in the summary was recomputed. Users of v1.0.0 should use v1.0.1.

**1. Overwritten layers (download error).** The harvest named each downloaded layer after its web address, cut to 90 characters. When one service held several layers behind a long address, they received the same file name and only one was kept. 998 layers across the census were affected, 38 of them at 10 of the 50 scored publishers (for example Doraville GA manholes and outfalls, Kalispell MT catch basins and outfalls). File names now carry a short hash of the full address (`code/common.py`, `layer_base`); existing files were renamed without changing their content (`docs/LAYER_ID_RENAMES_v1.0.1.csv`), and the missing layers were downloaded again on 7 December 2026. Two Kinston NC layers now require a login and could not be recovered.

**2. Layers that should not count.** A review of all 376 layers used for the 50 scored publishers (`docs/LAYER_REVIEW_v1.0.1.csv`, approved by the author on 7 December 2026) excluded 51 layers at 21 publishers: 27 second copies of the same network published in another service (confirmed by shared asset IDs, shared locations or equal pipe length), 13 sanitary-sewer layers, 7 drainage-area polygons typed as detention basins, 3 plan or project layers and 1 fencing layer. The layer rules for the rest of the census were tightened in the same way (`code/025_layer_registry.py`).

**Effect.** Scores of 24 of the 50 publishers changed; 26 are identical to v1.0.0. The scored set now holds 1.8 million features (v1.0.0: 1.9 million). Median pipe material completeness is 91 percent and diameter 89 percent (v1.0.0: 91 and 91); median install-year completeness is 18 percent (v1.0.0: 29). 15 of the 50 publishers report pipe condition (v1.0.0: 16; one condition field was in a sanitary layer) and 5 report inspection dates (unchanged). The census (804 publishers) is unchanged. Field mappings reviewed in October 2026 are unchanged; mappings for the recovered layers follow the same review rules.

**Added.** Sensitivity checks (`code/07_sensitivity.py`, `code/08_sensitivity_summary.py`, `docs/SENSITIVITY.md`): connectivity at 0.5 to 5 m, named-material share, and the ranking under other weightings. A release check that every kept layer has its own file (`code/check_harvest.py`).

**Other.** Limitations 10, 12, 14, 21 and 22 updated or added; the schema's scoring note now records that the weights were accepted; four new tests (30 in total).

## v1.0.0 (23 October 2026)

First release: https://doi.org/10.5281/zenodo.23608127
