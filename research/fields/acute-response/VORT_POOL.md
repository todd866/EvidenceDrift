# Does 20 mg improve functioning more than 10 mg?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVORT_POOL.md). Please use public evidence only.

The [nine-trial vortioxetine meta-analysis, Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5346512/) reports a 1.94-point disability advantage over placebo at 20 mg and 1.68 at 10 mg. Subtracting those numbers suggests an extra 0.26 points at 20 mg. **Only two trials tested both doses. One favoured 20 mg by 1.01 points and the other favoured 10 mg by 1.09.** The paper compared doses with placebo. The dose ranking is a possible downstream inference.

## Compare like with like

Lower Sheehan Disability Scale (SDS) totals indicate less disability. The table uses the primary analysis at six or eight weeks. Negative contrasts favour the higher dose. Subtracting two contrasts against the same placebo cancels the placebo estimate within a study.

| Doses compared | Within-study differences, higher minus lower |
|---|---|
| 10 vs 5 mg | −1.60, −0.43, −1.92 |
| 15 vs 5 mg | No shared trial |
| 20 vs 5 mg | −0.83 |
| 15 vs 10 mg | +1.61 |
| 20 vs 10 mg | −1.01, +1.09 |
| 20 vs 15 mg | −0.68, −0.83 |

For 20 vs 10, give [NCT01163266](https://clinicaltrials.gov/study/NCT01163266?tab=results) a fraction w of the weight and [NCT01255787](https://clinicaltrials.gov/study/NCT01255787?tab=results) the rest. The contrast is 1.09 − 2.10w. It changes sign at 51.9%. Equal weights give +0.04, between +0.03 and +0.05 allowing for display rounding. The sign is sensitive to the mix of studies. The magnitude at equal weights is tiny.

Equal weighting is illustrative. Neither shared-trial contrast has a standard error recoverable from the two marginal standard errors alone. They share a control and a fitted model. The table establishes neither superiority nor equivalence. The functional remission analysis in the article uses a different endpoint.

## What supports each comparison with placebo?

Using the displayed estimates and standard errors, a DerSimonian–Laird reconstruction matches all four pooled estimates and standard errors within 0.01 points. This numerical agreement does not identify the authors' exact estimator. The first interval uses a normal critical value. The second uses [modified Knapp–Hartung](https://pubmed.ncbi.nlm.nih.gov/26573817/) with a variance multiplier of at least one and k − 1 degrees of freedom.

| Dose | Trials | Active N in Figure 1A | Reconstructed effect | Normal 95% interval | Modified 95% interval |
|---|---:|---:|---:|---:|---:|
| 5 mg | 5 | 564 | −0.24 | −1.03 to 0.55 | −1.36 to 0.87 |
| 10 mg | 5 | 445 | −1.68 | −2.56 to −0.80 | −2.93 to −0.44 |
| 15 mg | 3 | 204 | −0.90 | −3.26 to 1.45 | −6.08 to 4.28 |
| 20 mg | 4 | 340 | −1.95 | −3.33 to −0.56 | −4.21 to 0.32 |

The two [trials with identical dose arms and different placebo changes](SDS_WIDTH.md) supplied about 34.0% and 34.9% of the 15 mg weight and 22.8% and 23.1% at 20 mg. Neither tested 10 mg. Removing the strongest 20 mg result (NCT01140906) leaves −1.32 (normal interval −2.42 to −0.22). Removing NCT01163266 instead leaves −1.84 (−3.72 to +0.04). Between-study variance is re-estimated after each deletion.

At 10 mg all five single omissions keep the normal interval below zero and three keep the modified interval below zero. At 20 mg those counts are three of four and zero of four. These are sensitivity checks on the same studies. The primary analysis uses available disability data. The authors also report similar point estimates under two alternative work-item imputations. None of these checks recovers individual effects of increasing a patient's dose.

[Python](vort_pool.py) includes the 17 primary drug-vs-placebo rows in Figure 1, the source image digest, all omission calculations and shared-dose differences. [Lean](VortPool.lean) checks the weight crossover, rounding envelope and consistent direction of the 10 vs 5 and 20 vs 15 point estimates under positive weighting.
