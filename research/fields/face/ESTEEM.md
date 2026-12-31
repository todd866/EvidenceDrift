# Who has to fight when a community gets more powerful?

> **Working reconstruction · open for review.** AI-assisted synthesis, aggregate reanalysis and a hypothetical exposure model. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Standing%20and%20coalitions).

**A community could become more capable of imposing its will while most of its members became less accustomed to being hit.** That is the version of the coastal hypothesis I would pursue first. It gives social complexity a way to change the value of physical protection even before anyone invents a better weapon.

## A year in a landscape we mostly lost

Imagine a household about 100,000 years ago. At one time of year it joins relatives near the mouth of a river. At another it follows animals inland. A dangerous stretch of open ground makes it worth travelling together. At the shore, knowing when it is safe to cross and knowing which family will share food on arrival can be equally valuable. A family that loses the right to return might spend the next decade at a spring. If the shore is later submerged, we could mistake the place where they took refuge for the habitat that shaped their skills.

I favour repeated movement among productive places over a permanent division into two kinds of people. There are positive reasons for that judgement. [Ysterfontein](../ecology/YSTER.md) shows how rapidly repeated shore use could accumulate material. The [Klasies River assemblage](../ecology/GIANTPREY.md) puts seals and giant buffalo in the same early phase. A shore could offer a portfolio of opportunities, including large terrestrial game. [Ga-Mohana](../ecology/SPRINGS.md) also makes an inland spring a plausible first choice. These sites illustrate alternatives across space and time. The household, its travels and its loss of access are conjectures.

Where a chain of productive landings supported frequent visits, I would expect unusual returns to people who could arrange safe passage, remember debts and settle claims between families. If the best partners could leave, leaders had a reason to protect specialists who were poor fighters. Where a few families could close the only landing, those same abilities could help organise coercion. [Comparisons of fishing rights](../ecology/FISHSTORE.md) leave considerable room for both histories. Predators and dangerous prey could raise the cost of leaving even where nobody formally owned anything.

A particularly consequential change would be **who backs whom in a dispute**. Someone could become valuable enough to defend without being able to defend himself. In turn, the people who do the defending could gain allies, recognition and opportunities to start families. Their children might enter completely different roles. Technical achievement, coalition power and fighting reputation could therefore rise together while exposure to blows became less widespread.

## How much standing is shared with fighting ability?

In [two Tsimane communities](https://doi.org/10.1098/rspb.2010.2145), men ranked others from photographs for likely success in a one-on-one confrontation and for community influence. The two ratings correlated 0.651 after adjustment for log age. The study included 57 men from one community and 31 from the other. I used the Table 1 correlations with two family outcomes to ask how much information each reputation added once the other was known.

| Outcome after age adjustment | Fighting alone adds | Influence alone adds | Shared | Joint |
|---|---:|---:|---:|---:|
| In-pair births | 1.56% | 3.62% | 9.19% | 14.38% |
| In-pair surviving offspring | 1.28% | 6.16% | 11.82% | 19.26% |

Entries are percentage points of residual variance. Each of the first two columns gives the gain from adding that rating **last**. Most of the joint prediction overlaps. The extra information in influence is about 4.8 times that in fighting reputation for surviving offspring. Even if the measures were perfect, this could happen because formidable men gain influence, because influential men gain backers, or because health and kin connections help with both. A man judged able to win might rarely fight. The larger contrast for survivors does not isolate a child survival effect.

For correlations f and i with an outcome and r between ratings, the fighting increment is (f − ri)²/(1 − r²). Exchange f and i for the other increment. Joint R² equals i² plus the fighting increment. The shared part is what remains after both increments are removed. I used the rounded table entries as one correlation matrix per outcome, assuming comparable cases and adjustments. This is a descriptive re-expression of the paper's data, related to its Table 2 model 3, with no new sample or uncertainty estimate. Household history, rater effects, village differences and the timing of status relative to parenthood all matter.

A [longitudinal network study](https://pubmed.ncbi.nlm.nih.gov/37588539/) helps interpret that overlap. Formidable and high-status men were more likely to be named as providers of support over time. Evidence for receiving support was mixed. Most disputes were verbal. Nominations cannot show who intervened in a particular confrontation. Even the capacity to enlist a physically impressive ally could help settle matters without a blow.

The [33-society synthesis](https://doi.org/10.1073/pnas.1606800113) found little separation by status measure or broad subsistence category. That weighs against assuming a simple progression from fighting to expertise as economies change. Similar average returns to hunting and strength could arise when the best hunters are also the strongest men, or when different people prosper by different routes. The two-community calculation shows why the overlap matters. Neither study provides an ancestral baseline.

## What happens to the risk?

Give ten people ten disputes. Each dispute exposes one person to at most one facial blow with probability 0.10. Compare personal defence, rotating support and two regular defenders. Then allow backing to deter half the blows, or add one independent [public contest](CONTESTS.md) per person with a 0.10 chance of a blow.

| Hypothetical history | Expected blows | Expected people hit at least once | Highest individual risk |
|---|---:|---:|---:|
| Personal defence or equal rotation | 1.00 | 1.00 | 10% |
| Two regular defenders | 1.00 | 0.82 | 41% |
| Two defenders with deterrence | 0.50 | 0.45 | 23% |
| Same deterrence plus public contests | 1.50 | 1.41 | 30% |

Concentration alone reduces the number of people hit, even at exactly the same total violence. Deterrence can halve total blows while **more than doubling** risk for the most exposed. Public trials can then put most people back at risk. Personal defence and rotation are indistinguishable by these counts despite very different politics.

For n independent calls with risk p, the probability of at least one blow is 1 − (1 − p)ⁿ. Each extra call adds less to that probability than the last. The calculation assumes one exposed person per dispute, equal risks per call within a scenario and no change of behaviour after injury. It misses brawls, paired opponents, targeted repetition and incapacitation. It models blows, not fractures or burial samples.

## What I would expect to survive

I would look for **repeat injuries among a minority alongside wider evidence of cooperation**. Compare healed injuries per affected person with the fraction affected, within similar ages and preservation conditions. A decline in both would fit widespread deterrence. A decline in prevalence alongside more repeated injury would raise the possibility of concentrated defence, persistent victimisation or repeated sporting contests. Individuals who die at the first event cannot accumulate healed injuries. That can obscure even the direction of change.

The strongest implication for facial evolution concerns the distribution of protection's benefits. [Two skull models](TRANSFER.md) give a reason to take protection from high blows seriously. [Swimming mechanics](TRIM.md) give much less reason to assume a large cost for a few grams near the brow. If defenders rotate across generations, a role with repeated exposure may be open to almost any lineage. If the role is inherited, [selection can differ sharply between families](ROLES.md). Claims about inherited facial change still need injury consequences, developmental costs, transmission and reproductive outcomes in the same history. A face alone cannot tell us who held political power.

## Reproduce

From this directory with Python 3.11+ and Lean 4.36.0, run

```sh
python3 esteem.py | diff -u esteem.txt -
python3 -m unittest test_esteem
lean +leanprover/lean4:v4.36.0 Esteem.lean
```

[Code](esteem.py) · [all scenarios](esteem.txt) · [tests](test_esteem.py) · [Lean](Esteem.lean). The tests enumerate all 1,024 hit patterns at baseline for four allocations. Lean checks the majority overlap for surviving offspring, the change in marginal risk under concentration after clearing denominators, and the two-defender comparison. These checks verify arithmetic under the stated assumptions.
