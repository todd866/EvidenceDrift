# What disappeared when both depression scores improved?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBOULDERITEMS.md). Please use public evidence only.

Between treatment end and the one-year assessment, 54 participants scored lower on both the interviewer-rated MADRS and the self-reported PHQ-9. **For 14 of those 54, both instruments recorded worsening in the same symptom area and improvement in another.** Requiring at least two MADRS points of movement in each direction leaves six.

This exploratory analysis uses [Luttenberger et al.'s randomized psychotherapy trial](https://doi.org/10.1111/bjc.12347) and its [unimputed data](https://doi.org/10.5281/zenodo.5645184). It pools the two groups for the descriptive counts. We asked whether the item changes share information after holding fixed the changes in both totals.

## What counted as agreement?

Each scale had to move up on one paired item and down on a different pair for the same participant. Lower scores indicate less difficulty. A tie counts in neither direction. Totals use all nine PHQ items and all ten MADRS items. We required complete items at both ends of each interval.

| Area | PHQ item | Deposited SIGMA item |
|---|---:|---:|
| Interest or feeling | 1 | 8 |
| Reported sadness | 2 | 1 |
| Sleep | 3 | 4 |
| Energy or lassitude | 4 | 7 |
| Appetite | 5 | 5 |
| Concentration | 7 | 6 |
| Death or self-harm thoughts | 9 | 10 |

These are approximate matches from the file labels. The [PHQ](https://pmc.ncbi.nlm.nih.gov/articles/PMC1495268/) includes both directions of sleep and appetite disturbance. Items differ in wording, range and timing. The last pair differs in scope. Removing it leaves 13 of 54. The interviews shared participants and assessment occasions. Concordance does not establish independent clinical verification.

## Keep both score changes fixed

For each interval, exchange entire MADRS item-change profiles only among people in the same assigned arm with exactly the same MADRS total change. Leave each PHQ profile intact. A participant whose two totals improved still has two improving totals in every rearrangement. The exercise breaks the link between the two symptom profiles while preserving the actual combinations of changes inside each instrument.

| Interval | Complete | Both totals improved | Opposed changes agreed | Mean after exchange | Share of exchanges at least as high |
|---|---:|---:|---:|---:|---:|
| Treatment end to one year | 119 | 54 | 14 | 8.12 | 0.1485% |
| Baseline to treatment end | 140 | 89 | 13 | 6.52 | 0.0334% |

Of the 54 in the first row, 38 had at least one alternative profile available by arm and score change. The other 16 stayed fixed. For the stricter two-point MADRS rule, the first row gives six against a mean of 2.10. As a separate check, of all 5,040 possible one-to-one mappings of the seven item pairs, only the displayed mapping reached 14 in that interval. Eight mappings reached 13 during treatment.

The shares describe exact rearrangements under a chosen exchangeability assumption. Baseline profiles, floor effects, common assessment context and correlated reporting may all contribute. The mapping and checks are exploratory. The earlier interval shares participants and a visit with the later one. Neither test estimates a treatment effect or establishes clinically important worsening.

## What could an audit recover?

A table of total changes would retain the same 54 people under every exchange. It cannot distinguish a pattern in which sleep worsened while concentration improved from one in which the opposite happened. Keeping the paired symptom changes makes that question answerable. [Tracking response between visits](BOULDERJOINT.md) reveals a separate loss when only group rates are retained.

[Code](boulderitems.py) verifies the source hash and counts assignments exactly by subset recursion within each stratum, then combines their distributions. It checks small strata against direct enumeration. Only aggregate results are printed.
