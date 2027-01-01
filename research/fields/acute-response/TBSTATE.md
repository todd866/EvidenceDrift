# Did the best outcomes occur together in TBCRC049?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTBSTATE.md). Please use public evidence only.

For eight of ten people, **no recorded visit combined their best quality of life, lowest symptom burden and least interference with daily life**. Yet four had a visit when all three improved relative to baseline. Those are different questions.

The [Nature Cancer study](https://doi.org/10.1038/s43018-026-01120-7) assessed a three-drug regimen in 17 women with breast cancer and leptomeningeal metastasis. [Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC13035468/#Fig6) displays separate best changes. The paper does not claim all three peaks coincided. We tested what would happen if a reader or automated evidence system combined separate summaries into a single description of the patient.

## Reconstructing the visits

In the [public source archive](https://pmc-oa-opendata.s3.amazonaws.com/PMC13035468.1/43018_2026_1120_MOESM3_ESM.zip), we matched the 17 distinct record keys in LASA row 2 to MDASI column A. The short labels in LASA row 1 are unsafe for linkage. Three occur twice each. We matched cycle labels including end of study, without assuming questionnaires were completed on the same day.

We found 99 shared record and visit keys across 122 numeric LASA entries and 129 MDASI rows. We required a cycle 1 baseline and a later matched assessment. We excluded the MDASI row with a missing item and verified the sums of 22 symptom items and six interference items in all 128 complete rows. Higher LASA and lower MDASI sums count as favourable. Any strict improvement counts, with no claim about its clinical importance.

| Selection | People | Matched follow-ups | Improved on each at some point | All improved together | All three bests together |
|---|---:|---:|---:|---:|---:|
| All eligible visits | 10 | 71 | 5 | 4 | 2 |
| Exclude end of study | 9 | 67 | 5 | 4 | 2 |
| Exclude every repeated short label | 8 | 66 | 4 | 4 | 1 |

## What the geometry adds

For each person, remove a visit if another visit is at least as good on all three coordinates and strictly better on one. Count repeated identical states once per person. That leaves **26 distinct states across ten individual Pareto frontiers**. Selecting one requires deciding which trade-offs matter. Eight people had at least one visit with an improvement on one coordinate and deterioration on another.

How surprising is the lack of coincident peaks? For each person we kept the number of visits and ties on each coordinate, independently shuffling their positions in an exact combinatorial calculation. The expected count with simultaneous bests was 2.63, compared with two observed. For simultaneous improvement it was 4.37, compared with four. This benchmark discards time order, common disease trends and serial dependence. The counts do not establish biological antagonism. Only one person had a single eligible follow-up, which guarantees coincident bests.

[Lean](TbState.lean) checks that a sum of three upper bounds is attainable exactly when one visit attains all three. The proof supplies no clinical weighting. The [checker](tbstate.py) uses coordinate comparisons, preserving ties, and emits aggregates only.

## A separate source discrepancy

Without any LASA linkage, taking each person's lowest post-baseline MDASI symptom total minus cycle 1 gives 13 changes summing to −206. The 13 chart values sum to −208. Twelve match without replacement, even allowing arbitrary order. Removing the incomplete visit leaves this unchanged. This small discrepancy cannot explain the much larger difference between the [chart and prose means](TBCRC.md). The visit inclusion and scoring rules would help reconcile it.

This was a small single-arm study. Attrition, treatment duration and the opportunity to record a better visit all affect these results. Neither the best states nor the missed combinations identify what would have happened under another treatment.
