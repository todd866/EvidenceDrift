# Could we tell Hormuz from the Iranian uplands if we knew which was right?

> **Working analysis · open for review.** AI-assisted simulation and reanalysis of public group summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Hub%20resolution).

[Which ancient groups can change the ordering?](HUBPROXY.md)

**Two places 443 km apart give almost the same ordering of near and far across 81 sampled groups.** When we generate a genetic gradient from either location at roughly the observed strength, the higher correlation picks the right place only 56% of the time under independent Gaussian errors. The same exercise comparing the uplands with the Levant succeeds 85% of the time.

This helps explain how evidence for a broad region could survive while the history within it remains obscure. Families could have moved seasonally between elevations, joined a coastal exchange network, or spread from a predominantly inland refuge. Even the much simpler choice between two stationary sources is hard here.

## Where the geographical information comes from

We reuse the [published group summaries and route reconstruction](OOAHUB.md) based on [Vallini and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC10963722/). Their corrected allele sharing with Kostenki14 (KB) is expected to increase with distance from a source under the proposed expansion model. We compare our [previously selected upland maximum and shoreline candidate](GULFMARGIN.md) at 28.75°N, 52.75°E and 26.25°N, 56.25°E. Both were selected using these data. The calculations below describe this particular pair after selection.

| Groups | Upland correlation with KB | Hormuz correlation with KB | Correlation between distance predictions |
|---|---:|---:|---:|
| All 81 | .3411 | .3386 | .9963 |
| 54 with ancient dates | .8099 | .7975 | .9855 |
| 28 older than 5,000 years | .8169 | .8065 | .9972 |
| Exclude five Central Asian groups | .3276 | .3223 | .9983 |
| Exclude those five and a sixth nearby | .3305 | .3286 | .9991 |

Standardise each distance vector to mean zero and variance one. Square the difference at each group. **Five groups account for 51.7% of the sum**, in the block 30–40°N, 60–70°E. Their workbook labels are DashtiKozy_BA, Dzharkutan_BA, Geoksyur_C, Gonur_BA and SappaliTepe_BA. Kashkarchi_BA in the next block to the northeast adds 17.2%. Their mean ages span 3,050–5,053 years. The proposed hub dates to roughly 70,000–45,000 years ago.

The six provide 69% of this geographical contrast simply because of where they were sampled. This says nothing about their ancestry shares. Removing the first five actually increases the upland lead in the observed scores. Later movements into Central Asia could change the genetic comparison without changing the map.

## Let each location generate the data

Use the same 81 locations and let one standardised distance vector supply the signal. Add Gaussian noise. With signal coefficient r, the error standard deviation is √(1 − r²). The coefficient controls expected signal strength before sampling. The realised correlation varies. Choose whichever location has higher Pearson correlation with the simulated outcome.

| Fixed pair | Signal | Independent errors | Errors correlated .5 within 10° blocks |
|---|---:|---:|---:|
| Upland and Hormuz | .34 | 55.6% | 53.2% |
| Upland and Hormuz | .80 | 69.7% | 61.7% |
| Upland and Levant | .34 | 84.6% | 69.5% |

These are conditional recovery rates, **never probabilities of where people lived**. With the 54 dated groups alone and signal .80 the independent rate reaches 79.8%. Restricting to the 28 older groups drops it to 60.4% despite the strong observed gradient. Sample geometry matters alongside age and count. Varying the sea cutoff from −50 to −100 m or using direct distance keeps the full Hormuz comparison at 55–56% with signal .34.

For standardised vectors u and v, write d = u − v. The sign of d dotted with the outcome selects the winner. Under either source the expected margin in its favour is r times half the squared length of d. For noise correlation matrix C the margin variance is (1 − r²) dᵀCd. The table uses the normal CDF at the mean divided by its standard deviation. In 20,000 independent simulations per source at .34, upland and Hormuz recoveries were 55.74% and 55.60%. Noise correlations here are scenarios. The real error structure includes ancestry estimation, related histories and uneven time depth.

Two checks on the actual KB scores give a similar warning.

- A coordinated change of just .0294 outcome standard deviations in root mean square along d would tie the scores. This is the shortest possible shift by orthogonal projection. It is an adversarial direction, with no estimate of its likelihood.
- Leave out each occupied 10° block, fit an intercept and slope on the other groups, and pool squared prediction errors over held-out groups. Root mean squared errors in full-sample KB standard deviations are .99854 upland and .99849 Hormuz. With dated groups alone they are .633 and .652. Site selection used the full sample, so this checks slope transfer only.

The most informative additional evidence would date movement across the two sides of the upland–coast divide during the proposed occupation. Even a precisely located demographic source would leave open where boatbuilding, exchange or other skills developed.

## Reproduce

Run `sh replay_hubpower.sh` here with uv, curl and Lean via elan. The [input reader](oahub.py) verifies both source hashes. Main routes use a −80 m elevation cutoff and fivefold water cost. The Levant comparison uses the nearest eligible cell to 33°N, 36°E. [Calculation](hubpower.py) · [all scenarios](hubpower.txt) · [tests](test_hubpower.py) · [Lean](HubPower.lean). Lean checks the equal-norm algebra in scaled integer units and cancellation of shared terms. It makes no claim about human history.
