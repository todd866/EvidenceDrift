# How much sharing crossed the boat master's circle without a return tie?

> **Working reanalysis · open for review.** AI-assisted arithmetic on published household aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Lamalera%20mutual%20ties). The original software output would help identify the likelihood convention.

**At least 206 of the village's 1,023 one-way food-sharing ties ran from boat-master households to households without a boat master.** Those 25 households made up 7.9% of the village and accounted for at least 20.1% of its one-way ties. The result uses the raw sharing pattern and survives uncertainty about the sign of the [adjusted leadership coefficient](BOATLEDGER.md).

This puts a lower limit on the reach of a political relationship if giving food helped sustain one. It leaves the currency of any return open. A recipient might supply repairs, political backing, a place for a child to learn or food the next season. A crew member might also have a standing claim on help during [an absence](CREWCALENDAR.md). A one-way tie records no reverse recurrent food tie in this survey.

## Which households could account for the difference?

I treat [Nolin's reciprocity paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014574/) and [status paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3398706/) as analyses of the same network. Both describe 317 Lamalera households and 3,111 directed ties from the 2006 season. The former reports 2,088 directed ties with a reverse tie. These form 1,044 mutual pairs. Another 1,023 pairs have just one direction. The remaining 48,019 pairs have neither.

The [reconstructed status margins](BOATLEDGER.md) give 549 ties from boat-master households and 343 to them. Ties inside the group contribute equally to both counts. Mutual ties across the boundary do too. The remaining outward ties must exceed the remaining inward ties by 206. Thus the group has at least 206 outward one-way ties even if every incoming tie has a return. Each pair counts once in this difference. Several boat masters can give to the same household.

| Group | Minimum one-way ties to outsiders | Minimum one-way ties given per group household | Maximum per household outside group | Missing reverse ties needed to erase the guaranteed lead |
|---|---:|---:|---:|---:|
| Boat master | 206 | 8.24 | 2.80 | 137 |
| Harpooner | 141 | 3.92 | 3.14 | 29 |
| Master carpenter | 95 | 5.00 | 3.11 | 36 |
| Senior official | 95 | 7.31 | 3.05 | 56 |
| High wealth | 0 | 0 | 3.59 | 0 |

The means count all outgoing one-way ties, including any within a group. For boat masters the comparison least favourable to a lead is 206/25 against 817/292. Add missed replies only to their outgoing one-way ties. With 136 replies they still lead. With 137, the minimum falls to 69/25, below 817/292. This is a targeted sensitivity check. It assumes no other reporting changes. It does not estimate how many replies went unrecorded.

For each row separately the program places all group ties across the boundary, pairs off as many directions as possible and fills the remaining village counts with pairs outside the group. It also checks the opposite extreme of no mutual ties touching that group. Both have enough distinct pairs. These constructions respect the listed margins and village counts only. Roles overlap, so the rows cannot be added or assumed jointly attainable. The table counts ties, with no adjustment for harvest rights, productivity or location.

Only 1,183 of the 3,111 directed ties were reported by both endpoints in the [reciprocity study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014574/). Agreement that A gave to B and a report that B also gave to A are separate observations. Uneven recall is a serious uncertainty here.

## How much information does the reverse tie provide?

The same counts reproduce two different scores for the model with edges and mutuality alone. In Tables 1–2 of the reciprocity paper, the reported reduction in residual deviance relative to density alone is 44.9%. That number closely matches predicting each direction **given the other direction**. If the task is to predict the whole pair from scratch, the reduction is 22.4%. This distinction matters for reconstructing an economy from fragmentary evidence.

| What is scored | Minus twice the fitted log score | Reduction from independent directions |
|---|---:|---:|
| Independent directions at observed density | 27,726.81 | — |
| Joint outcome of each pair | 21,508.65 | 22.43% |
| Each direction conditional on its reverse | 15,290.50 | 44.85% |

The published residual deviance is 15,290. At the exact fit the conditional score is 15,290.4985. At the printed coefficients it is 15,290.5012. This agreement identifies a plausible scoring convention. It does not identify which estimation algorithm or software path produced the table.

With only density and mutuality, the fitted joint distribution puts the observed frequencies on empty and mutual pairs and splits the one-way frequency equally between orientations. For any pair, multiply the two conditional probabilities. The product equals the squared joint probability divided by the product of the two marginal probabilities. Taking logs and adding across pairs gives the conditional score as twice the joint score minus the independence score. The two percentage reductions therefore differ by exactly a factor of two at this fit. Neither percentage measures how much sharing was motivated by an expectation of repayment. This identity need not carry over to richer models with different fitted margins.

For an ancient landing, an observer who already knows who fed a household has a substantial clue about where some of its catch might go. A historian with no surviving transfer records faces the harder joint question. Both perspectives leave room for leadership, repeated exchange and obligations paid in other forms.

[A reporting sensitivity analysis](BOATRECALL.md) separates confirmation by two households from food moving both ways.

## Replay

Run `sh replay_boatmutual.sh` here with Python 3 and Lean 4.36.0 via elan. The [calculation](boatmutual.py) uses the [baseline reconstruction](boatledger.py). [Output](boatmutual.txt) includes both readings of the score. [Tests](test_boatmutual.py) enumerate all directed four-household graphs and compare the two score formulas on small counts. [Lean](BoatMutual.lean) checks the boat-master lower bound and reply threshold. It does not validate network reporting or likelihood assumptions. [Replay script](replay_boatmutual.sh).
