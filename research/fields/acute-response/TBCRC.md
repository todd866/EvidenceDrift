# How much better did patients feel in TBCRC049?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTBCRC.md). Please use public evidence only.

[Strange Models on 27 December 2026](https://strangemodels.com/five-cancer-papers/) flagged a survival discrepancy in this 17-person, single-arm breast cancer study. We reproduced it. We also found a separate discrepancy in the [Nature Cancer paper](https://doi.org/10.1038/s43018-026-01120-7). **Neither mean improvement in the patient-reported outcomes paragraph equals the arithmetic mean of the changes in the corresponding figure.**

## Two independent ways to check the arithmetic

Read the labelled bars in [Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC13035468/#Fig6). Then inspect the chart series in the [released source archive](https://pmc-oa-opendata.s3.amazonaws.com/PMC13035468.1/43018_2026_1120_MOESM3_ESM.zip). The workbooks labelled 5A and 5B correspond to published panels 6a and 6b. Chart caches, referenced cells and printed bars agree on the sums.

| Measure | Plotted changes | Sum | Mean improvement from bars | Mean improvement in prose |
|---|---:|---:|---:|---:|
| LASA quality of life | 11 | +112 | 10.18 | 13.5 |
| MDASI-BT symptom burden | 13 | −208 | 16.00 | 32 |

Higher LASA and lower MDASI-BT are favourable. The LASA range is I33–W33 with 11 numeric entries. Its corresponding baseline mean is 31, as reported, and the mean of the best post-baseline scores is 41.18. The MDASI-BT summary sheet uses B5–N5. Eight plotted symptom scores improved, four worsened and one was unchanged. Both average directions survive the arithmetic check. A different analysis population, visit rule or weighting could explain the prose, but the article points readers to these panels.

[Registry outcome 8](https://clinicaltrials.gov/study/NCT03501979?tab=results) lists 32 as an **end-of-study level** with 12 participants analysed. It lists 61 at baseline. Neither the endpoint level nor the difference of those two reported means (29) is the mean best improvement among the 13 plotted participants. The repeated number is a lead, not proof of how the prose was written.

## How much does the choice of visit matter?

The caption explicitly selects each patient's best change. Holding the 11 plotted LASA columns fixed, we compared cycle 1 with numeric entries in rows 4–29 in worksheet order, including end of study when present. Each person has equal weight.

| Follow-up rule | Mean improvement | Improved | Worse | Unchanged |
|---|---:|---:|---:|---:|
| First available | 0.27 | 5 | 5 | 1 |
| Best available | 10.18 | 9 | 2 | 0 |
| Average within each person | 4.16 | 7 | 4 | 0 |
| Last available | 5.27 | 6 | 4 | 1 |

One other column has baseline and an end-of-study value only. We left it outside all four calculations to keep the plotted group fixed. These summaries answer different questions. A best visit gives patients with more visits more chances to register an improvement. Last visits need not occur at the same time. Missing assessments, disease progression and survival can affect who remains observable. None of these comparisons estimates benefit over an untreated group.

## Which survival number travelled?

Using Figure 2A columns M–O, we recovered Kaplan–Meier medians of **4.14 months progression-free** (15 events) and **9.99 months overall** (11 deaths), each among 17 participants. Registry outcome 3 reports 10 months progression-free. Outcome 6 gives 4.1 months under extra-CNS response duration. The registry version posted 29 August 2025 predates the paper. Dated analyses would be needed to distinguish data entry from a change of definition or follow-up.

A [later review](https://doi.org/10.2147/BCTT.S657423) assigns 10 months to overall survival correctly. We found no verified downstream use of 10 months as progression-free survival in the passages checked. Europe PMC returned ten citation links on 1 January 2027. Four full texts were accessible through its XML service, and some refer to earlier presentations. This is an incomplete propagation check.

[Aggregate checker](tbcrc.py) pins the public archive and reads the registry live. It prints no patient rows. The most useful clarification would specify the denominator, visit selection and calculation behind each prose mean and reconcile the registry endpoint labels.
