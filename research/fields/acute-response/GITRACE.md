# Did three biomarkers from one cohort enter the colorectal forest plot three times?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FGITRACE.md). Please use public evidence only.

[Appendix A4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13097200/#AT4) lists three Ye rows with the same diagnostic counts. [Figure 5a](https://pmc.ncbi.nlm.nih.gov/articles/PMC13097200/#F5) shows one Ye entry. **The appendix repeats a panel result. We cannot conclude that the forest analysis counted it three times.** The numerical evidence for mixed column order is stronger.

## The test changed between the source and the review

[Ye et al., Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6829842/#Fig4) report three individual AUCs of 0.7371, 0.8152 and 0.7028. The combination reaches 0.8346 in the figure and 0.8347 in the text. The source describes 156 patients and 66 healthy controls. A4 rows 24–26 each list 156 and 45, with AUC 0.8346 and the same four counts (109, 7, 38, 47). These cannot serve as three independent validations of the individual markers.

The printed column order gives denominators of 156 and 45. The order matching the displayed forest estimates and intervals gives 147 and 54. Both sum to 201. Neither matches the 222 people described in the source. A complete-case subset might differ from recruitment, but would need its own accounting.

## A second test of the row mapping

The [first audit](GIROWS.md) matched 28 of 30 rows using labels and rounded sensitivity and specificity. We held that mapping fixed and compared the four additional displayed bounds per row with two-sided 95% Clopper–Pearson intervals from the implied counts. **All 112 endpoints match** at the printed precision. This is a consistency check within the publication. It does not independently validate the source measurements.

For each missing row the [checker](gitrace.py) enumerates integer numerators and denominators up to 1,000 per arm, requiring agreement with the point estimate and both interval limits to half a percentage point. This cap is a search limit. Other interval methods or larger cohorts may give other candidates.

| Figure 5a position from top | Sensitivity candidates | Specificity candidates |
|---|---|---|
| 23, second Tian J 2019 | 37/39, 38/40 or 39/41 | 7/9 |
| 29, Li J 2020 | 29/79 or 30/82 | 16/27 |

None of the five candidate four-count sets occurs in any of the 158 appendix rows, even allowing arbitrary column permutations. The [Tian primary paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6573007/#F0006) describes 50 tissue pairs and 142 blood cases plus 142 controls. Its Results give sensitivity/specificity of 0.851/0.511 and 0.908/0.408 respectively. Neither matches the second Tian point of 0.95/0.78. We leave both entries unidentified.

## Do those two points explain the sensitivity to column order?

We retained the 28 matches, added each of the six possible pairs of missing rows and refit the [same bivariate model](girows.py) with 48 quadrature nodes per axis. The second scenario changes the order of the last two counts in the ten previously identified rows. It keeps both inferred rows and the four unresolved appendix rows fixed within each comparison.

| Thirty-row reconstruction | Sensitivity | Specificity |
|---|---:|---:|
| Forest-compatible counts | 69.07–69.11% | 57.76–57.77% |
| Ten rows reoriented | 75.62–75.66% | 65.44–65.44% |

The ranges are across reconstructions, not sampling intervals. The reported pooled estimates are 69% and 57%. The 28-row fit rounded to both. The 30-row reconstruction rounds to 69% and **58%**, so it does not exactly reproduce the published pooling. The reorientation effect persists across all six alternatives. No claim is made about which counts were entered into Stata.

Finally, the [abstract](https://pmc.ncbi.nlm.nih.gov/articles/PMC13097200/) reports 25,847 participants across five cancers. Adding all appendix sample-size entries yields 24,795. Cases plus controls give 24,628 and the four diagnostic cells give 24,734. None of these sums estimates unique people. Some cohorts contribute multiple markers and some denominators may count specimens. A reconciliation needs one identifier for the recruiting cohort, another for the evaluated subset, and a distinction between a single marker and a fitted panel.
