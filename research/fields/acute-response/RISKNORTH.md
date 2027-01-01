# Which survival comparison favours fluoxetine or sertraline?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRISKNORTH.md). Please use public evidence only.

Two Swedish analyses use RISK North, diagnoses in 2009–2013 and follow-up through 31 December 2019. A reader could take one as evidence of harm from SSRIs and the other as evidence of benefit from specific SSRIs. **The apparent benefit comes from comparing one group of drugs with other SSRIs.** The later study's point estimates against no SSRI all run in the opposite direction, with substantial uncertainty.

## Reconstructing the missing side of the comparison

[Edström et al., Table 4](https://doi.org/10.1093/nop/npad057) report an adjusted death hazard ratio of 3.32 (95% CI 2.69–4.10) for SSRIs versus no antidepressants in grade 4 glioma. [The later study, population cohort Results](https://doi.org/10.1007/s11060-026-05694-1) separates fluoxetine or sertraline (F, 10 and 50 people respectively) from other SSRIs (O, 123 people). N denotes no SSRI under the later Methods. The Results also use the phrase “no antidepressant use” for the main comparison. Membership of the reference group for people taking only non-SSRIs needs clarification.

| Delay after dispensing | F vs O, HR (95% CI) | F vs N, HR (95% CI) | Implied O vs N |
|---|---|---|---:|
| None | 0.62 (0.44–0.88) | 1.15 (0.85–1.56) | 1.85 |
| 30 days | 0.64 (0.45–0.91) | 1.21 (0.89–1.65) | 1.89 |
| 90 days | 0.74 (0.50–1.07) | 1.30 (0.95–1.78) | 1.76 |

Within each delay, if both contrasts come from one three-level Cox model on the same observations, divide F/N by F/O. The implied ratios remain above one allowing for rounding. Their confidence intervals require covariance information. The three rows reuse patients. The 90-day interval for F/O includes one, which alone cannot establish a difference between lag models. Delaying exposure reallocates early time and deaths to the unexposed state. It cannot establish why treatment began.

Both analyses use time-dependent exposure. The earlier clock starts at surgery, the later at diagnosis. The later Methods mention prior treatment and WHO performance status alongside age, sex and surgery, whereas Results name only the latter three. Table 1 lists 681 + 92 + 27 = 800 people across performance categories including missing, one short of 801. Neither the fitted adjustment set nor the analysis denominator can be recovered confidently from that description. The earlier pooled HR cannot be reconstructed by averaging the later HRs.

## Could the second cohort just add prior users?

The earlier report excludes prior antidepressant users and counts 754 grade 4 cases. The later report includes 801 and identifies 22 F and 46 O patients treated in the preceding six months. Assume those prior dispensations would meet the earlier exclusion. Let x be the number of prior users counted in both drug groups.

At most 801 − (22 + 46 − x) = 733 + x people can belong to both cohorts. **At least 21 earlier people must be absent if the groups are disjoint.** Full nesting would require at least 21 of the 22 prior F users also to appear among the 46 prior O users. The later paper says switching was not modelled. That does not settle person-level overlap.

[Lean proof](RiskNorth.lean) checks this counting implication given the capacity inequality. The [source checker](risknorth.py) pins both public XML files, tests all 23 possible overlaps and reconstructs the ratios. Neither establishes actual linkage. Different regional coverage, entry criteria or prescription lookback could explain the discrepancy. The earlier paper specifies a regional coverage threshold of 97%. A common database alone establishes neither independence nor duplication.

## What would settle it?

Publish a cross-tabulation of inclusion in each analysis by prior use, region and surgery eligibility. On the intersection, hold time origin, reference group and covariates fixed while separating drug classes, then vary each design choice separately. Give event counts and person-time by state, the fitted model formula and contrast covariance. This would show which changes move the estimate. It would still leave confounding by indication to address.

The [tumour serotonin analysis](SEROTIME.md) uses a different hospital sample. It cannot supply the missing pretreatment symptoms for the registry comparisons.
