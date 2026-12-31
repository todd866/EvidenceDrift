# Which improvements disappear when a trial changes its definition of response?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FSTUDY329.md). Please use public evidence only.

In adolescent depression Study 329, a patient going from 24 to 10 on the Hamilton depression scale qualifies under the primary response rule but misses a final-score threshold of eight. Someone moving from 14 to eight passes both. The first patient improved more on the scale. The second finished with fewer symptoms. Neither observation establishes who regained the ability to attend school or sustain relationships.

## The patients we can count without seeing their records

[Keller et al., Table 2](https://study329.org/wp-content/uploads/2015/02/Keller-et-al-329.pdf) reports the same last-observation-carried-forward denominators for both definitions. Each percentage has a unique integer solution. [Le Noury et al., Table 2](https://study329.org/wp-content/uploads/2015/09/Study-329-Final.pdf) independently reports the composite counts from the same trial. We use the inclusive cutoffs from both methods sections. The reanalysis table heading uses strict inequalities inconsistently with its methods.

| Week eight endpoint | Paroxetine /90 | Imipramine /94 | Placebo /87 | Paroxetine minus placebo |
|---|---:|---:|---:|---:|
| Final ≤8 or improvement ≥50% | 60 | 55 | 48 | +11.49 pp |
| Final ≤8 | 57 | 47 | 40 | +17.36 pp |
| Improvement ≥50% with final >8 | 3 | 8 | 8 | −5.86 pp |

The third row is the difference of nested sets, assuming identical records and scoring across endpoints. [Lean](Real.lean) checks the decomposition and proves that everyone in that row started at 18 or above for integer scores. The trial allowed baseline scores as low as 12. The stricter rule therefore removes a group defined partly by starting severity. All patients remain in the denominators. There is no estimate here of a treatment-by-severity interaction. The third row is defined after treatment.

## Two decisions matter

[Reconstruction](study329.py) uses unadjusted, two-sided Fisher tests for paroxetine versus placebo and Pearson tests across all three arms. These answer different questions. The published paper used investigator-adjusted pairwise models. The reanalysis applied an overall test first. The gate below illustrates the latter policy and is not a universal prerequisite for a planned contrast.

| Definition | Published pairwise p | Reconstructed pairwise p | Reconstructed three-arm p |
|---|---:|---:|---:|
| Composite | .11 | .1260 | .2726 |
| Final ≤8 | .02 | .0239 | .0518 |

Only the narrow pairwise result crosses .05 here. A three-arm likelihood-ratio test on that row gives .05042. Changing the category itself is a separate question. A direct Fisher comparison on the improvement-only row gives p=.1281. The change in significance does not establish a statistically detectable difference between definitions.

## What was known when?

[Jureidini et al., Box 1](https://study329.org/wp-content/uploads/2014/09/ClinicalTrials.pdf) trace the stand-alone threshold to April 1997, before the reported October 1997 unblinding. It was absent as a separate acute outcome in the October 1996 protocol they examined. They date the first documented K-SADS-L depressed mood item as an outcome to November 1998. First documentation cannot date an investigator's private decision. The original abstract highlights the favourable threshold. Both rows were published. Describing the threshold as invented after unblinding would misstate the chronology.

## Apply the same check to the reanalysis

Pearson tests from the reanalysis counts reproduce the observed-case and carried-forward results to two decimals (.13 and .27). Its multiple-imputation row prints 66/90, 66/94 and 61/87, yielding .863 from those counts versus .24 reported. The paper describes site effects, logistic regression and chained imputation. Collapsed counts cannot recover site-specific estimates or variance across imputations. Resolving this requires the fitted results or analysis files. Neither value crosses .05.
