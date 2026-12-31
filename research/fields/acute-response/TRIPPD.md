# Which postpartum depression result reached the evidence review?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTRIPPD.md). Please use public evidence only.

The [2023 US evidence review, depression response table, Yawn row](https://www.ncbi.nlm.nih.gov/books/NBK592805/) gives **60/178 (35.0%)** for usual care. That fraction is **33.7%**. The distinction matters because the confidence interval for a widely quoted comparison sits close to one.

## Following the same trial across publications

[TRIPPD](https://pmc.ncbi.nlm.nih.gov/articles/PMC3392291/) randomised 28 practices. The intervention supplied screening, clinical evaluation, treatment and follow-up support. The response endpoint was a drop of at least five PHQ-9 points at 12 months among women with initially elevated scores.

| Source | Intervention | Usual care | Statistic |
|---|---:|---:|---|
| [Trial, Table 4](https://www.annfammed.org/content/annalsfm/10/4/320.full-text.pdf#page=7) | 98 (45%) | 60 (35%) | Adjusted odds ratio 1.74 (1.05–2.86) |
| [US evidence synthesis, Yawn row](https://www.ncbi.nlm.nih.gov/books/NBK349027/) | 44.7% of 219 | 33.7% of 178 | Risk ratio 1.33 (1.03–1.71) |
| [2016 published US review](https://doi.org/10.1001/jama.2015.18948) | 98 (44.7%) | 60 (33.7%) | Risk ratio 1.33 (1.03–1.71) |
| 2023 US evidence review | 98/219 (45.0%) | 60/178 (35.0%) | Adjusted odds ratio 1.74 (1.05–2.86) |

The later row combines counts consistent with the earlier review and percentages matching the original trial. The intervention fraction rounds to 45% at whole-percent precision. The control fraction cannot round to 35%. A transcription error, a different analysis population or percentages calculated with weights could explain the mismatch. The tables do not resolve which value should change.

## Does it matter?

Using 219 and 178 reproduces the published risk ratio and interval by the ordinary independent-person log risk-ratio calculation. Holding the numerators fixed and treating the trial percentages as rounded raw proportions instead permits 216–220 intervention participants and 170–173 controls. Across the 20 combinations:

* Every crude risk ratio favours the programme (1.262–1.308).
* The crude 95% lower limit ranges from 0.982 to 1.017. Ten intervals include one and ten exclude it. This enumeration assigns no probabilities.

Practices were randomised. This arithmetic cannot reconstruct the mixed-effects model, adjust for practice clustering, or overturn the reported adjusted effect. Changing a displayed percentage alone leaves the original analysis untouched. There is no demonstration here that a guideline would reverse.

## Two more checks on the primary tables

**Marital status, Table 4.** The 98 intervention responders split into 44 (50%) and 54 (29%). Ordinary within-group rounding requires 88 and at least 184 participants, respectively. Those groups together exceed the largest compatible total by **at least 52**. Missing marital status alone cannot make disjoint subgroups larger than their parent.

**Treatment, Table 3.** Usual care lists 67 medication, 20 counselling and 70 in the combined row. Intervention lists 169, 54 and 176. If the first two count all recipients of each modality, the combined row cannot mean receipt of both. Reading it as either treatment implies 17 and 47 receiving both. A coding definition is needed before using these figures to describe combined therapy.

## What a clinical learning system should retain

The [Canadian systematic review](https://doi.org/10.1186/s13643-022-02022-2) explains why extra care available only to the intervention arm complicates attribution to screening. Even a perfectly reconciled TRIPPD table would still estimate a bundled programme. Teaching that the questionnaire alone improved outcomes would add a causal claim that the randomisation cannot identify.

A useful correction would supply raw evaluable counts by arm and marital status, the percentage convention, and the treatment overlap definition. Preserve the original and review values separately until reconciled.

[Lean](Trippd.lean) proves the denominator incompatibility, subgroup excess and direction under the stated rounding assumption. [Python](trippd.py) enumerates the alternatives from manually transcribed aggregate values. See also [what different scoring rules would change](SCORE_PRICE.md).
