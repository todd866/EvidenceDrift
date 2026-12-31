# How 493 ankle scores became 493 patients

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcrossbat.md). Please use public evidence only.

[Tian et al. (2024), Figures 5–7](https://link.springer.com/content/pdf/10.1186/s13018-024-04835-4.pdf#page=7) pooled four rows for each of three outcomes after isolated Weber B fractures. We reproduced the published fixed-effect estimates and both random-effects plots below. Three mechanisms have different consequences here. Patients recur, measurements come from different stages of recovery, and event counts change arms.

## From the trial to the review

| Review row | Who contributed | Time located in the source | Surgical / non-surgical |
|---|---|---|---:|
| O’Keefe | [Repeat CROSSBAT assessment](https://pubmed.ncbi.nlm.nih.gov/36373545/) | Minimum five years, mean 7.3 years | 40 / 37 |
| Mittal 1 | [Separate Sydney series, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5534062/) | Over a year, review lists 24 months | 8 / 38 |
| Mittal 2 | [CROSSBAT randomised, Table 2](https://bmjopen.bmj.com/content/7/3/e013298) | Three months | 72 / 69 |
| Mittal 3 | [CROSSBAT observational, appendix S2.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC5372107.1/bmjopen-2016-013298supp_appendix.pdf) | Six months | 18 / 211 |

Both early CROSSBAT rows are listed with 12 months of follow-up in the review's study characteristics. The plotted means and sample sizes instead match the earlier visits. The six-month non-surgical FAOQ SD is 10.7 in S2.1 and 19.7 in Figure 5. The initial and repeat randomised rows carry 78.2% of that figure's weight.

Of 80 randomised to surgery, 72 plus 40 requires at least 32 repeats. The other arm adds at least 26. **58 to 77 entries recur per plot**, leaving 416–435 distinct people assuming separate cohorts otherwise. This uses the printed denominators as participant counts with preserved allocation. No assumption about score correlation is required for counting. We cannot recover the covariance from these tables. At study level the review counts the full 160 plus their 77-person follow-up in its 818 entries. Its arm rows sum to 297 surgical and 521 non-surgical. The [abstract](https://pubmed.ncbi.nlm.nih.gov/38858737/) gives 396 and 651, totalling 1,047, and sex counts totalling 986.

## What changes if the question has a time?

FAOQ measures ankle function. Higher is better. The differences below are surgery minus non-surgery, with normal 95% intervals calculated from rounded arm summaries. The trial considered five points clinically important.

| Analysis | FAOQ difference |
|---|---:|
| Replay Figure 5 | −0.72 [−3.24, 1.80] |
| Remove the later repeat only, keeping the plotted SD | −2.49 [−5.70, 0.72] |
| Randomised at 3 months | −0.90 [−4.90, 3.10] |
| Randomised at 6 months | −2.80 [−5.15, −0.45] |
| Randomised at 12 months | −3.20 [−5.96, −0.44] |
| Observational at 12 months | −5.40 [−12.66, 1.86] |

Dropping the repeat alone preserves an interval spanning zero. The six- and twelve-month randomised estimates favour non-surgical care and fall short of five points, although their intervals allow that size of advantage. The original trial already reported this distinction. The later randomised subset's point estimate favours surgery by 2.1. Attrition and different follow-up preclude reading that as a within-person reversal.

In an exploratory grid retaining the Sydney series and using one visit per prospective cohort, all three combinations using the three-month randomised row span zero. All six using six or twelve months exclude zero. The nine combinations answer different questions and reuse data. Their frequency has no probability interpretation. Neither physical nor mental summary score excludes zero in the published replay or the three separate randomised visits.

Of 276 patients outside randomisation, 257 received non-surgical care. Appendix S7 notes that one site contributed only observational patients because of surgeon equipoise concerns. Even the category of declining randomisation can therefore reflect how sites offer treatment. The observational contrast has only 18 surgical respondents at a year. It cannot isolate the effect of allowing choice.

## The reoperation row switches the counts

[Figure 16](https://link.springer.com/content/pdf/10.1186/s13018-024-04835-4.pdf#page=10) gives the observational row as 9/18 surgical versus 5/211 non-surgical. [Appendix S3.2, page 6](https://pmc-oa-opendata.s3.amazonaws.com/PMC5372107.1/bmjopen-2016-013298supp_appendix.pdf#page=6) gives **5/18 versus 9/212** for unplanned surgery. The plotted row's risk ratio is 21.10. The source counts give 6.54. Reoperation and unplanned surgery have different meanings when the initial treatment was conservative. This reconstruction assumes the latter is what the review extracted. No unpublished data were available.

| Figure 16 sensitivity | Pooled risk ratio [95% CI] | Heterogeneity I² |
|---|---:|---:|
| Published inputs | 8.40 [1.57, 45.06] | 67% |
| Swap only those two numerators | 5.24 [2.34, 11.71] | 0% |
| Use both S3 tables including their denominators | 5.29 [2.37, 11.84] | 0% |

The apparent between-study inconsistency largely disappears under this substitution. Three rows give little precision about underlying heterogeneity. The direction survives. Figure 10 for total complications also survives dropping the repeat and replacing both early CROSSBAT denominators with main Table 2 and S2.1, moving from 3.09 [1.58, 6.01] to 3.29 [1.39, 7.79]. Main Table 2 uses 74 non-surgical participants for any adverse event and S3.1 lists 72. We retain the local denominators for each analysis. Other rows are held fixed, without endorsing their extraction.

## What an abstract reader would ingest

All four p values beside highlighted estimates in the abstract match the heterogeneity tests in the plots. The plots separately give the tests of overall effect.

| Figure | Outcome | Abstract and heterogeneity p | Effect p |
|---|---|---:|---:|
| 3 | AOFAS | .20 | .006 |
| 8 | Pain | .69 | .0002 |
| 10 | Complications | .05 | .0009 |
| 16 | Reoperation | .05 | .01 |

For complications the abstract also prints 3.06 versus 3.09 in the plot. Store the null hypothesis with each p value, the event definition and denominator with each arm, and cohort identity with each visit. A citation alone supplies none of those joins. No change to a guideline or patient outcome has been established.

[Continuous outcomes](crossbat.py) · [Event reconstruction](crossbat_events.py) · [Tests](test_crossbat.py) · [Lean](Crossbat.lean). Review plots were visually transcribed. Code checks the early arm values against source XML and the hashed appendix, reproduces the estimates, and checks the printed abstract values. For binary outcomes the replay uses a Mantel–Haenszel centre for Q, a moment estimate of between-study variance, inverse-variance random weights and 0.5 added to all four cells of a zero-cell study. Lean verifies overlap bounds and attainability only.
