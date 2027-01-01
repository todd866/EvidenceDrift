# When do pairwise summaries recover the burden of several problems at once?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FREALPAIRS.md). Please use public evidence only.

In a small breast cancer study, exact pair counts sometimes tell us more than our [constructed pancreatic cancer example](RASJOINT.md) might suggest. Adding information about other symptoms settled every ambiguous count we tested for six daily-life questions. The answer depends on the actual pattern of responses and the question being asked.

## A fixed question, different information

We used the [TBCRC049 source archive](https://doi.org/10.1038/s43018-026-01120-7) through the [same extraction](SYMPTOMDIMS.md) as before. Thirteen people had cycle 1 and follow-up. We dropped one incomplete visit. The six interference items cover activity, mood, work, relationships, walking and enjoyment of life.

Ask how many people had a rise of at least two points from baseline at some time on at least three of the six items. The rises can occur at different visits. The records give **five**. If we retain only the six item counts and their 15 pair overlaps, anywhere from **four to seven** is feasible. Add the 22 symptom counts and all their within- and cross-domain pair overlaps and only **five** is possible. The outcome still concerns the original six items.

| Definition of a rise | Ambiguous thresholds using six items | With all 28 items |
|---|---:|---:|
| First follow-up, at least one point | 3 of 6 | 0 |
| First follow-up, at least two points | 0 | 0 |
| Last follow-up, at least one point | 4 of 6 | 0 |
| Last follow-up, at least two points | 0 | 0 |
| Any follow-up, at least one point | 0 | 0 |
| Any follow-up, at least two points | 6 of 6 | 0 |

Each threshold asks how many people had rises on at least k items, k from 1 through 6. Across the same six definitions, pair counts within the 22 symptoms alone also fixed every threshold for the number of symptoms affected. These are related queries on one small cohort. The cutoffs are probes of information loss, without any claim about clinical importance.

In an exploratory check we added just one symptom at a time, retaining its overlaps with the six interference items. Four of 22 choices resolved all first-visit one-point ambiguities and two resolved all last-visit one-point ambiguities. No single choice resolved all six any-visit two-point questions.

## Why extra measurements can help

Imagine a table with a row per person and one binary flag per item. The single and pair counts fix its cross-product matrix G after adding a constant column. If Gv = 0 then the sum of squared row projections onto v is zero. Every possible row must obey that same linear constraint. With only 13 people and 28 flags, the matrix has rank at most 13. The extra constraints can rule out combinations that fit a smaller table.

The [checker](realpairs.py) excludes impossible patterns using exact linear relations and absent pair cells. It minimises and maximises the count under each threshold over nonnegative integer frequencies matching the summaries. For every main bound it verifies integer witnesses against the input counts and checks an integer-scaled dual inequality. The worst residual per pattern times 13 is subtracted before ruling out the next integer. Eleven auxiliary one-symptom endpoints needed the integer solver's zero-gap result instead of that independent dual check.

The exact margins were computed from available records. Published rounded correlations would give a different problem. Identification of these counts does not establish individual trajectories, simultaneous impairment, duration or treatment effect. The result also cautions against assuming that releasing detailed pair tables in a small cohort conceals higher-order information. Only aggregates are printed here.
