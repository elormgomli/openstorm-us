# Sensitivity of the v1.0.1 results

*Plain language: how much the ranking depends on choices a reviewer may question. Produced by `code/07_sensitivity.py` and `code/08_sensitivity_summary.py`; numbers in `data/sensitivity_summary.json`.*

## Other weightings of the four parts

| Weighting | Spearman vs published | Top 10 kept | Median score |
|---|---|---|---|
| equal weights (published) | 1.0 | 10 of 10 | 0.7653 |
| without positional quality | 0.984 | 8 of 10 | 0.6879 |
| attribute coverage x2 | 0.884 | 9 of 10 | 0.6762 |
| completeness x2 | 0.881 | 7 of 10 | 0.7793 |
| connectivity x2 | 0.94 | 6 of 10 | 0.7933 |
| attribute coverage only | 0.544 | 5 of 10 | 0.3338 |

Under 2,000 random weightings (uniform over all possible weights), the median Spearman correlation with the published ranking is 0.753 (5th percentile 0.496); the median publisher's rank varies over 28.5 places (5th to 95th percentile).

## Connectivity snapping distance

| Distance | Median connectivity | Spearman of overall ranking vs published (1 m) |
|---|---|---|
| 0.5 m | 0.8929 | 0.975 |
| 1.0 m | 0.9029 | 1.0 |
| 2.0 m | 0.9061 | 0.996 |
| 5.0 m | 0.9201 | 0.979 |

## Named material

Material coverage counts a material that is not one of the schema's named materials as OTHER. Counting only named materials, the median publisher records a material for 84.5% of pipes (any material: 91.3%); 17 publishers reach 90% (any material: 27).
