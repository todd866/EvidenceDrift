# How much did repeated serum profiles help?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTWINCHECK.md). Please use public evidence only.

In a controlled replay, excluding the repeated profiles changed mean AUC by less than 0.007 for both models. **Changing the negative group moved one model from 0.995 to 0.336 with the very same positive samples.** The validation series were not independent, yet the composition of the comparison group mattered far more here.

This follows the [profile overlap audit](SERUMLINKS.md) of [GSE106817](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE106817) (A) and [GSE113486](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113486) (B). These are new experiments with simple models. The size of any bias in the published models remains unknown.

## Hold the validation samples fixed

For all 100 repetitions, use the same 33 ovarian carcinoma and 44 non-cancer profiles in B matched to the corresponding discovery classes in A. Train on 160 cases and 1,379 controls from A. Start with a random draw excluding every A–B match, then replace 33 cases and 44 controls with the corresponding profiles of the validation records. Both arms see the same counts and share the remaining training data. Each model uses all 2,565 measurements.

| Labels on the 77 pairs | Scoring rule | Matches included | Matches excluded | Mean paired change |
|---|---|---:|---:|---:|
| Recorded | Diagonal centroid | 0.99601 | 0.99459 | +0.00142 |
| Recorded | Nearest-neighbour margin | 1.00000 | 0.99342 | +0.00658 |
| Shuffled | Diagonal centroid | 0.48733 | 0.48193 | +0.00541 |
| Shuffled | Nearest-neighbour margin | 1.00000 | 0.48810 | +0.51190 |

The centroid weights differences of training means by inverse pooled within-class variance. The other score subtracts distance to the nearest case from distance to the nearest control. Both use the processed GEO scale. In the negative control, shuffle the labels of the 77 matched pairs together each repetition, preserving counts and assigning the same arbitrary label to both copies. All other labels remain unchanged. Nearest neighbours can retrieve the arbitrary labels perfectly. This establishes a capacity to memorise. It does not explain the high real-label performance after exclusion.

## Hold the fitted score fixed instead

Take the centroid from each exclusion arm. Score the same 33 B cases against four alternatives. Repeat with the 127 unused nonmatching A cases from that draw.

| Cases | 44 B controls | 1,336 unused A controls | 29 benign ovarian | 66 borderline ovarian |
|---|---:|---:|---:|---:|
| Fixed B | 0.995 | 0.949 | 0.336 | 0.406 |
| Unused A | 0.997 | 0.957 | 0.414 | 0.473 |

Each entry is a mean of within-draw AUCs. The held-out A controls have six sample-title prefixes. The 44 B controls represent only four. Weighting the unused A controls to those four prefix frequencies raises 0.949 to **0.991** for the fixed B cases. Scoring their matched A copies and the corresponding A control copies gives 0.995.

The standardisation was exploratory. Prefixes may reflect collection source, processing, recruitment or other differences. They do not identify causal mechanisms. The [original study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6192980/) describes different sample handling and difficulty separating ovarian masses. These small, repeatedly reused groups provide no independent population uncertainty estimate.

## What can a published AUC guarantee?

A separate calculation considers the earlier 40-case, 52-control reconstruction, conditional on the 52 female controls being selected. Only 7 × 8 = 56 of 2,080 pairs have neither endpoint matched to the specified discovery classes. Six of these seven positives match other ovarian categories elsewhere in A. Here “unseen” refers only to the specified classes.

| Full AUC rounded to three decimals | Minimum possible AUC on the 56 pairs |
|---|---:|
| 0.957 | 0 |
| 0.990 | 69/112 ≈ 0.616 |
| 1.000 | 110/112 ≈ 0.982 |

Count two points for a win and one for a tie. The other 2,024 pairs can supply at most 4,048 points. Subtract that ceiling from the smallest integer total consistent with rounding, and floor the result at zero. [Lean 4.36.0](UnseenPairs.lean) checks the arithmetic implications. These are single-score empirical bounds, inapplicable to averaged fold AUCs.

The bounds are attainable. For 0.957 put all eight unseen controls above the seven unseen cases. Four matched controls above all seven and a fifth above six give 90 inversions with the remaining comparisons correct. For 0.990 put two unseen cases below all eight unseen controls and a third below five and tied with one. For 1.000 allow a single inversion. In the latter two examples put matched cases highest and matched controls lowest.

[Replay code](twincheck.py) uses the sibling profile checker and the two pinned matrices in A, B order. NumPy 2.6.0, SciPy 1.18.1, one BLAS thread. The design compares replacing training rows, so the change includes any effects of which rows were displaced. It is not an estimate of clinical harm.
