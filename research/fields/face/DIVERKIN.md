# When did the reef open to other families?

> **Working simulation · open for review.** AI-assisted analysis of invented histories. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Reef%20access%20and%20kinship). Only synthetic frequencies enter the model.

A village could rely on specialist divers for centuries while changing who can become one. Suppose a few families train their own children and mostly marry within the occupation. Later, apprenticeships and partnerships open up. What would be different if the same village began with open recruitment and families secured exclusive access later?

**The order can double the final frequency of a beneficial variant.** In one example, early closure gives the variant time to become common in diving families. When access opens, their descendants carry it into other occupations. Newcomers also bring fresh genetic variation into diving families, where selection continues. Reverse that history and the variant ends up much more common among divers themselves, yet much rarer across the village.

| First 308 generations → last 308 | Divers | Others | Whole village |
|---|---:|---:|---:|
| More closed → more open | 51.49% | 49.38% | 49.59% |
| More open → more closed | 94.32% | 16.71% | 24.47% |

These villages have identical starting frequencies, specialist shares, cumulative exposure and time under each set of rules. A survey of only the specialists would rank the histories backwards for the village as a whole. A survey of only the first village today would find almost no occupational difference despite a long history of selection confined to one occupation.

## A community can specialise in generalism

[Singh and Glowacki](https://doi.org/10.1016/j.evolhumbehav.2022.07.003) make room for diverse social histories. One way to sustain a broad repertoire is to distribute expertise across households. Access to training, rights over productive places and marriage ties can then change together or separately. [UNESCO's account of Jeju](https://ich.unesco.org/en/RL/culture-of-jeju-haenyeo-female-divers-01068) describes families, schools and associations transmitting diving knowledge, alongside cooperatives holding fishing rights. That gives us a reason to distinguish several routes of transmission. It supplies none of the probabilities below.

Imagine a submerged settlement whose descendants move inland. A physiological variant might survive the loss of the reef, the occupation and the rules of access. Even a perfect genetic survey of descendants would need help reconstructing that sequence. For a surviving coast, a useful pairing would be records of who could train over multiple cohorts and how frequently partners came from outside those families. [Changes in the workforce](COHORTS.md) alone capture only part of that history.

## Two dimensions of access

Every generation a tenth of each sex specialises. With probability h children follow their mother's role, otherwise they draw from the village proportions. With probability m fathers are drawn from across the village, otherwise from the mother's occupation. In the more closed period h = .999 and m = .005. In the more open period h = .8 and m = .4. These are probabilities of using a rule. A village draw can still match the mother's role.

With both rules held constant for 616 generations, the h yielding the largest village frequency changes as partners mix. The search covers 1,001 equally spaced h values per row.

| Village partner draw m | Best h on grid | Village frequency there |
|---:|---:|---:|
| 0 | .960 | 59.78% |
| .05 | .984 | 59.52% |
| .10 | 1 | 58.63% |
| 1 | 1 | 32.08% |

At m = 0, random recruitment gives 29.92%. Complete occupational inheritance gives just 11.80%. Even fixation among specialists leaves the other nine tenths at their initial 2%. At m = 1, occupational inheritance alone cannot seal off the group. The interior peak disappears from this grid. Maximising final frequency is a mathematical comparison, with no implication that villages sought that outcome.

## When order barely matters

Repeat the two periods in shorter blocks over the same horizon. For each block length, reverse which one comes first.

| Generations per block | Closed first | Open first | Gap in percentage points |
|---:|---:|---:|---:|
| 1 | 38.994% | 38.991% | 0.003 |
| 14 | 43.47% | 43.29% | 0.18 |
| 77 | 54.25% | 48.69% | 5.56 |
| 308 | 49.59% | 24.47% | 25.11 |

Across 36 combinations of starting frequency (.002, .02, .2), specialist share (.02, .1, .25) and per-copy advantage (.005, .02, .05, .1), the closed-first sequence ends higher in all 36 at 308 generations per block. At one generation per block the sign reverses in eight cases and every absolute gap is below .003 percentage points. Even with long blocks, reducing the baseline advantage from 5% to 0.5% shrinks the 25.11-point gap to **0.006 points**. The grid counts describe chosen scenarios, with no historical probabilities attached.

## How to check the calculation

Both groups begin in Hardy–Weinberg proportions at 2%. Among specialists of either sex, a parent with K copies contributes in proportion to 1 + .05K. Others contribute equally within their role. Each role keeps its share of parent draws. This differs from pooling reproductive weights village-wide in [DIVERREACH](DIVERREACH.md). The duration and effect are illustrative. This extends [ISLANDWORK](ISLANDWORK.md) by tracking all three diploid genotypes, separating occupational inheritance from partnership and applying selection to both sexes.

After weighting, let x and y be the two gamete frequencies and P their village mean weighted by role shares. For mothers in a role with frequency u, combine independent Bernoulli draws with probabilities u and (1−m)u + mP. Mix those offspring distributions according to the training rule. The next role gap is h(1−m/2)(x−y). Mixing conserves P at that step, while changing which genotypes face selection next.

For specialist share q and increment s, the village gain per generation is q s Var(K) / [2(1 + s E[K])] using preselection specialist moments. With counts a,b,c for zero, one and two copies, the variance numerator over squared group size is ab + 4ac + bc. [Lean](DiverKin.lean) checks that integer identity only. [Tests](test_diverkin.py) enumerate parental pairs independently for one mixed case, check the gain and gap, neutrality, isolation and both long sequences.

Run `sh research/fields/face/replay_diverkin.sh` from the public root with uv and Lean installed. The [replay](replay_diverkin.sh) pins versions and compares [model](diverkin.py) output with [all reported rows](diverkin.txt).

The model omits drift, migration between villages, population growth, sex differences, costs outside diving and feedback from success to access. It tracks one hypothetical locus. It cannot establish an ancient swimming adaptation, explain brow shape, date maritime institutions or recover the politics of a living population.
