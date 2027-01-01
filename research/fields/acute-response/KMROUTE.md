# Where did the survival curve come from?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FKMROUTE.md). Please use public evidence only.

[Farooqi et al. (2018), Data extraction](https://pmc.ncbi.nlm.nih.gov/articles/PMC6301687/) identify six trials (references 16–21) whose hazard ratios they estimated by digitising published Kaplan–Meier curves. **Reference 16 has a flow diagram and four tables. We found no survival curve in the [archived paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7838650/) or its [eight-page PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC7838650/pdf/).** The review's two survival estimates for this trial cannot be reproduced by the stated route from that article. Additional material obtained separately or an alternative calculation could explain them.

## How can progression-free survival exceed survival?

El-Hamamsy et al. randomised 25 patients per arm to whole-brain radiotherapy with or without simvastatin. The Methods include death from any cause in progression-free survival (PFS) and mention loss to follow-up. The authors sought death dates separately for missed visits. Those distinctions matter.

| One year | PFS | Overall survival | Minimum PFS censorings under the assumptions below |
|---|---:|---:|---:|
| Simvastatin | 17.7% | 8% | 4 |
| Control | 5.2% | 12% | 2 |

Someone alive without progression must be alive. Two separately censored Kaplan–Meier estimates can nevertheless reverse that ordering. Counting every loss as a PFS event and observing all deaths without earlier censoring would make the printed percentages impossible. Each uncensored arm of 25 moves in four-point steps.

**Conditional calculation.** Assume 25 starters per arm, complete one-year vital status (two and three survivors respectively), no delayed entry, conventional product-limit estimates, and at least one person still followed for PFS at one year. The PFS risk set then has at most two or three people. The paper reports five completers and 45 deaths in total. Those counts alone do not establish all the assumptions.

With k people left, treating every exit as an event gives k/25. Each censoring at risk-set size r removes a factor (r−1)/r from that product. The [checker](kmroute.py) enumerates possible censoring positions with exact fractions until it finds the first match within rounding to 0.1 percentage points. Tied failures come before withdrawals.

For instance, leave two people at risk and censor at risk-set sizes 21, 9, 5 and 3. The result is 17.71875%. This is a feasibility example, not recovered patient data. Figure 1 shows one simvastatin patient missing follow-up by the four-week assessment. It stops detailing withdrawals there. We cannot infer that the other three occurred or were omitted in error. The decisive records would be the endpoint-specific event codes, censoring times and numbers at risk.

## An alternative calculation comes close

For equal allocation, approximate the standard error of the log hazard ratio by 2/√D. Use the two-sided log-rank p value to recover the magnitude of a normal score, choose the sign to match the forest plot, and multiply by that standard error.

| Endpoint | Trial p | Illustration with D = 45 | Review |
|---|---:|---:|---|
| Overall survival | .880 | 1.046 (0.583–1.876) | Figure 2 shows 1.05 while Table 1 gives 0.95 |
| PFS | .392 | 0.775 (0.432–1.390) | Table 1 gives 0.77 (0.43–1.39) |

The unrounded PFS point is 0.77475. The 45 deaths motivate the overall survival calculation. Using 45 for PFS is a sensitivity choice. Its event count is unknown. A two-sided p value supplies no direction. This numerical match cannot establish the reviewers' method.

## What the curve test misses

We applied a coarse version of the [myeloma half-crossing check](HUSCURVE.md) to three other overall survival panels from the same review. The checker samples ink on either side of the median region using manually identified axes. The windows were selected after reading the papers. These checks can exclude gross discrepancies but cannot validate exact medians or estimate an error rate.

| Figure 2 | Both traces above half around month | Both below around month | Reported medians compatible with that bracket |
|---|---:|---:|---|
| [Lee, panel B](https://pmc.ncbi.nlm.nih.gov/articles/PMC5654166/) | 5.3 | 14.2 | 7 and 10 |
| [Lim, panel B](https://pmc.ncbi.nlm.nih.gov/articles/PMC4815882/) | 12.1 | 21.2 | Both pairs below |
| [Seckl, panel A](https://pmc.ncbi.nlm.nih.gov/articles/PMC5455702/) | 7.8 | 12.9 | 10.6 and 10.7 |

**Lim's abstract gives 15.9 and 19.9 months. The Results give 15.3 and 19.2. The review's Table 1 gives 15.3 and 19.9**, matching one number from each. The placebo interval (16.8–21.6) matches the Results. The review's pair appears in neither location. These descriptive medians are distinct from the hazard ratio used for pooling. We have no evidence this discrepancy changed the [pooled conclusion](STATTRIALS.md).

For an evidence graph, the source of each number must include the passage, analysis population, endpoint and extraction method. A single citation to the right paper would pass in every example above.
