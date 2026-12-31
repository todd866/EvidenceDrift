# Who fought whom between the beach and the springs?

> **Working reconstruction · open for review.** AI-assisted comparison of two published archaeological studies. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Azapa%20and%20Arica%20comparison). Local food and water measurements and the criteria for inclusion in the coastal tables would help most.

Imagine fishers bringing a catch inland and returning with food grown near a spring. The households may exchange spouses, share a burial place or owe each other protection. Some may also compete for access to water. If a fisher went home injured, his teeth could still carry the chemical signature of a coastal diet whether the other person came from next door or from the valley.

**I would reconstruct two connected communities with different everyday diets and considerable exposure to injury in both.** The striking contrast in the teeth survives several changes in how we compare them. The expectation that men in the fishing community had fewer head injuries receives little support here. Neither finding tells us which community controlled the relationship.

## Comparing the same broad period

I compared the Formative series on the [Arica coast](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0290690) with the [lower Azapa Valley study, pp. 4–8](https://ieb-chile.cl/wp-content/uploads/2022/07/99.pdf#page=4). The valley study covers roughly 1000 BCE to 600 CE. The coastal study groups roughly 3000–1500 years before present. The intervals overlap substantially. The authors describe the valley sites as only about 10–15 km from the sea. This is a comparison with horticultural communities near the coast, a long way from a test of life deep in the continental interior.

| People with recorded cranial trauma among those with skulls | Coast | Valley |
|---|---:|---:|
| Men | 8/37 (21.6%) | 20/89 (22.5%) |
| Women | 7/41 (17.1%) | 6/77 (7.8%) |
| Both sexes | 15/78 (19.2%) | 26/166 (15.7%) |
| Healed | 10/78 (12.8%) | 12/166 (7.2%) |
| Around death | 5/78 (6.4%) | 14/166 (8.4%) |

The last two rows divide the preceding total. I used [the coastal inventory](https://doi.org/10.1371/journal.pone.0290690.s001) with the [previous counting rules](ATACAMA.md), and the valley article's published cranial counts. The coastal text gives 40 women with skulls. The inventory gives 41. The valley paper includes soft tissue evidence. Preservation, age at burial, time covered and decisions about which injuries reflect violence may differ.

The difference between men and women looks larger in the valley. To compare that difference directly, I fixed the four sample sizes and the injury totals by sex and setting. Under equal male-to-female injury odds ratios in both places, the two-sided exact probability is 0.271 using the inventory or 0.266 using the coastal text. The calculation assumes independent records. The cemeteries may contain families and people harmed in a single event. The counts leave room for appreciable differences in either direction.

There is a specific reason to resist reading these as counts of fistfights. The valley study reports six facial and seven cranial vault injuries among twelve people with healed head trauma, one with two injuries. The vault injuries include depressions on the back of the skull. The study considers sling stones among possible causes. The coastal study describes a concentration of healed injuries at the front of the head. Similar frequencies could therefore reflect different hazards for the brow and eyes. The counts do not measure facial projection or protection.

## What moved along the valley?

I compared the published strontium ratios (⁸⁷Sr/⁸⁶Sr) from [valley Table 2, pp. 15–16](https://ieb-chile.cl/wp-content/uploads/2022/07/99.pdf#page=15) and [coastal Table 2](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0290690#pone-0290690-t002). I separated dental samples because a bone measurement and a tooth measurement need not represent the same years of life.

| Dental samples | Coast | Valley |
|---|---:|---:|
| Number | 22 | 58 |
| Median | 0.708728 | 0.7075545 |
| Above all 18 terrestrial animal measurements | 21 | 34 |
| Closer to the nearest marine animal than the nearest terrestrial animal | 20 | 2 |

The highest terrestrial reference is 0.707402. The lowest of three marine references is 0.709136. Halfway between them is 0.708269. A measurement can easily exceed the first boundary and fall well short of the second. The valley paper counts 42 of 69 measurements, including bone, as elevated. I obtain 43 above 0.707402, 42 above 0.707404 and 40 at or above the paper's stated lower endpoint of 0.707486. The interpretation of the middle range matters far more than that small disagreement.

For a deliberately wide sensitivity check, choose just one terrestrial and one marine animal at a time. Across all 54 combinations, 20 of the 22 coastal dental observations are closer to the marine reference. The valley count varies from 2 to 26 of 58. These are choices of comparison, not equally plausible local baselines. The terrestrial set includes highland animals. Neither threshold estimates the fraction of seafood eaten. [Research on coastal plants](https://www.sciencedirect.com/science/article/pii/S2352409X20302534) illustrates how ocean-derived strontium can enter foods grown on land. It does not measure that contribution in Azapa.

For a comparison independent of those animals, I paired each coastal dental measurement with each valley dental measurement from the same broad phase and trauma category. The coastal value ranked higher in **245 of 262 pair comparisons** with half credit for ties. The four fractions were 60/60 and 122/133 in the early phase, 44/50 and 19/19 in the late phase, injured first in each case. The last 19 comparisons reuse a single coastal observation. The pooled result without matching is 91.9%. These are repeated comparisons among 80 observations. They supply no count of independent migrations.

## Why the opponent remains invisible

The samples were assembled partly by injury status. All eleven valley bone measurements come from trauma cases. In the coastal isotope table, 13 of 14 late Formative entries show trauma compared with 4 of 25 early entries. The coastal isotope table also has 13 Quiani-7 and 11 Morro-1/6D entries where the full trauma inventory lists nine each, assuming the corresponding punctuation variants denote the same sites. I kept the two tables separate. Inferring an injury rate from the isotope sample would be misleading.

Consider three histories. Families might regularly exchange food while children grow up in different places. Some children might spend years with relatives across the valley. Or marine foods might reach a small number of inland households through control of trade. The observed separation makes identical food and water exposure across the whole network hard to sustain. The intermediate values leave all three accounts open. What a person ate also tells us little about an assailant. A dispute among neighbours and a raid by distant rivals can leave the same injured residents in a cemetery.

For an earlier coast, my priority would be reconstructing **who depended on whom during a bad season**. A landing that supplied fish could depend on an inland community for water, shelter or access to a route. The ability to call on allies could change [what a young man risked for standing](CONTESTS.md) while people on both sides kept recognisably different diets. This Chilean comparison supplies a plausible social arrangement to consider. It cannot date such an arrangement in Pleistocene Africa.

## Reproduce

Run `sh replay_azapa.sh` here with curl, uv and elan. The [runner](replay_azapa.sh) uses temporary downloads or an absolute AZAPA_DIR containing azapa.pdf, ata.xml and s1.xlsx. The [analysis](azapa.py) and [coastal reader](atacama.py) check source digests and emit [aggregate results](azapa.txt). [Tests](test_azapa.py) check the comparison counts against rank statistics, the animal midpoint rule against absolute distances and the interaction against independent hypergeometric calculations. [Lean](Azapa.lean) checks a sufficient condition for stable marine proximity and the 88% lower bound across reweightings of the four observed comparisons. These are conditional arithmetic statements.
