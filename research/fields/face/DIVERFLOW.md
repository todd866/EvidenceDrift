# When can a diving sample get the direction of island change wrong?

> **Working simulation · open for review.** AI-assisted comparison of hypothetical settlement histories. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Diving%20and%20arrival%20timing). Historical evidence on entry into fishing communities would help constrain this model.

[A follow-up](REEFENTRY.md) separates delays in membership from turnover among established divers and checks both against modern Seogwipo records.

A survey recruits equal numbers of divers and other women. A tenth of local women dive. Families arriving from elsewhere initially work on land, and their daughters can enter diving later. **In this example, a recent influx makes an allele look more common in the survey even though it is less common across the island than under gradual settlement.** There is only a short window for that reversal.

The comparison uses the [Jeju study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12129667/) as a scale reference. The authors report C at rs66930627 at 33% in Jeju and 7% in mainland Korea. They report an association with diastolic blood pressure during simulated diving. Neither the occupational frequencies behind the 33% nor an ancient source frequency follows from those figures. [Sample composition](JEJUPOOL.md) matters even in a single generation.

## Two histories with the same reproductive advantage

| Arrivals before mating | Divers | Other women | All islanders | Equal numbers by occupation |
|---|---:|---:|---:|---:|
| 1% each generation | 35.80% | 30.20% | 30.76% | 33.00% |
| One influx at the last mating | 39.48% | 27.58% | 28.77% | 33.53% |
| Same influx one generation earlier | 36.55% | 28.11% | 28.95% | 32.33% |

The entries are expected allele frequencies in the final offspring cohort, with women classified by the work they enter. The model omits sampling noise. The late influx leaves diving mothers drawn entirely from long-established families. It changes the rest of the maternal pool and the fathers immediately. The next generation mixes those histories again. Sampling more than **41.6% divers** reverses the order of the first two rows, since the sample frequency is the other women's frequency plus the diver fraction times the occupational gap.

With immediate entry for 5% of incoming women, half the normal participation rate, the late and gradual surveys give 32.01% and 32.75%. With 10% entry they give 30.39% and 32.51%. The reversal disappears in both comparisons. Even with no immediate entry, two of twelve combinations of arrival rate and source frequency in the sensitivity grid lack the reversal. A half-point survey contrast would be difficult to detect in a small sample.

## What was held constant?

I used the [earlier calculation](ISLANDWORK.md) to set a common starting point of 23.56%. This is the value that reaches 33% under the paper's recent coefficient of 0.021 applied to everyone for 45 generations under an additive convention. It is a benchmark, not an ancient measurement. The study also considered other time histories.

Each generation an equal fraction of adult men and women is replaced before reproduction. Incoming adults have the reference frequency of 7% and random-mating genotype proportions. Each occupational group replaces residents with newcomers one for one in its assigned slots. Fathers come from across the island. Daughters of divers have priority for the fixed tenth of places, with random draws within maternal groups. Sons and daughters inherit one copy from each parent. No genetic effect operates outside diving women.

I set expected reproductive contributions among divers to 1, 1 + s/2 and 1 + s for zero, one and two copies. Solving once for a 33% balanced survey under gradual arrivals and no immediate entry gives **s = 0.5983**. That is a demanding 59.8% advantage for two copies, imposed to match a target. The table keeps it fixed. The same target without arrivals requires 32.6%. Neither is a measured fertility effect. The [full results](diverflow.txt) also solve separately for an island-wide target and vary daughter recruitment.

The single influx replaces 1 − 0.99⁴⁵ or 36.38% of adults. This matches the cumulative replacement under uniform mixing. Restricted entry protects some maternal lines from repeated replacement. Matching the neutral final island frequency exactly instead requires 36.37% in the main comparison. The late island and survey then give 28.78% and 33.53%, preserving the reversal.

For an older coast, a small specialist group could pass variants to people who never dive while retaining privileged access to work. A cross-section could then reflect the arrival of other families as well as selection among established ones. This model leaves out drift, bottlenecks, changing source populations and differences in marriage patterns. It supplies no evidence that these arrivals happened on Jeju, that diving caused the association, or that the marker affects skeletal form.

## Reproduce

Run `sh replay_diverflow.sh` here with curl, uv and Lean 4.36.0 via elan. The [replay](replay_diverflow.sh) uses [source checks and inheritance functions](islandwork.py) with pinned article and supplement hashes. [Simulation](diverflow.py) · [tests](test_diverflow.py) · [Lean](DiverFlow.lean). Lean verifies the change in ordering between 41% and 42% sampling given the numerical frequency intervals. The trajectories and fitted coefficients are numerical.
