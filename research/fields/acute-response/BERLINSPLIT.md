# Does the Berlin result survive a different age mix?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBERLINSPLIT.md). Please use public evidence only.

The same three-domain count protected the direction of a breast clinic comparison in 98 of 100 held-out halves. Yet when we applied the age distribution of the cancer group to both groups, the retained summaries allowed the comparison to reverse. The individual records still put the cancer group higher.

In the [Berlin baseline study data](https://doi.org/10.17632/wrhr5862cb.4), we ask whether more people with breast cancer or DCIS than with other breast diseases (excluding fibroadenoma) crossed [published thresholds](https://pure.uva.nl/ws/files/48393817/1_s2.0_S0895435619307085_main.pdf#page=5) in at least three of five functioning domains. The rule and the choice of 60 as an age cut are exploratory. We use the [same 729 and 479 records and definitions](BERLINCLINICAL.md) as before.

## Choosing a summary without the test half

We shuffled within each diagnosis group for 100 seeds. For each training half we ranked ten triples by the certified lower bound on the cancer-minus-comparison difference in proportions, given all ten binary pair tables and the count crossing that triple together. We selected the highest bound even when it was negative. All 100 winners were unique and selected physical, cognitive and social functioning. Only then did we evaluate that choice using the held-out summaries.

| Test-half information | Times it guaranteed a positive gap |
|---|---:|
| Pairs alone | 22/100 |
| Pairs plus one uniformly chosen triple, exact average across choices | 44.2% |
| Pairs plus the training winner | 98/100 |
| Pairs plus the best triple selected on the test half itself | 98/100 |

The observed gap was positive in all 100 test halves. In two, every single-triple option admitted a reversal. These are overlapping internal splits of a cohort already used to develop the question. They do not constitute 100 independent replications or validation at another hospital.

## Changing the population

Hold the selected triple and pairs fixed separately within each age band. The lower bounds below are attainable in alternative binary tables. They measure what can be inferred from summaries, without sampling uncertainty.

| Age | Cancer/DCIS | Other | Observed gap | Lowest compatible gap |
|---|---:|---:|---:|---:|
| Under 60 | 123/462 | 53/451 | +14.87 pp | +7.43 pp |
| 60 or older | 69/267 | 9/28 | −6.30 pp | −20.56 pp |

Only 28 people in the comparison group were 60 or older. The observed gap in that band is imprecise (two-sided Fisher p = 0.50). Moving the split to 50 gives +0.62 percentage points in the older band. There is no basis here for a biological boundary at 60.

To standardise both groups to the same age mix, weight both age-specific gaps by the same proportions. This keeps the within-band distributions fixed. At **26.55% aged 60 or older** the worst compatible gap reaches zero. This is where the guarantee runs out, not where the observed difference reverses.

| Target age distribution | Aged 60+ | Observed standardised gap | Lowest compatible gap |
|---|---:|---:|---:|
| Other breast diseases | 5.85% | +13.63 pp | +5.80 pp |
| Pooled | 24.42% | +9.70 pp | +0.60 pp |
| Cancer/DCIS | 36.63% | +7.12 pp | −2.82 pp |

The [checker](berlinsplit.py) uses exact rational checks for lower bounds and verifies integer alternatives against the supplied tables. The two age bands can be varied independently, so their separately attainable minima can occur together. The [original overlap analysis](BERLINTRIPLES.md) concerns an unstandardised comparison. Publishing the count meeting the rule in each diagnosis and age stratum would settle these standardisations directly. It would still leave sparse data in the older comparison group.
