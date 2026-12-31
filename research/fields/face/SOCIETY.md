# What might political life leave in a jaw?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fface%2FSOCIETY.md). Please use public evidence only.

[Who uses force when other people settle a dispute?](DISPUTES.md)

A reputation for retaliation could reduce the number of people willing to start a dispute while increasing the probability that a dispute already under way becomes violent. Councils, compensation and third-party enforcement could alter either step. A separate path runs through food access, cooking, work and childhood growth. A political explanation of skeletal change needs to account for both paths.

A useful decomposition of recorded trauma is the number of disputes times the fraction escalating to contact, the fraction involving a facial blow, injury given a blow, survival to observation and ascertainment. Each factor is conditional on the earlier steps. A thousand contacts at 10% injury and two hundred at 50% give identical counts when half the injuries survive observation. [Arithmetic](Histories.lean). Neither set of numbers is a historical estimate. Protection can even hide the exposure that favoured it.

## What do independently coded social variables tell us?

[Standard Cross-Cultural Sample](https://github.com/D-PLACE/dplace-dataset-sccs/tree/6857ed61d7ed6cb91ac03622a5086b97e7df6ae5/cldf), 186 societies. The [analysis](social.py) uses one society per observation. Individual assault (1666) has 113 resolved ratings, 42 unknown and 31 unresolved. Spearman correlations use available pairs. Ranges omit one recorded region at a time. Close agreement retains reliability codes 1 and 2 on 1671, after excluding unresolved assault scores.

| Association with individual assault | Pairs | Rank correlation | Omit one region | Close agreement |
|---|---:|---:|---:|---:|
| Disapproval of local violence (781) | 64 | −.240 | −.354 to −.203 | −.216 |
| Approval of local violence (1768) | 56 | .366 | .328 to .439 | .302 |
| Political integration (835) | 112 | .109 | .085 to .144 | .006 |
| Fishing contribution (7) | 112 | .012 | −.044 to .038 | .048 |

The two local norms measures point in the same substantive direction but correlate at only −.350 across their 37 shared observations. Shared ethnographic sources, historical relatedness and different coding traditions can all affect agreement. Reported assault includes acts unrelated to facial trauma. These are exploratory comparisons. No society was matched to a genome or a jaw.

## Revenge, restraint and missing observations

I classified individual assault as moderate or above at original rating 2 (database code 5). Revenge categories come from 1774. Bounds assign every missing assault rating first below and then above the cut within each known category.

| Revenge norm | Moderate or higher among resolved | Total | Completion range |
|---|---:|---:|---:|
| Forbidden | 3/11 | 15 | 20–47% |
| Optional | 8/14 | 17 | 47–65% |
| Prescribed with compensation equally valued | 9/14 | 18 | 50–72% |
| Prescribed, including restrictions to the culprit | 15/23 | 30 | 50–73% |

Even the least favourable completions give 15/30 versus 7/15 in the last and first categories. Changing one recorded rating in the smaller category could reverse that comparison under those completions. [Lean](Histories.lean) checks both statements. The other 106 societies have no revenge rating in this extract. These bounds cover neither them nor sampling uncertainty. Output.

A norm prescribing revenge captures only one feature of honour. The records offer some support for escalation where retaliation is required. They say little about the rate of challenges avoided. A [study of reactions to insults](https://www.sciencedirect.com/science/article/pii/S0147176715000693) illustrates why the two stages can move in different directions. Treating every honour system as low exposure could get the sign wrong.

For an archaeological comparison I would start with a dated change in conflict settlement documented independently of anatomy. Reconstruct subsistence, food processing and movement in the same places and periods. Compare facial injury patterns with other trauma and with developmental changes in jaws without healed fractures. Changes in injuries can occur immediately. Childhood loading can affect a cohort. Genetic change requires a further pathway through reproduction and transmission. The distinction matters even when their traces overlap.

## The combination that a single honour scale would erase

In 21 societies coded both for prescribed revenge (30 or 31 on 1774) and attitudes to local violence (1768), **17 reject physical violence within the local community**. Of those 17, fourteen have a resolved assault rating and eight reach moderate or above. Using the separate 781 coding, eight of sixteen disapprove, and five of the six with resolved ratings reach that cut. The samples differ. Revenge can concern different targets and circumstances from the local norm. Those combinations make room for a society that discourages everyday violence while requiring redress in a narrower set of disputes.

I also asked which indicators travel across regions. Among 47 societies with all four variables, I held out each region in turn and predicted moderate-or-higher assault from frequencies in the remaining regions, adding one observation of each outcome to every cell. Each society has equal weight. Lower mean squared probability error is better.

| Information used | Error |
|---|---:|
| Overall training rate | .2501 |
| Any political integration above the community (835) | .2446 |
| Revenge prescribed (1774 codes 30–31) | .2573 |
| Local violence rejected (1768 code 1) | .2204 |
| Both norms jointly | .2296 |

Revenge alone does poorly here despite the contrast between the two extreme categories above. The forecast includes compensation and optional cases, and holds out whole regions. Coding both dimensions improves interpretation even where it costs prediction. The variables were chosen after looking at the data. A small exploratory comparison cannot estimate an ancient norm or the number of unrecorded disputes.
