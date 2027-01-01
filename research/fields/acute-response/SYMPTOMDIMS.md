# What did a better symptom score conceal in TBCRC049?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSYMPTOMDIMS.md). Please use public evidence only.

Six of eight people whose 22-symptom total improved had at least one symptom worsen even on their best recorded visit. Four had at least three worsen, and three had at least five. We counted any increase, including one point. These are directions of reported change, with no claim that each change mattered clinically.

The [December investigation](https://strangemodels.com/five-cancer-papers/) led us to [a discrepancy between Figure 6 and the text](TBCRC.md). Here we went back to individual questionnaire items in the [source archive](https://pmc-oa-opendata.s3.amazonaws.com/PMC13035468.1/43018_2026_1120_MOESM3_ESM.zip) for the [17-person breast cancer study](https://doi.org/10.1038/s43018-026-01120-7).

## Which score?

Workbook 5B has 129 assessments from 17 records. Fifteen have cycle 1, and 13 have both cycle 1 and follow-up. We used cycle 1 as baseline, included end-of-study forms and checked every recorded subtotal against the items. One assessment lacks one symptom response. Dropping that visit leaves all the best-visit counts above unchanged. For tied best totals we counted the fewest worsened items.

The paper reports a baseline range of 0–213 and mean improvement of 32. Adding six interference items to 22 symptoms reproduces the range. The symptom subtotal alone reproduces 12 of 13 plotted changes by value, allowing for multiplicity. We cannot establish which bar represents which person from that match.

| Sum used | Baseline maximum among 15 | Best mean improvement¹ | Bars matched out of 13 |
|---|---:|---:|---:|
| Symptoms | 163 | 15.85 | 12 |
| Interference with daily life | 50 | 9.31 | 2 |
| Both together | 213 | 22.85 | 3 |

¹ Mean of 13 within-person improvements at each person's best visit for that sum. These are candidate reconstructions. None reproduces both the baseline range and the published mean improvement. A scoring key and visit exclusions could resolve the difference.

For symptoms alone the mean improvement was **−1.00 at first follow-up, +15.85 at best, +1.34 averaging visits within person, and +1.08 at last follow-up**. Only two improved at last follow-up. People were observed for different durations.

## Can the same reports support opposite conclusions?

Start with the eight whose symptom sums improved. Keep complete visits only. Assign each symptom a weight between 1 and R and keep it fixed across visits. Count someone as reversed only if **every** observed follow-up is strictly worse than baseline under those weights. This lets the best visit change when weights change.

| Maximum relative weight R | Possible reversals with separate weights per person | Maximum simultaneous reversals with one shared set |
|---|---:|---:|
| 1 | 0 | 0 |
| 1.5 | 0 | 0 |
| 2 | 1 | 1 |
| 3 | 3 | 2 |
| 5 | 4 | 3 |

The [checker](symptomdims.py) maximises the smallest weighted deterioration over visits. For the shared test it searches subsets from largest down, first ruling out any person with a visit that cannot be worse even at the most adverse weights. It verifies positive solutions with integer arithmetic after rounding weights to millionths. Linear programming uses floating point. The separate upper bound at a fixed best visit follows by multiplying every worsening by R while leaving improvements at weight one. It agrees with the separate all-visit counts at each tested R.

We chose these weights after seeing the data to test robustness. They are neither elicited preferences nor a proposed replacement scoring system. The study has no untreated comparison. The result concerns how much of a trajectory survives aggregation. Even with all visits held fixed, the answer for some individuals depends on which symptoms matter most.
