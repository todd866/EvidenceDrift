# Does an Edinburgh score of 11 count?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEPDS11.md). Please use public evidence only.

Two teaching resources say yes. Their data say no. This changes how many people appear to have stayed below a screening threshold for six months.

[UCLA's binary response example](https://stats.oarc.ucla.edu/spss/library/spss-librarypanel-data-analysis-using-gee/) and the [glmtoolbox documentation](https://rdrr.io/cran/glmtoolbox/man/depression.html) define a positive Edinburgh Postnatal Depression Scale (EPDS) screen as **11 or higher**. In the downloadable files, every one of the 295 observed follow-up flags equals **score > 11**. Thirteen observations from nine people are exactly 11. Eleven of these observations are in the active arm and two in the placebo arm.

## Reproducing the published teaching example

The UCLA SPSS files and the R data agree on all 427 score cells including missingness, and all 366 follow-up flag cells. These are copies of one dataset. A working-independence logistic model with visit and treatment group reproduces the [UCLA coefficient table](https://stats.oarc.ucla.edu/wp-content/uploads/2016/02/gee42.gif) to its displayed precision using the stored flag. Recomputing the flag as documented changes the estimate.

| Positive screen | Group coefficient | Odds ratio for a positive screen, active vs placebo (95% CI) |
|---|---:|---:|
| Stored, >11 | −1.607 | 0.201 (0.075–0.533) |
| Documented, ≥11 | −1.372 | 0.254 (0.096–0.671) |

Both estimates favour the active arm. The intervals use participant-clustered sandwich errors. Neither analysis corrects for informative loss to follow-up.

## What changes when we follow the same people?

We asked who was below the threshold at every specified visit. These exploratory endpoints are ours. A score below threshold does not establish recovery.

| Required months | Stored, ≤11 | Documented, <11 |
|---|---:|---:|
| Sixth month alone | 25/34 vs 9/27 | 23/34 vs 8/27 |
| Both third and sixth | 21/34 vs 5/27 | 18/34 vs 5/27 |
| All six | 8/34 vs 1/27 | 4/34 vs 1/27 |

Counts require observed success at each required visit. For all six months, everyone with a missing score already failed the criterion at an observed visit under either rule. **No assignment of the missing scores changes the last row.** The active advantage falls from 19.8 to 8.1 percentage points. Nominal two-sided Fisher p-values are 0.036 and 0.371. The contrast illustrates sensitivity to coding. We explored multiple endpoints and cannot use this threshold crossing as confirmatory evidence.

For months three and six together, allowing every missing score to fall on either side gives an active-minus-placebo range of +6.2 to +58.0 points under the stored rule and −2.6 to +49.1 under the documented rule. These are logical bounds on this sample, without sampling uncertainty.

Across all 63 nonempty selections of visits, the active arm had more documented successes proportionally under both rules when missing counted as failure. The direction survived every assignment of missing outcomes for 55 selections under the stored rule and 50 under the documented rule. These overlapping comparisons are highly dependent.

## Where the evidence stops

The [1996 Lancet trial](https://pubmed.ncbi.nlm.nih.gov/8598756/) assigned 34 women to transdermal oestradiol with cyclical dydrogesterone added after three months and 27 to placebo. It reports baseline means 21.8 and 21.3. The teaching extract gives 21.25 and 20.78 and includes 25 fractional scores. The reason for the differences is unresolved. This audit establishes a discrepancy in the teaching materials. It does not establish how the original investigators coded their analyses or whether the treatment should be used.

[Reproduction code](epds11.py) verifies four source hashes and prints aggregates only. The [earlier formal example](TWOWAVES.md) showed that matching summaries can hide opposite rankings. Here the linked observations show sensitivity in magnitude while the observed ranking persists.
