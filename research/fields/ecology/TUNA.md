# How far out did the fishers of eastern Timor have to go?

> **Working note · open for review.** AI-assisted comparison of published counts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Asitau%20Kuru%20fish). The Square C calculations use the UCL manuscript version. A check against the excavation catalogue would help resolve the phase totals.

[What did the earliest human enamel sample record?](WALLACEA.md)

[Was the modern fishing channel open during the earliest phase?](JACO.md)

**At Asitau Kuru, formerly called Jerimalai, people could have needed considerable skill to catch fish close to land.** Deep water approaches the coast. In the first two phases of one excavation, the share of pelagic fish rises when counting specimens and falls when counting the minimum number of individuals. Neither measure gives the distance travelled to catch them.

## Two histories for the same catch

A crew might time its departure to reach feeding fish in a nearby channel, troll a baited line and return before the current changes. Another crew might search farther out for the same fish. Both could leave vertebrae at the shelter. The second history demands greater range. The first could still reward knowledge of seasonal runs, boat handling and agreements about who uses a productive passage. A third possibility is that some fish came within reach of people on land. The bone counts cannot assign shares to these histories.

The [original study](https://doi.org/10.1126/science.1207703) placed the earliest Square B phase around 42,000–38,000 years ago and acknowledged uncertainty about gear. A broken shell hook from Square A was placed much later, around 23,000–16,000 years ago. A line is a reasonable inference for a hook. Neither that hook nor [cord preserved in France](MARAS.md) establishes the use of nets in the first Timor phase.

The [inshore critique](https://openresearch-repository.anu.edu.au/server/api/core/bitstreams/65cb1300-b211-43ef-8904-826b57794ed5/content) stresses the diversity of the mackerel family and the dangers of local currents. The [later field study](https://doi.org/10.1080/00438243.2023.2192518) describes fishers trolling from boats in the channel by Jaco Island and reports seasonal skipjack catches. This is a useful counterexample to treating either local danger or a tuna identification as decisive about range. The modern channel, gear and fish distribution may differ from their Pleistocene counterparts.

For a reconstruction around 100,000 years ago, I would allow a coastal community to build complex skills through short, repeated journeys. The Timor finds are much later. They illustrate how the surviving evidence might look, and cannot date the emergence of seafaring or identify a political system.

## Square B, the direction changes with the measure

I kept the categories in [Table 3, PDF p. 5](https://openresearch-repository.anu.edu.au/bitstreams/395b3624-7aba-44e8-ae54-08a923e67615/download#page=5). The pelagic category includes five families. The table counts identifiable specimens (NISP) and estimates a minimum number of individuals (MNI).

| Phase | Pelagic specimens / total | Pelagic minimum / total minimum |
|---|---:|---:|
| I | 72/104 · 69.2% | 26/53 · 49.1% |
| II | 218/282 · 77.3% | 41/89 · 46.1% |
| III | 932/1,423 · 65.5% | 111/324 · 34.3% |
| IV | 403/1,013 · 39.8% | 84/330 · 25.5% |

The early reversal also occurs for Scombridae alone. Specimen share rises from 59.6% to 64.2% while minimum share falls from 34.0% to 25.8%. Phase IV prints 24.0% for the pelagic minimum. Summing the five family rows gives 84 and dividing by 330 gives 25.45%. The broad late decline survives that discrepancy.

One fish can leave many identifiable bones. Different fish can leave parts that count towards the same minimum. Aggregating deposits of different duration also changes how much the minimum can compress the count. Cemented deposits affected early recovery. Neither series measures calories, crew size or trips. Applying an independent-trials test to each bone would ignore those relationships.

## Square C, which period owns the 889 specimens?

The [2026 global synthesis](https://doi.org/10.1073/pnas.2512066123) associates a count of 889 Scombridae with Pleistocene and early Holocene deposits. I matched the split columns of Table 1 in the [UCL manuscript, PDF pp. 36–44](https://discovery.ucl.ac.uk/id/eprint/10197753/1/rwar-2022-0056.pdf#page=36) by row position. Its middle phase combines early and middle Holocene. The table gives **806 across the first two phases**. Adding 83 Neolithic specimens gives 889. This difference leaves Scombridae ahead of Carangidae in each of the two earlier periods and behind them in the last.

| Square C | All specimens | Indeterminate row | Scombridae | Carangidae | Skipjack species row |
|---|---:|---:|---:|---:|---:|
| Pleistocene | 476 | 398 | 30 | 19 | 1 |
| Early/middle Holocene | 13,860 | 11,439 | 776 | 396 | 86 |
| Neolithic | 2,264 | 1,717 | 83 | 102 | 4 |

The species row is nested within the family. The single Pleistocene skipjack identification is more informative about species than the family label, which also includes mackerels and bonitos. The broad phase alone cannot date that bone to the first occupation. I kept the squares separate because their phase boundaries and identification procedures differ.

## What could the unidentified material change?

Removing only the indeterminate row gives 30/78 versus 776/2,421, or 38.5% versus 32.1% Scombridae. Keeping all remains gives 6.30% versus 5.60%. The latter comparison counts known assignments as a share of the entire assemblage. It provides lower bounds for the shares under complete identification, assuming existing identifications stand.

If the same fraction of each indeterminate pool belongs to Scombridae, the Pleistocene share stays higher. Both its starting share and its indeterminate fraction are greater. But let p and h denote additional assignments in the Pleistocene and early/middle Holocene. The latter overtakes the former exactly when

    476 × h > 46,424 + 13,860 × p.

With no additional Pleistocene assignments, 98 of 11,439 Holocene indeterminate specimens suffice. If a quarter of both pools are assigned in a continuous sensitivity model, another 1.18 percentage points of the Holocene pool brings the shares to parity. These are hypothetical thresholds. No missing specimens were identified by this calculation.

## Reproduce

The [script](tuna.py) downloads the three quantitative sources to a temporary directory, verifies hashes and checks the phase sums. The [output](tuna.txt) includes family minima and additional scenarios. The [tests](test_tuna.py) independently sum the pelagic family rows and check all 399 possible Pleistocene reassignment counts. [Lean](Tuna.lean) checks the reversal and the missing-data inequalities given the counts. It cannot infer where a fish was caught.

```sh
set -eu
uv run --python 3.13 --with pymupdf==1.28.2 python tuna.py > /tmp/tuna.out
diff -u tuna.txt /tmp/tuna.out
uv run --python 3.13 --with pymupdf==1.28.2 python -m unittest test_tuna
lean +leanprover/lean4:v4.36.0 Tuna.lean
```
