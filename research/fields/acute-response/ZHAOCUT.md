# Can a plasma test detect 99% of gastric cancers at the stated cutoff?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FZHAOCUT.md). Please use public evidence only.

[Zhao et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6817246/) report 99.0% sensitivity and 20.6% specificity for plasma hsa_circ_0000181. [Tan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6497823/#T0001) use that order. [Zhang et al., Table 1, reference 65](https://pmc.ncbi.nlm.nih.gov/articles/PMC11064260/#T1) give 21% sensitivity and 99% specificity. **The original paper's own subgroup statistics rule out 99% sensitivity under the high-ΔCq cancer-positive reading of its cutoff.**

## Eight patients are enough to test the claim

[Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6817246/#jcla22333-fig-0001) says higher ΔCq means lower expression. The authors describe lower expression in cancer. Assume a value at or above 7.27 counts as cancer, that the reported test uses the same 102 cases as Table 2, and that the summaries describe their unweighted measurements.

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6817246/#jcla22333-tbl-0002) gives eight well-differentiated cases a mean of 4.56 and SD of 0.83. Allow every printed number half a unit of rounding in the last place.

* A single observation at the cutoff contributes at least (7.265 − 4.565)² = 7.29 to the sum of squared deviations.
* All eight together contribute at most 8 × 0.835² = 5.5778. Using the sample SD convention makes the bound tighter.

All eight must fall below the cutoff. Even if every other case tests positive, sensitivity is at most **94/102 = 92.2%**. The [Lean proof](ZhaoCut.lean) checks this conditional arithmetic for rational measurements using a common scale. The clinical polarity and the published inputs are external assumptions.

## Which class was positive?

At one decimal place, 99.0% fits 101/102 cases, but no integer count out of 105 controls rounds to 20.6%. Reversing the labels fits both exactly to display precision, with 21/102 cases detected and 104/105 controls correctly excluded. The [original ROC plot](https://pmc.ncbi.nlm.nih.gov/articles/PMC6817246/#jcla22333-fig-0002) also looks inconsistent with the stated plasma point near 79% false positives and 99% sensitivity. The plot is a visual cross-check only.

This makes reversed class coding plausible. It cannot establish what happened. Different evaluable subsets, transformations or mistakes in the table could change the inference. The decisive evidence would be the class coding and confusion matrix at 7.27.

## Do the patient summaries agree?

A cohort has one overall mean regardless of how patients are grouped. Weighting Table 2 by the reported counts gives 5.4459 by sex and 5.5353 by differentiation. Each estimate allows ±0.005 from rounding. Their intervals are disjoint.

The [checker](zhaocut.py) compares every pair of partitions whose counts sum to the stated cohort size. It excludes two plasma partitions totalling 94. **23 of 28 plasma comparisons and 21 of 45 tissue comparisons** have disjoint mean intervals. These comparisons share rows. They are neither independent errors nor evidence of intent. At least one input or assumption fails even without interpreting the ROC curve.

## Does this change the synthesis?

We varied just this one row in the [Tan reconstruction](TANCHECK.md), holding both Li rows fixed. The refits use the same bivariate binomial model. The original-order counts approximate the printed rates as in the earlier forest reconstruction.

| Zhao plasma entry | Plasma or saliva sensitivity | Plasma or saliva specificity | Gastric sensitivity | Gastric specificity |
|---|---:|---:|---:|---:|
| As reconstructed | 83.9% | 70.4% | 79.8% | 70.6% |
| Reverse class labels | 76.4% | 79.3% | 73.6% | 76.9% |
| Omit row | 80.3% | 74.4% | 76.6% | 73.5% |

Tissue stays at 75.0% sensitivity and 74.8% specificity. The sensitivity advantage over tissue shrinks from 8.9 to 1.4 percentage points under reversal. Among the three exact within-paper marker matches, the equal-weight mean sensitivity difference changes from +1.9 to −24.3 points. These are sensitivity analyses, not corrected clinical estimates.

A synthesis needs to track the positive class, direction of the measurement, threshold and denominator together. An AUC of 0.582 can survive reversing both the score and class labels while sensitivity and specificity exchange roles. Checking the AUC alone would miss the problem.
