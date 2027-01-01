# Did the water's edge make coordination especially valuable?

> **Working reconstruction · open for review.** AI-assisted comparison of alternative meeting areas near Témara. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Temara%20meeting%20strips). The departure points are archaeological localities, with no mapped drinking-water supplies assumed to be established there.

**The easiest place to meet with each party carrying its own water lay two to three kilometres from the ancient sea. The benefit of changing plans after a shortage was large on both sides of that strip.** The reconstruction gives a reason to look for lost shore activity. It gives little reason to locate the origin of coordination exclusively at the sea.

The [El Mnasra chronology](https://doi.org/10.1371/journal.pone.0261282) places marine shell consumption in unit 9b around 112–98 thousand years ago. That makes several histories worth distinguishing. Collectors might have exchanged news at the shell beds, taken food inland for distribution or done both. The distribution of surviving shells alone cannot locate a conversation.

## Compare places on the same map

I repeated the [finite-stock calculation](SHORESTOCK.md) in separate one-kilometre strips. Every meeting in a chain must fall in the same strip. Each of four parties has two spare water rations across the sequence, consumes one per meeting and can walk five kilometres each way, limited to three kilometres when carrying that water. Travel water is separate. If one party loses its entire stock, it still attends.

| Distance from ancient sea | Self-supply, no loss | Sharing, no loss | Any one loss, fixed meetings and flexible loads | Any one loss, flexible meetings and loads | Gained by moving meetings or changing attendance |
|---|---:|---:|---:|---:|---:|
| 0–1 km | 12 | 75 | 12 | 52 | 40 |
| 1–2 km | 70 | 88 | 70 | 88 | 18 |
| 2–3 km | 80 | 88 | 80 | 88 | 8 |
| 3–4 km | 60 | 88 | 60 | 88 | 28 |
| 4–5 km | 26 | 80 | 26 | 72 | 46 |
| 5–6 km | 6 | 34 | 6 | 24 | 18 |

Counts are out of 88 related map variants, combining eleven central sea levels from 105 to 95 thousand years ago, two relief grids, two site inventories or coordinate sets and two shoreline triangulations. They describe model sensitivity. They cannot be treated as independent field observations.

**Did the same maps work in both places?** With flexible meetings after a loss, 36 maps worked at both 0–1 and 4–5 km, 16 only at the shore and 36 only in the inland strip. Every map had an option in at least one of the two. Both locations could have value in a mobile economy. The inland strip is still close to the sea and cannot stand in for a continental interior.

## Three checks on the interpretation

**Amount of ground.** I retained only cells reachable by at least two parties. Within each map I matched the number of cells in the shore strip and each comparison strip to the smaller count. I sorted cells along the line from Contrebandiers to Dar es-Soltan and tried every consecutive window of that size. The windows need not be physically continuous. For self-supply, 2–3 km still works in 72–80 variants against 12 at the shore. For the gain from flexible meetings, 4–5 km gives 26–46 against 39–40 at the shore. Which has the larger gain depends on the window. Matching area does not match resource quality.

**Where people start.** I moved all four hypothetical bases two kilometres inland perpendicular to that line, keeping their spacing. The peak self-supply count moved from 2–3 km (80) to 4–5 km (83). The gain from flexible meetings then peaked at 6–7 km (50). This control moves the departure points and their assumed stocks together. It suggests that distance from provision helps create the pattern. It does not identify a preferred habitat.

**What is visible today.** I repeated the calculation retaining only terrain cells where less than half the [WorldCover pixels](SHOREWATER.md) are connected ocean. Both 2020 and 2021 remove all 52 flexible shore solutions and leave all 72 at 4–5 km. At 2–3 km they retain 50 and 58 of 88 respectively. A modern survey restricted to such cells could miss one end of the pattern. Submergence does not establish destruction of archaeological deposits, and land exposure does not guarantee their survival.

## What changes in the historical account?

The clearest implication is that gathering and distribution could have faced different coordination problems within walking distance. Inland meetings near supplies could be routine. At more distant working places, arranging an alternative supplier or meeting place could make the difference between contact and a missed visit. Marine productivity, tides, predators, actual water sources and the cost of sending word could alter those incentives. The calculation assigns no special payoff to marine food and cannot rank the historical likelihood of the two economies.

## Replay

Run `sh replay_shorebands.sh` here with curl, uv and Lean 4.36.0. [Replay](replay_shorebands.sh) checks five files by hash and accepts a TEMARA_DATA cache. [Code](shorebands.py) uses the [terrain and site reconstruction](TEMARAFAMILIES.md), [shoreline](SHOREDGE.md) and [stock solver](shorestock.py). [Results](shorebands.txt) list band number by lower edge, then self-supply, sharing, flexible, fixed, at most two fallback plans and the flexible gain. The two modern filters follow in the same order without the gain. [Tests](test_shorebands.py) check window selection, paired totals, the earlier shore calculation and the zero-shift control. [Lean](ShoreBands.lean) checks only the matched-count inequality and minimum overlap.

Derived aggregate analysis of ESA WorldCover, © ESA WorldCover project, contains modified Copernicus Sentinel data (2020, 2021). See [2020 v100](https://doi.org/10.5281/zenodo.5571936), [2021 v200](https://doi.org/10.5281/zenodo.7254221) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
