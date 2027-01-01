# How much improvement survives removing the order of visits?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSYMPTOMWEIGHTS.md). Please use public evidence only.

In [TBCRC049](https://doi.org/10.1038/s43018-026-01120-7), our reconstruction of the mean improvement from baseline to each person's best symptom visit gives **15.85 points**. Give every recorded visit an equal chance to serve as that person's baseline and the average becomes **16.14**. The best-visit summary retains almost the same magnitude after removing the distinction between earlier and later.

This concerns the 22 symptom items in [workbook 5B](https://pmc-oa-opendata.s3.amazonaws.com/PMC13035468.1/43018_2026_1120_MOESM3_ESM.zip). We used the 13 people with cycle 1 and follow-up and dropped one incomplete visit. The reconstruction matches 12 of 13 published bars by value. [Neither the full figure nor the prose mean of 32 has been reconstructed from these items](SYMPTOMDIMS.md).

## What changes when more visits are eligible?

Keep the same 13 people throughout. Take up to the first k complete follow-ups per person in recorded order, including end-of-study forms. Subtract the lowest symptom sum in that window from the baseline sum. Positive numbers mean improvement. For the comparison, take the same window plus baseline and let any one of those visits be the reference. Compare it with the best of the rest.

| Follow-ups allowed | People reaching cap | Actual mean | Mean after relabelling | Relabellings at least as high as actual |
|---|---:|---:|---:|---:|
| 1 | 13 | −1.00 | 0.00 | 53.9% |
| 2 | 11 | 5.00 | 9.31 | 71.3% |
| 3 | 9 | 11.54 | 13.38 | 60.1% |
| 4 | 8 | 14.23 | 15.18 | 55.8% |
| All (maximum 25) | 1 | 15.85 | 16.14 | 52.6% |

The [checker](symptomweights.py) counts all 39,141,273,600 full-window assignments by combining frequency tables of possible changes across people. It keeps each visit's 22 answers together and gives each person equal weight. As a check, the one-follow-up relabelling mean must be zero by symmetry.

This calculation preserves how much people varied and how often they were observed. It discards time order. A genuine treatment response can contribute to the variation it preserves. Disease progression, dropout and treatment timing make visits potentially nonexchangeable. The percentages describe this transformation only. They cannot estimate efficacy or the fraction of improvement caused by visit selection.

## A stable result can answer a narrow question

Give every symptom a positive weight shared across people and visits. How large must the ratio of largest to smallest weight become before the group mean can reach zero? Allow each person's best visit to change when weights change.

| Summary | Equal-weight mean improvement | Smallest ratio at a tie |
|---|---:|---:|
| First follow-up | −1.00 | 1.167 |
| Last follow-up | 1.08 | 1.165 |
| Average within person | 1.33 | 1.240 |
| Best of up to two | 5.00 | 2.200 |
| Best of up to four | 14.23 | 15.246 |
| Best of all | 15.85 | 21.019 |

For fixed visits the threshold is the ratio of the larger to the smaller of total gains and losses after summing across people by item. For best visits, each person contributes the maximum weighted improvement over their visits. Adding another option can only increase that maximum for every possible weighting. Once the mean is positive, allowing more visits can only preserve or increase the weight ratio needed to erase it.

The solver finds a tie at **1135/54** for all visits. The checker verifies the weights with exact fractions. To exclude any smaller ratio it also checks a convex combination of visits for each person. Each combination is bounded above by that person's best improvement. Across people these combinations still yield a positive sum at every smaller ratio, even when all net losses receive the largest allowable weight. The same threshold holds after filling the missing response with each integer from 0 through 10.

The strong result here is about having had a good visit. For sustained relief the relevant questions include how long improvement lasted, which symptoms worsened, and who was still well enough to report. A robust best-visit mean cannot settle those questions.
