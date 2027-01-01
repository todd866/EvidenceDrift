# What lasted a year after the school depression programme?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRAPDURABLE.md). Please use public evidence only.

The [California Evidence-Based Clearinghouse](https://www.cebc4cw.org/program/resourceful-adolescent-program-adolescent-rap-a/) gives RAP-A its highest scientific rating for child and adolescent mental health prevention or early intervention. Its [criteria](https://www.cebc4cw.org/ratings/scientific-rating-scale/) require at least one randomized comparison showing a sustained effect a year or more after treatment ends. Which outcome lasted, and which version of the programme produced it?

Across the five study summaries I could not trace a clear advantage on depression symptoms at a specific visit that late for RAP-A alone. The rating covers a broader topic. The summaries do not identify the precise contrast used to satisfy the duration criterion.

## The strongest candidate

The [New Zealand trial](https://www.sciencedirect.com/science/article/abs/pii/S0890856709612946) found an immediate improvement against an active comparator. Over follow-up through 18 months the average difference favoured RAP-Kiwi on the Reynolds scale. The Beck scale did not confirm that longitudinal result. A lower symptom burden over time would matter even if the groups eventually converged.

The [2011 Cochrane review](https://rest.mars-prod.its.unimelb.edu.au/server/api/core/bitstreams/544d8146-fc6a-5a86-b2bc-c73dd9b8830a/content#page=257) gives enough information to reconstruct two separate comparisons. Negative values favour the programme. Each analysis contains only this trial.

| Review analysis and label | Programme N, mean (SD) | Comparator N, mean (SD) | Hedges g (95% CI) |
|---|---|---|---|
| 6.1 · 12 months | 153, 52.32 (19.18) | 142, 53.59 (17.31) | −0.07 (−0.30 to 0.16) |
| [8.1 · 24 months](https://rest.mars-prod.its.unimelb.edu.au/server/api/core/bitstreams/544d8146-fc6a-5a86-b2bc-c73dd9b8830a/content#page=267) | 136, 50.89 (16.67) | 127, 51.69 (16.79) | −0.05 (−0.29 to 0.19) |

The review's [study description](https://rest.mars-prod.its.unimelb.edu.au/server/api/core/bitstreams/544d8146-fc6a-5a86-b2bc-c73dd9b8830a/content#page=128) lists visits at 6, 12 and 18 months and mentions additional author data. The final row may be a time grouping. Its exact visit needs confirmation before anyone claims two years of observation. The [recalculation](rapdurable.py) reproduces both estimates and intervals from the printed arm summaries. It cannot recover correlations between visits, adjust for dropout or reconstruct the trial's longitudinal model. Both intervals allow a modest benefit and some worsening.

## The other four comparisons

- [Australia](https://doi.org/10.1207/S15374424JCCP3003_3) reported a benefit at ten months. Follow-up falls short of a year.
- [Mauritius](RAPFOLLOW.md) found improvements in coping and self-esteem at six months. The depression difference had faded.
- [United Kingdom](https://www.bmj.com/content/345/bmj.e6058) found no clear 12-month advantage in the high-risk group over either comparator. [Recruitment and analysis populations differ](RAPCHAIN.md).
- [Rose and colleagues](https://doi.org/10.1037/a0035827) found better peer functioning and school life satisfaction at follow-up with the added friendship intervention. The depression contrast did not persist. The combined intervention leaves attribution to RAP-A alone unresolved.

A school choosing a combined programme for peer functioning could reasonably read this evidence differently from one buying RAP-A alone for lasting depression prevention. An evidence system should retain the programme variant, comparator, outcome, time origin, actual visit and whether the estimate averages across visits. The rating alone cannot answer either purchasing question. A rating worksheet naming the qualifying trial and endpoint would resolve which inference the clearinghouse made.
