# Could two Gulf gateways leave the genetic signature of one inland source?

> **Working comparison · open for review.** AI-assisted reanalysis of published group summaries and synthetic geography. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Gulf%20gateways). Independent data near the proposed gateways would be particularly useful.

[Which four groups actually change routes?](HUBCONTRAST.md)

[How many coastal visits do three inland scallop fragments imply?](TORFAWAZ.md)

**Adding a second gateway at Hormuz did not improve our age-adjusted predictions over a fixed Iranian upland point. Yet an expansion through both places could produce almost the same distance pattern as one through a single intermediate location.** The geography of the available samples explains much of the difficulty. Of 54 ancient groups, 50 are closer by modelled routes to the upland point. Only four change distance if travellers can start from whichever gateway is nearer.

Our [weighting analysis](HUBWEIGHT.md) showed that pooling ancient and modern groups can reverse the ranking of these two places. That result alone gives no positive evidence for a network. Here we ask what a network would predict.

## Predicting groups in a region left out of the fit

We used [Vallini et al.](https://doi.org/10.1038/s41467-024-46161-7) and [their workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx), retaining ancient groups with estimated West Eurasian component above 75%. The outcome is KB, their corrected measure of allele sharing with Kostenki14. We followed [our spatial comparison](HUBBLIND.md), adding three ways a pair of gateways might shape a gradient.

* **Mean distance** gives both routes the same influence everywhere.
* **Nearer gateway** allows a different departure point for each destination at no cost for moving within the source network.
* **Fitted mixture** estimates two nonnegative distance slopes on the training groups. Either slope can be zero. Their ratio describes a regression, with no direct interpretation as a fraction of ancestry.

All models below include an intercept and log of one plus age in millennia. We removed one occupied geographic block at a time and estimated coefficients on all remaining groups. The fixed upland point (28.75° N, 52.75° E) and Hormuz (26.25° N, 56.25° E) come from earlier analyses using overlapping data. Their prior selection can favour them. The fresh one-point search chooses its centre anew inside each training set.

| Model | Equal weight per group | Equal weight per region |
|---|---:|---:|
| Age alone | .726 | .836 |
| Fixed upland | .586 | .779 |
| Fixed Hormuz | .610 | .792 |
| Fixed Levant | .672 | .744 |
| Fresh one-point search | .601 | .822 |
| Mean distance | .596 | .786 |
| Nearer gateway | .588 | .783 |
| Fitted mixture | .586 | .779 |

Numbers are median root mean squared errors in units of the full panel’s KB standard deviation. Smaller is better. The twelve partitions use 5°, 10° and 15° blocks with optional half-block shifts on each axis. They reuse observations. Regional scoring averages squared errors within each block before weighting blocks equally. Training always weights groups equally.

![Error differences across twelve partitions. The fitted mixture overlaps the upland baseline. The Levant improves when regions receive equal weight.](hubnetwork.png)

In the unshifted 10° partition the fitted Hormuz slope was zero in all 14 training sets. Without the age term the nearer-gateway rule beats the upland point on 9 of 12 partitions by group, with median errors .6210 versus .6213. Under age adjustment neither fixed two-point rule beats the upland point on any partition by group, including when we substitute straight-line distances or increase the water cost from fivefold to tenfold. The nearer-gateway rule does beat the fresh search on 11 of 12 by group in the main comparison. The Levant beats that rule on 11 of 12 by region.

## How well can a single point imitate two?

We set KB aside and searched the [half-degree terrain grid](OOAHUB.md) for a single source whose distances most closely track each two-gateway prediction. We retained land at sea level −80 m within 2,000 km of an original ancient group. Water travel costs five times as much per kilometre as land in the main scenario.

| Two-gateway rule | Closest single-point pattern | Distance correlation | Ideal choice accuracy |
|---|---|---:|---:|
| Mean | 27.75° N, 54.25° E | .999914 | 52.6% |
| Nearer | 27.75° N, 53.25° E | .999854 | 53.3% |

These are correlations between model predictions. No observed genetic score enters the search. If every route from one gateway adds a common leg to the other gateway’s route, taking their mean simply adds a constant. A regression intercept absorbs it. Real paths depart from this limiting case.

For the last column, give the two histories equal prior chances. Each predicts a known mean of 0.8 times its standardised distance vector with independent Gaussian noise of standard deviation 0.6. For N groups and distance correlation R, the separation of means is 0.8√(2N(1−R)). The optimal probability of choosing correctly is the standard normal cumulative probability at that separation divided by 1.2. This deliberately favourable calculation uses known signals, no age term and no shared errors. It applies only to these two simple alternatives and this statistic.

## Where would more observations help?

We added twelve hypothetical land cells at a time and repeated the single-point search on the original candidate set. Each row assumes the same signal strength after standardising on the enlarged sample. These are geometry exercises. No new genomes enter them.

| Added area | Mean rule accuracy | Nearer rule accuracy |
|---|---:|---:|
| Uplands | 55.2% | 55.8% |
| Hormuz | 55.2% | 60.8% |
| Central Gulf | 53.8% | 55.0% |
| Oman | 53.7% | 55.4% |
| Levant | 52.8% | 53.8% |
| Indus | 54.2% | 57.6% |

All twelve Oman cells and all twelve Hormuz cells lie closer to Hormuz. Their different results show why sampling on the southern side alone may accomplish little. Sites near the point where routes diverge can constrain a one-point explanation more strongly. The [code](hubnetwork.py) specifies the six anchors, snaps a three-by-four array to model land and replaces duplicate cells with nearby unused ones. Snap distances reach 109 km in the Levant. The design assumes equally informative independent observations even for neighbouring cells.

The oldest group mean is 35,208 years ago, thousands of years after the proposed 70,000–45,000-year hub. People could have relied on coastal specialists for transport, seasonal food or information while most ancestors of later sampled communities came from inland. That history would require evidence about exchange, mobility and timing beyond this gradient. A well-connected community can matter politically without leaving a measurable extra distance slope.

## Reproduce

Run `sh replay_hubnetwork.sh` here with curl, uv and Lean via elan. The [reader](oahub.py) verifies both input hashes. [Numerical report](hubnetwork.txt) · [synthetic tests](test_hubnetwork.py) · [Lean checks](HubNetwork.lean). The tests recover a known mixture, perturb withheld outcomes and compare the Gaussian calculation with 100,000 simulated draws. Lean checks the route identities for integer distances. It does not validate the demographic model.
