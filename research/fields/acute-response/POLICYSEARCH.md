# What survives a search for the best treatment rule?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPOLICYSEARCH.md). Please use public evidence only.

We fitted 12 treatment rules on one set of patients, selected a winner on a second and scored that frozen winner on a third. On average the apparent mortality advantage disappeared in both historical cancer trials. **With treatment labels shuffled, the selection step still produced apparent advantages of 3.91 and 7.76 percentage points.** The corresponding scores on separate patients were close to zero.

This experiment is our own. It illustrates an incentive to publish the winning score. It supplies no evidence about the original investigators’ choices.

## Same fitted rules, different patients

Each entry gives estimated mortality under the selected rule minus estimated mortality under a fixed reference, in percentage points. Negative favours the selected rule. The reference itself was always eligible. A win means a strictly lower estimated score, without a significance requirement.

| Trial and number of fitted alternatives | Selection | Separate evaluation | Selection wins | Wins on both |
|---|---:|---:|---:|---:|
| Colon, 1 | −0.73 | +0.67 | 112 | 32 |
| Colon, 4 | −1.22 | +1.30 | 176 | 41 |
| Colon, 12 | −1.67 | +1.49 | 223 | 56 |
| Lung, 1 | −0.51 | +0.67 | 69 | 10 |
| Lung, 4 | −1.51 | +1.63 | 159 | 36 |
| Lung, 12 | −3.05 | +2.32 | 252 | 62 |

Each row averages 400 comparisons including ties and reference selections. The same patients recur. We used 40 random five-fold partitions, rotating the two adjacent validation folds around each partition. Three folds trained the models. Each remaining fold took a turn selecting while the other evaluated. No refit followed selection. The 12 models plus reference produced a median of only six distinct assignment patterns across the two validation folds in each trial.

## What the arithmetic forces

Suppose rule i wins on A and rule j wins on B. Then A(i) + B(j) cannot exceed B(i) + A(j). Equality requires both to win on both sets, allowing ties. The [Lean proof](PolicySearch.lean) checks this for arbitrary integer scores, including fixed-point scores. The [checker](policysearch.py) checks the inequality numerically on every paired comparison. A fixed rule without selection has exactly zero mean gap by symmetry.

The inequality alone says nothing about the sign relative to the reference. Positive mean scores on separate patients are empirical estimates. These small overlapping samples cannot establish clinical harm.

## Controls and assumptions

* We shuffled treatment labels once per partition for 100 new label permutations per trial, preserving arm sizes and retaining outcomes and features. With 12 alternatives the colon scores were −3.91 then −0.01 points. The lung scores were −7.76 then +0.12. This control breaks the original assignment link. It is not a test of the actual trial treatment effect.
* Coding all early censorings as deaths instead of survivors gave −1.68 then +1.35 for colon and −3.26 then +2.50 for lung with 12 alternatives.
* Selecting and scoring by unadjusted inverse probability weighting gave −2.46 then +0.98 for colon and −6.68 then +2.63 for lung under the initial coding. Both estimators assume equal allocation probabilities for the two arms compared.

The [colon analysis](COLONPOLICY.md) uses 619 participants, day 1,095 and combination therapy as reference. The [lung analysis](LUNGPOLICY.md) uses 137 participants, day 90 and standard therapy. Each includes its source links and feature definitions. The checker reads their three pinned CSVs from one directory. Each training set fits core features with core treatment interactions, expanded features without interactions, expanded features with core interactions and expanded features with all interactions. We start with the first model at ridge 10, then all four at 10, then add all four at 1 and 100. The adjusted score uses a common expanded no-interaction model at penalty 10 for both arms, fitted only on training patients. The reference wins ties when selecting by score. These rules optimise mortality alone and were never used for care.
