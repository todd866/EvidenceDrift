# What did the seven randomised patients tell us about fluoxetine?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFLIRT.md). Please use public evidence only.

The [retrospective survival signal](BIHOSPITAL.md) came from ten fluoxetine users who died in hospital. FLIRT asked a different question in patients with recurrent glioma eligible for repeat temozolomide (TMZ). Could adding fluoxetine before surgery change a marker of stress inside tumour cells?

**The primary marker was inconclusive.** Two 2026 abstracts describe the same seven randomised participants. The strongest quantitative findings concern other molecular signals. The reported survival median combines both arms after every control crossed over. It cannot tell us whether adding fluoxetine prolonged life.

## One trial, three reports

| Record | What it establishes |
|---|---|
| [2023 design abstract](https://doi.org/10.1093/neuonc/noad179.0998) | Planned 30 participants. Primary focus on lysosomal stress measured with LAMP1. |
| [ClinicalTrials.gov NCT05634707](https://clinicaltrials.gov/study/NCT05634707), update posted 23 November 2026 | Early phase 1, terminated for low accrual, ten enrolled. One primary LAMP1 outcome and five secondary measures of imaging response or drug concentrations. No registered survival endpoint in this version. No structured results posted in this snapshot. |
| [CTNI-13](https://doi.org/10.1093/neuonc/noag189.373) and [OS06.4.A](https://doi.org/10.1093/neuonc/noag245.040) | Three assigned TMZ alone, four TMZ plus fluoxetine. Both report inconclusive LAMP1 findings and a large TDO2 signal. The latter also reports a macrophage comparison with p = 0.031. |

The abstracts do not explain the other three enrollees' disposition or report how many people supplied evaluable paired samples for each assay. The registry describes an optional biopsy. Seven randomised does not guarantee seven paired measurements. The biomarker work is a legitimate early-phase question. These records do not establish selective suppression or a failed survival trial.

## How much precision can randomisation supply?

Condition on exactly three controls and four treated participants. If all allocations are equally likely, there are 35 possible assignments. An exhaustive unweighted randomisation test counting outcomes at least as extreme as observed gives k/35. Its first two positive values are 0.02857 and 0.05714. Neither rounds to **0.031**. [Lean checks](Flirt.lean) that among positive denominators up to 35, only 1/32 rounds to that value at three decimals.

This rules out one specific calculation. The abstract does not identify the test behind the macrophage result. A model-based test, a different randomisation scheme or a different unit of analysis can give other values. The abstract alone gives no basis to accuse the investigators of treating individual cells as independent patients.

## Which average changed?

OS06.4.A gives approximate monocyte-derived macrophage shares of 84% versus 25% among myeloid cells. If those numbers are pooled cell fractions, they need not even fix the direction of the average patient difference. These are **synthetic counts**, holding the number of cells sampled from each person fixed across examples.

| Arm | Myeloid cells per person | Example A macrophages | Example B macrophages |
|---|---|---|---|
| TMZ | 9000, 500, 500 | 7560, 420, 420 | 8400, 0, 0 |
| Combination | 8500, 500, 500, 500 | 2125, 125, 125, 125 | 1000, 500, 500, 500 |

Both examples yield 84% versus 25% by cell. Giving each patient equal weight gives 84% versus 25% in A and **31.1% versus 77.9%** in B. This ambiguity disappears for that contrast if the reported percentages already average patients equally. The examples illustrate identification, not biological plausibility or the actual allocation of cells. They do not reproduce the p-value.

## What remains observable after crossover?

Both abstracts give pooled median overall survival of 14 months and progression-free survival of 12 months. Even with no censoring, assigning the same seven illustrative survival times (5, 8, 11, 14, 17, 20, 23 months) to arms in all 35 ways preserves the pooled median while the difference in ordinary sample medians ranges from −10.5 to +10.5 months. These are not reconstructed Kaplan–Meier estimates. Randomised follow-up by original arm could still compare early versus delayed initiation. It cannot directly compare sustained use against never starting.

The highest-value disclosure would be the evaluable patient count by arm for each assay, how tissue regions and cells were combined within people, the macrophage test and its unit, and survival by original assignment with censoring. A pooled median and molecular response cannot substitute for those contrasts.

[Checker](flirt.py) verifies the registry fields and three Crossref abstract hashes, enumerates all 35 assignments and calculates both synthetic examples. This audit covers the cited reports and registry snapshot. It has no individual trial records or full statistical analysis plan.
