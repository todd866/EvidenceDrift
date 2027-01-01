# Which extra count prevents the Berlin comparison from reversing?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBERLINTRIPLES.md). Please use public evidence only.

Keep the ten binary pair tables for five functioning domains. Add one number per group, the count crossing the physical, cognitive and social thresholds together. In these data this is enough to establish which group has more people affected in at least three domains as a proportion of the group. **None of the other nine triples works alone.** Two choices of five triples still permit reversal.

The [previous audit](BERLINCLINICAL.md) uses the [Berlin baseline data](https://doi.org/10.17632/wrhr5862cb.4) and [published functioning thresholds](https://pure.uva.nl/ws/files/48393817/1_s2.0_S0895435619307085_main.pdf#page=5). Scores below 83 physical, 58 role, 71 emotional, 75 cognitive and 58 social are flagged. The three-of-five question is ours. The records give 192/729 (26.3%) with breast cancer or DCIS versus 62/479 (12.9%) with other breast diseases, excluding fibroadenoma.

## How much additional information?

The physical–cognitive–social counts are 60 and 22 respectively. We varied the two counts independently within a stated error tolerance while keeping all single and pair counts exact. Alternatives in this table are feasible frequency tables, not further observations.

| Information retained with the pairs | Cancer/DCIS count | Other count | Difference in percentage points |
|---|---:|---:|---:|
| No triple | 122 | 95 | −3.10 |
| Exact selected triple | 153 | 79 | +4.49 |
| Within six in either group | 141 | 91 | +0.34 |
| Within seven, one reversing example¹ | 139 | 92 | −0.14 |

¹ The seven-count row demonstrates feasibility at 67 and 15. It does not require an optimality claim over the whole tolerance window. The error model concerns uncertainty in two reported overlaps. Changing individual questionnaire answers could also change the pair tables.

We tested all 1,024 subsets of the ten triples, retaining the same subset in both groups. The numbers protecting the direction were 0/1 for no triples, 1/10 for one, 17/45 for two, 81/120 for three, 193/210 for four, 250/252 for five and every subset of six or more. These are exhaustive choices on one dataset, not replication rates.

## Why this works

For each of the 32 possible binary patterns, [Lean](BerlinTriples.lean) checks a lower and an upper inequality on the indicator for three or more flags. Summing them with the observed singles and pairs and rounding the upper bound down gives a lower bound of 273 − 2t in the first group and an upper bound of 123 − 2u in the second, where t and u are the selected triple counts. Even with t as high as 66 and u as low as 16, 141/729 exceeds 91/479. Lean 4.37.1 verifies this implication conditional on the aggregate inequalities.

The [checker](berlintriples.py) verifies the inputs to those inequalities, searches the integer tables and checks candidate counts against all retained constraints. For each subset it either certifies separation using rational bounds or demonstrates reversal by integer examples. It prints no patient records.

This is a retrospective search. The winning triple may fail elsewhere and has no special causal status. If the sole question is already known, the simplest release is the three-of-five count itself. It answers both direction and magnitude. The triple exercise measures what can still be recovered when that count was omitted.
