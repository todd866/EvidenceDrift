# Which antidepressant looked better when the outcome changed?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHMCR.md). Please use public evidence only.

A [five-drug observational study](NOVCARE.md) favoured duloxetine. In a randomised comparison against escitalopram, the apparent sexual side-effect ranking depends on which question we ask. Neither estimate is precise enough to establish superiority.

## One trial, two safety questions

[Trial 7978, HMCR](https://clinicaltrials.gov/study/NCT00073411) lists onset of antidepressant efficacy as primary and acute sexual dysfunction measured by the Changes in Sexual Functioning Questionnaire (CSFQ) as secondary. The [Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4169791/) records the CSFQ in the trial characteristics. In its sexual problems comparison 55, the escitalopram row concerns loss of sexual interest. Table 1 supplies the counts. [Clayton et al.](https://pubmed.ncbi.nlm.nih.gov/17627739/) report the questionnaire outcome.

| Adverse outcome | Duloxetine | Escitalopram | Crude odds ratio (95% CI) |
|---|---:|---:|---:|
| Loss of sexual interest, review row | 14/273 | 11/274 | 1.29 (0.58–2.90) |
| New global dysfunction at eight weeks, CSFQ | 17/51 | 19/39 | 0.53 (0.22–1.24) |

The second row covers the 90 of 547 active-arm participants who did not meet criteria for dysfunction at baseline. The placebo comparison was 4/24. Outcome definition and eligibility change together. The review row does not establish identical timing or ascertainment. The contrast between estimates cannot be attributed solely to the questionnaire.

Even with maximum possible overlap, **at least 11 of the 36 active-arm questionnaire cases cannot appear among the 25 loss-of-interest cases**. That is a count bound. It does not imply that the investigators missed adverse events. Global dysfunction can involve other domains. The published abstract links symptomatic remission to better average sexual functioning across treatments but does not give the arm-specific joint counts needed to calculate remission without new dysfunction.

## Does the observational efficacy ranking hold up?

For symptom remission alone at week 24 the [observational Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6165742/) gives 361/415 versus 101/130 among assessed participants, crude odds ratio 1.92 (1.16–3.17). In the following table, values above one favour duloxetine for remission. We inverted the duloxetine review's failure-to-remit estimates.

| Randomised evidence | Participants | Remission odds ratio (95% CI) |
|---|---:|---:|
| 6–12 weeks, three trials | 1,120 | 0.90 (0.62–1.32) |
| 16–24 weeks, one trial | 295 | 0.72 (0.45–1.16) |

The randomised evidence does not confirm the apparent advantage. The populations, scales, handling of missing data and follow-up windows vary. We have not estimated the extent of confounding. Across the three trials, dropout due to side effects was higher with duloxetine (OR 2.31, 1.15–4.65, comparison 10). The [eight-month HMCR report](https://pubmed.ncbi.nlm.nih.gov/17559729/) estimated remission probabilities of 70% and 75% (p = .44). The initial fixed-dose phase lasted eight weeks. Dose changes and placebo rescue complicate longer comparisons.

## Why two reviews still give one set of trials

The [escitalopram review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164382/) comparisons 4 and 5 give failure-to-remit odds in the opposite drug order. Both reviews cite [Khan](https://pubmed.ncbi.nlm.nih.gov/17563128/), [Nierenberg](https://pubmed.ncbi.nlm.nih.gov/17288694/) and [Wade](https://pubmed.ncbi.nlm.nih.gov/17559755/). Treating two copies of the acute estimate as independent would narrow the approximate interval from 0.62–1.32 to 0.69–1.18 without adding participants. This is a hypothetical error, not an allegation that either review did this.

The acute upper limit in the escitalopram review is 1.29. The reciprocal of the duloxetine review's lower limit of 0.76 is 1.316. Even 0.765 × 1.295 falls short of one. Ordinary rounding alone cannot reconcile these endpoints. The later interval reconciles. Differences in extraction or analysis remain possible. Both acute intervals include one.

[Calculation](hmcr.py) checks pinned review and cohort XML plus the live registry, uses manually transcribed CSFQ counts and computes unadjusted log-odds intervals. The trial linkage uses identifiers, interventions, arm sizes and the companion reports. [Lean](Hmcr.lean) checks the overlap bound and the integer rounding inequality. We have not reconstructed each trial's original remission counts or independently verified the patient linkage.
