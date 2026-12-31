# The pregnancy result depends on which trials reported live birth

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fhatch.md). Please use public evidence only.

The [2021 Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8094760/) already highlights a difference between all assisted-hatching trials and those reporting live birth. We bounded the remaining group's pregnancy result from the rounded summaries. This separates a change of trial set from a change of outcome.

| Trial set | Outcome | Fixed Mantel–Haenszel odds ratio |
|---|---|---|
| All 39 | Clinical pregnancy | 1.20 (95% CI 1.09–1.33) |
| 14 reporting both | Clinical pregnancy | 1.07 (0.92–1.25) |
| Same 14 | Live birth | 1.09 (0.92–1.29) |
| Other 25 | Clinical pregnancy | Point estimate bounded by 1.256–1.404 |

The last row is an outer bound on a pooled estimate, **not a confidence interval**. Within the 14 trials the two point estimates are close. The stronger signal occurs in the studies without live-birth data in this review. This does not show that pregnancies in those studies failed to result in births. Nor does it test a difference between subgroups. Protocol, era, patient mix, power and reporting practices may all differ. The [abstract](https://pubmed.ncbi.nlm.nih.gov/33730422/) reports substantial heterogeneity for clinical pregnancy (I² 55%). A fixed-effect calculation cannot resolve that heterogeneity.

## What is necessary for the bound?

Assume the 14 trials in Analysis 4.1 contribute unchanged to the 39-trial clinical pregnancy pool. The abstract says 2,848 participants in this subset and the analysis table says 2,849. We use the effect summaries without selecting a headcount. If one participant was added or removed, both additive sums can change by at most one each with ordinary uncorrected cells. Allowing either sum to move independently by up to one widens the range to **1.248–1.424**. This sensitivity does not cover changes to whole trials or corrections applied differently across pools.

For a trial with treated events and non-events a,b and controls c,d, write x = ad/n and y = bc/n. The pooled odds ratio is A/B, where A and B sum x and y. The full ratio is therefore a positive weighted average of the two stratum ratios. Even without confidence limits, the remaining ratio must exceed 1.195 given nearest-hundredth rounding and exact nesting. [Lean](NestedOdds.lean) checks this inequality and its bounded-drift version on a shared integer grid.

To narrow the bound, assume ordinary log Wald limits with z between 1.9599 and 1.96 and the [Robins, Breslow and Greenland variance](https://pubmed.ncbi.nlm.nih.gov/3741973/). Set p = (a+d)/n in each study. Let k be the mean of the x-weighted and y-weighted averages of p. Then

    V = k/A + (1-k)/B,    0 ≤ k ≤ 1.

For R = A/B above one, 1/(RV) ≤ B ≤ 1/V. Bound V using log(upper/lower)/(2z) squared with both limits allowed to round independently. The denominator sums lie inside 296.57–422.73 for all trials and 143.16–174.10 for the subset. The residual denominator is positive throughout. Evaluate the ratio of differences at all box corners because it is linear fractional in each coordinate with positive denominator. Independent rounding allowances can admit combinations that no real table attains.

[Code](hatch.py) uses fractions and a geometric remainder bound on the log series. [Tests](test_hatch.py) check the envelopes and compare synthetic trial pools with statsmodels. Under the same variance assumptions the residual stratum's own lower Wald limit stays above one even with the one-unit drift. These are conditional calculations from published summaries. We did not verify the 39 trial extracts or the software settings used by the reviewers.

## What would help?

Seek live-birth follow-up for the 25 trials, including protocols and registry records to distinguish uncollected outcomes from unpublished ones. Retain the original randomised denominator. A [later multicentre trial](https://academic.oup.com/humrep/article/38/10/1952/7255312) in repeated implantation failure reported cumulative live birth per couple, 25.9% versus 23.1% (RR 1.125, 95% CI 0.847–1.494). Its population and cumulative endpoint deserve separate treatment. The [commercial audit](costs.md) gives the scale of reported purchases in a different sample.

[Analysis plan](hatch_plan.md) was recorded after reading the published summaries and before numerical inversion.

[Registry comparison](birth_registry.md) looks for counterexamples across infertility interventions.
