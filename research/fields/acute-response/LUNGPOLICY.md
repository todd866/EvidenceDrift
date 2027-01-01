# Did the colon trial prediction result repeat in lung cancer?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLUNGPOLICY.md). Please use public evidence only.

**At 90 days the direction changed.** The expanded model predicted mortality better and scored better on adjusted treatment choice in the Veterans’ Administration lung cancer trial at ridge penalty 10. The [colon experiment](COLONPOLICY.md) had better prediction and a worse mean adjusted treatment score at that penalty. Reducing the lung penalty to 1 reversed the adjusted comparison. This is an exploratory test of a method in another population, with different predictors, drugs and endpoints.

## One trial in two packages

We matched all 137 records in [survival/veteran](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/veteran.html) to [MASS/VA](https://stat.ethz.ch/R-manual/R-devel/library/MASS/html/VA.html) in order. All eight fields agreed after translating cell types. The copies contribute one randomised comparison of 69 standard and 68 test assignments. They provide no independent replication.

At 90 days there were 31 recorded deaths on standard and 42 on test, with one and two earlier censorings respectively. For each horizon we refitted under every binary completion of earlier censorings. Each completion uses the same 40 five-fold partitions. We compare the means over partitions within a completion.

## What changes the answer?

The core logistic model uses age, prior therapy and time from diagnosis to randomisation. The expansion adds performance score and cell type. Both fit treatment interactions with only the core three. Negative differences favour expansion. The two right columns count completions where expansion has a higher estimated mortality under its decisions than the core model.

| Days | Ridge | Mean Brier difference range | Adjusted policy difference, percentage points | Adjusted worse | Unadjusted worse |
|---|---:|---:|---:|---:|---:|
| 60 | 10 | −0.081 to −0.076 | +0.34 to +0.35 | 2/2 | 0/2 |
| 90 | 1 | −0.096 to −0.076 | +0.31 to +0.95 | 8/8 | 0/8 |
| 90 | 10 | −0.093 to −0.078 | −0.95 to −0.12 | 0/8 | 6/8 |
| 90 | 100 | −0.042 to −0.035 | −0.11 to 0 | 0/8 | 0/8 |
| 180 | 10 | −0.037 to −0.021 | −0.50 to +0.90 | 92/128 | 53/128 |

The core omits an important prognostic measure by design. Moving performance score into the core in place of time from diagnosis reduced the 90-day prediction gain to 0.014–0.018 at penalty 10. The adjusted difference still favoured expansion across all eight completions.

At 90 days and penalty 10, counting early censorings as alive, the core selected test therapy for 7.9% of held-out assignments and the expansion for 3.1%. Both scored worse than always choosing standard on the adjusted estimate (+2.43 and +1.49 points). An expanded model without treatment interactions selected standard throughout and had lower Brier error than either (0.162 versus 0.258 and 0.165). Shuffling the extra features together within training and test subsets separately gave 0.265 with all interactions, compared with 0.164 for its unshuffled counterpart.

## How to read these scores

The [checker](lungpolicy.py) pins [veteran.csv](https://vincentarelbundock.github.io/Rdatasets/csv/survival/veteran.csv) and [VA.csv](https://vincentarelbundock.github.io/Rdatasets/csv/MASS/VA.csv). It uses training-fold standardisation and summed logistic loss with ridge on features and interactions only. Each rule picks lower predicted mortality, resolving ties to standard. Scores assume equal randomisation probabilities. For each arm the adjusted score is the common training-only main-effects prediction plus twice the observed residual when assigned that arm. The unadjusted score uses twice the observed outcome when assigned that arm and zero otherwise.

The score differences are estimates from a small reused sample. Completions have no probability weights, folds overlap, and the ranges omit sampling uncertainty. Disagreement between estimators on the same choices is a reason to withhold a clinical ranking. No model here was used to assign treatment.
