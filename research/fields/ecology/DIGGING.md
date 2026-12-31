# Could a family return to the same camp in both seasons?

[What the hearth added](ROOTS.md) · [Bases near a changing shore](REACHES.md) · [How access could pass between generations](HOSTS.md)

> **Working reconstruction · open for review.** AI-assisted reanalysis of an open modern botanical survey alongside a separate foraging experiment. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20seasonal%20access).

**A family can know two excellent spring collecting grounds and still depend on a single autumn patch.** On South Africa's southern Cape coast, two promising ways of matching the seasons in a modern survey lead back to the same autumn plot. Access to that patch would matter greatly in a world confined to the survey points. The striking fact about the real survey is how little it sees of the ground between them.

## What collectors actually got

[Botha and colleagues](https://doi.org/10.1016/j.quascirev.2019.106129) describe 451 half-hour bouts involving 68 people familiar with local plants. Collectors gathered 90 species. The published mean rate was 141 kcal per hour with a standard deviation of 221. The range ran from zero to 2,079. Sand fynbos averaged 246. Most vegetation types showed little evidence of a seasonal difference. The authors counted some search time and excluded transport and processing. The mean is equivalent to about 71 kcal in a half-hour bout before those costs. It cannot tell us what reached a family at camp.

A [different survey](https://doi.org/10.1016/j.jas.2026.106471) counted visible plants with underground storage organs in 212 plots of 25 square metres. Elzanne Singels’ [version 3 workbook and methods](https://doi.org/10.17632/kf7ftjrrhx.3) estimate energy using species averages. In the south, the richest three plots contain 77% of the estimated autumn energy and 72% of the spring energy across the respective samples. Median autumn stock is about 22 kcal per plot, against a mean of 289. The western autumn sample has zero estimated energy in 36 of 42 plots.

The two studies can coexist. A collector can switch foods, move through many plots, recognise small cues and leave an unpromising patch quickly. A surveyor records the specified patch, including an empty one. Different plants, places and years also separate the studies. Nothing here measures how well people predicted a rich spot.

## How far apart were the promising plots?

Take every autumn and spring combination within each region. Imagine placing a camp anywhere on a sphere. With a one-way radius of five kilometres the two plots can be at most ten kilometres apart. A midpoint satisfies that rule even if it is in the sea. This deliberately generous condition ignores slope, crossings, fresh water, shelter, other land users and all travel costs.

For each eligible pair, take the lower of the two estimated stocks. Find the largest such value. Now remove whichever single plot hurts that result most and let the family choose a new pair and a new camp. This is a sensitivity test for the sample. It cannot identify territorial exclusion.

| Southern radius | Eligible pairs | Best lower stock, kcal | After worst single loss, kcal | Maximum pairs sharing no plot with at least 500 kcal on each side |
|---|---:|---:|---:|---:|
| 1 km | 8 | 134 | 30 | 0 |
| 2.5 km | 30 | 250 | 142 | 0 |
| 5 km | 60 | 745 | 356 | 1 |
| 7 km | 89 | 2,403 | 356 | 1 |
| 10 km | 170 | 2,403 | 356 | 1 |
| 20 km | 422 | 3,678 | 2,403 | 2 |
| Unrestricted | 1,225 | 3,678 | 2,403 | 4 |

At seven kilometres just two of 89 pairs clear 500 kcal. Both require the same autumn plot. The first pair clearing 1,000 kcal at each end is about 13.79 km apart. This explains the jump between five and seven. Applying the workbook's assumed 5–30% discounts for harvesting and preparation gives best values of 580 and 2,282 kcal at those radii. Those discounts were chosen by food type without measured costs. They leave the jump intact.

The regional ranking also changes. At one kilometre the western best is 941 kcal against the south's 134, despite all those empty western plots. The southeast reaches 339. At seven kilometres the south leads. A family seeking one exceptional location, a visitor choosing without local guidance and a family needing alternatives after a dispute face different prospects in the same region.

## The missing comparison is local

**Every southern spring plot was measured in 2011. Every southern autumn plot was measured in 2017.** Only eight of 1,225 southern combinations lie within two kilometres of one another. The southeast has both seasons in 2017. Western spring observations span three years. Apparent differences across regions mix sampling geography, weather history and plant ecology. The 1,225 combinations reuse 70 plots. They provide no independent replication of seasonal persistence.

The model is generous about where to camp and severe about where to dig. It admits impossible camps and ignores every unsurveyed patch. Neighbouring plots could remove the apparent dependence on one autumn site. A large standing stock can vanish quickly with repeated digging. A poor plot might sit beside a productive stand. Even several pairs sharing no plot might depend on the same water source or host. The thresholds of 141, 500 and 1,000 kcal in the [output](digging.txt) illustrate scale. They are neither minimum meals nor rates.

## A history worth carrying back to the early Cape

I would put a family that **returns** to the same coastal community ahead of one that has to live beside a single shell bed continuously to maintain maritime skills. A person who knows where to dig after a burn, a household able to keep food coming between good tides and relatives willing to receive children during a move could all help a crew reassemble. The likely value of such arrangements depends on how easy it is to find substitutes. Dense alternatives would allow more independent households. Scarce autumn options might reward a durable alliance or leave a host with bargaining power. Families could also disperse and teach on the move.

The survey cannot choose among those political arrangements or locate a camp 100,000 years ago. A much stronger observation would pair repeated harvesting in both seasons around the same dependable water sources with records of which collectors shared their knowledge, food and camps. That would separate the value of knowing a route from the value of being welcome at its end.

## Reproduce

Plot data by Elzanne Singels (2025), [Mendeley Data v3](https://doi.org/10.17632/kf7ftjrrhx.3), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The conversions, spatial pairings and sensitivity analyses here are new.

Run `sh research/fields/ecology/replay_digging.sh` with curl, Python 3.10+ and Lean 4.36.0 via elan. The [runner](replay_digging.sh) downloads the versioned archive. [Code and workbook SHA-256](digging.py) · [all regions](digging.txt) · [tests](test_digging.py) · [Lean](Digging.lean). Convert kJ/m² to kcal per plot by multiplying by 25 and dividing by 4.184. Great-circle distances use radius 6,371 km. The matching routine finds the most pairs with no shared plots. Tests compare it with exhaustive search on all 512 three-by-three graphs and check the deletion shortcut against every plot. Lean verifies a triangle bound in integer units and that deleting a site outside an optimal pair preserves that pair. The field methods and the foraging summaries remain empirical inputs.
