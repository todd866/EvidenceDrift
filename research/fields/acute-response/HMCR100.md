# One hundred missing from a denominator changed a Cochrane result

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHMCR100.md). Please use public evidence only.

The 2009 escitalopram review reports no statistically significant difference from duloxetine in withdrawals due to side effects. Its forest plot uses **14/174** in one escitalopram arm. The trial randomised **274** to that arm. Replacing 174 with 274 and keeping all six event counts fixed changes the pooled p-value from **.146 to .019** under the review's method. The later duloxetine review already uses 274.

## Where the 100 went

The [2009 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164382/) gives 1,120 participants in the Results narrative but 1,020 in Comparison 9, row 2.2. Its [Analysis 9.2 forest plot](https://www.academia.edu/25320217/Escitalopram_versus_other_antidepressive_agents_for_depression) identifies the row responsible. The [2012 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4169791/) gives the comparison in reverse order ([Analysis 10.1, page 88](https://artefacts-discovery.researcher.life/full_text/DA-2/a3/a3984e6fbce630c3ab4b1993f0bb1c33/full_text/1a2cfb1b5901a38bfc34cde7fd8eecdd.pdf#page=88)).

| Withdrawals due to side effects | Duloxetine, both reviews | Escitalopram, 2009 | Escitalopram, 2012 |
|---|---:|---:|---:|
| Khan | 17/138 | 3/140 | 3/140 |
| Nierenberg (HMCR) | 20/273 | 14/174 | 14/274 |
| Wade | 26/151 | 13/144 | 13/144 |
| Total | 63/562 | 30/458 | 30/558 |

The [trial report](https://pubmed.ncbi.nlm.nih.gov/17559729/) confirms the arm sizes. [IQWiG's assessment, Figure 7](https://www.iqwig.de/download/a05-20a_dwsvb_snri_bei_patienten_mit_depressionen.pdf#page=109) independently tabulates 20/273 and 14/274. These are checks on one trial. No evidence here suggests that 100 people disappeared from the trial itself.

In HMCR, 14/174 gives 8.05% against 7.33% on duloxetine. The supported denominator gives 5.11%. This flips the individual trial's direction and reduces the heterogeneity statistic Q from 7.80 to 4.11. The confidence interval narrows as the trials agree more closely.

## How much depends on the method?

Both rows below use escitalopram relative to duloxetine. Lower odds favour escitalopram.

| Inputs | Random-effects odds ratio (95% CI) | Two-sided p | Modified Knapp–Hartung 95% CI |
|---|---:|---:|---:|
| 2009 as printed | 0.486 (0.183–1.287) | .146 | 0.047–5.011 |
| Change 174 to 274 | 0.433 (0.215–0.872) | .019 | 0.080–2.333 |

All three corrected point estimates favour escitalopram. With only three studies, the modified interval remains wide. Omitting Wade also takes the conventional interval across one. The denominator error affected the stated statistical conclusion under the published method. We have no evidence here of a change to a guideline, prescribing decision or patient outcome.

## The remission discrepancy has a different explanation

Our [earlier audit](HMCR.md) found that the two acute remission intervals could not be reconciled by reversing the contrast and allowing for rounding. The forest plots show that **all six failure-to-remit numerators differ**, despite identical arm sizes.

| Trial | 2009 failures, duloxetine / escitalopram | 2012 failures, same order |
|---|---:|---:|
| Khan | 90 / 80 | 94 / 84 |
| Nierenberg | 176 / 189 | 172 / 186 |
| Wade | 99 / 85 | 89 / 75 |

The [2009 Analysis 4.2](https://www.academia.edu/25320217/Escitalopram_versus_other_antidepressive_agents_for_depression) and [2012 Analysis 3.1, page 80](https://artefacts-discovery.researcher.life/full_text/DA-2/a3/a3984e6fbce630c3ab4b1993f0bb1c33/full_text/1a2cfb1b5901a38bfc34cde7fd8eecdd.pdf#page=80) reproduce their respective summaries with these counts. Both intervals include one. We have not established which scale, imputation or extraction decision accounts for each change. The withdrawal correction cannot resolve that question.

[Reconstruction](hmcr100.py) uses manually transcribed forest plots, Mantel–Haenszel centring for Q, DerSimonian–Laird between-study variance, inverse-variance random effects and a normal interval. The sensitivity interval uses a t distribution with two degrees of freedom and a variance multiplier bounded below by one. [Lean](Hmcr100.lean) verifies the implied denominator and the within-trial odds reversal given the counts.
