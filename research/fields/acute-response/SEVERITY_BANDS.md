# Does reducing suicidal thoughts mean reducing suicidal behaviour?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSEVERITY_BANDS.md). Please use public evidence only.

In the [FDA adult antidepressant analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC2725270/), four of seven detailed age bands have a crude comparison that points the same way under any positive weighting of ideation alone and equal or greater weighting of behaviour. In three bands the direction depends on the weights. This is a descriptive sensitivity analysis of published counts. It cannot establish a treatment effect in a particular age band.

## The under-25 result depends on which population is being described

[The earlier audit](AGE_MARGINS.md) traced the pooled psychiatric result into age-specific warnings. For major depression alone, Table 9 reports these differences per 1,000, active drug minus placebo, accounting for trial. Positive means more recorded events with drug.

| Age | Ideation or worse | Ideation alone | Preparation or worse |
|---|---:|---:|---:|
| Under 25 | +4.53 (−2.76 to 11.8) | +3.49 (−1.95 to 8.94) | +0.91 (−4.09 to 5.92) |
| 25–64 | −1.00 (−2.95 to 0.95) | −1.61 (−3.28 to 0.06) | +0.60 (−0.41 to 1.60) |
| 65+ | −7.32 (−12.6 to −2.04) | −3.71 (−7.91 to 0.50) | −3.41 (−6.25 to −0.57) |

The under-25 combined estimate has the same sign as the broader psychiatric result but its 95% interval spans zero. In the separate other psychiatric disorders category, excluding both depression categories, preparation or worse is +5.11 (1.31 to 8.91) under 25. Comparing which intervals exclude zero does not test differences by diagnosis. The age interaction in Table 7 across psychiatric indications is a different test.

## What a binary endpoint leaves open

The investigators coded each person's most severe event. The count of people with ideation or worse gives equal weight to everyone crossing that threshold. It answers a frequency question. A decision about relative severity requires additional information and a value judgement. The paper also publishes separate outcomes, which makes this check possible.

Give ideation alone one point and behaviour (preparation or worse) w points, with w ≥ 1. Use zero for everyone else. The difference per 1,000 is the ideation-only difference plus w times the behaviour difference. The following calculations use raw Table 6 counts across psychiatric indications. Separately fitted estimates above need not add exactly.

| Age | Ideation alone | Behaviour | Weight at which the crude difference crosses zero |
|---|---:|---:|---|
| Under 25 | +1.735 | +3.642 | Always positive |
| 25–34 | −0.783 | −0.332 | Always negative |
| 35–44 | −1.106 | +0.046 | 24.30 |
| 45–54 | −1.425 | +0.843 | 1.69 |
| 55–64 | −2.459 | +0.243 | 10.10 |
| 65–74 | −2.012 | −2.132 | Always negative |
| 75+ | −8.981 | −3.797 | Always negative |

At 45–54 the active arm has 44 ideation-only and 16 behaviour cases among 9,805 people. Placebo has 30 and four among 5,074. Equal weights give −0.58 per 1,000. Doubling the behaviour weight gives +0.26 **score points** per 1,000. The exact crossing is 35,447/20,982. A single hypothetical additional behaviour case among previously event-free placebo participants would put the doubled score below zero again.

Both comparisons are imprecise. Illustrative 95% normal intervals treating participants as independent are −3.31 to +2.14 and −3.07 to +3.60 respectively. Sparse events and pooling across trials limit those intervals. Neither calculation replaces a trial-stratified model. We screened all seven bands and highlighted the most sensitive one. No clinical weight is proposed. The categories still collapse different actions, repeated episodes and duration. No conclusion about suicide deaths or net treatment benefit follows.

[Python](severity_bands.py) checks the mutually exclusive counts against pinned XML, scans every detailed age row and calculates uncertainty using the second moment of the score. [Lean](SeverityBands.lean) verifies exact thresholds for positive rational weights, the four invariant directions and the one-event example. Two AI systems checked the source counts. The second reproduced the raw components but did not calculate the weighted contrast. No human verification recorded.
