# Who distributed the catch beyond the hunting crews?

> **Working analysis · open for review.** AI-assisted reanalysis of aggregate household percentages. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Wainwright%20sharing). The bounds apply to respondents under the stated survey assumptions.

In Wainwright, Alaska, in 2023, **at least 11 of 61 surveyed households both received and gave away products of two whale species while reporting no attempt to harvest any marine mammal.** At least two of those households also gave away caribou. These lower bounds follow from how many households did each activity, even without knowing which households did them together.

That changes the picture of a specialised maritime economy. A crew can bring in the catch while people outside the hunt take an active part in distribution. A household that gives whale products can also provision others from land. Such a household might help maintain ties between hunting groups, fulfil obligations to relatives or organise food for an event. The counts establish overlap in activities. They leave the direction of obligations and the distribution of authority open.

## What the survey recorded

[Litvin, Somerville and Koster, Alaska Department of Fish and Game Technical Paper 511 (2025), Table 1-5](https://www.adfg.alaska.gov/techpap/TP511.pdf#page=28) reports 61 surveyed households, 52 refusals and 31 households that could not be contacted. The report gives a single expansion factor of 2.36 for 144 eligible households. I assume all five rows use the same 61 households with equal weights and no item-specific exclusions. Each printed percentage in [Table 2-9, printed pp. 46–48](https://www.adfg.alaska.gov/techpap/TP511.pdf#page=59) maps to exactly one count under that assumption.

| Resource | Use | Attempt | Harvest | Receive | Give |
|---|---:|---:|---:|---:|---:|
| All resources | 59 | 53 | 53 | 59 | 51 |
| Marine mammals | 58 | 25 | 21 | 58 | 48 |
| Bowhead | 57 | 18 | 5 | 57 | 45 |
| Beluga | 56 | 19 | 9 | 55 | 40 |
| Caribou | 58 | 38 | 34 | 48 | 42 |

[The definition on printed p. 45](https://www.adfg.alaska.gov/techpap/TP511.pdf#page=58) counts acquisition, harvesting and giving away as use. A use rate cannot tell us how much anyone ate. An attempt refers to household harvesting activity. [The account of distribution, pp. 110–111](https://www.adfg.alaska.gov/techpap/TP511.pdf#page=123), describes shares for people who contributed supplies or processing work, and food served at feasts. People outside the attempt count could have done substantial work.

## How much overlap is unavoidable?

1. Among 48 marine mammal givers, 45 gave bowhead and 40 gave beluga. At least **37** gave both because 45 + 40 − 48 = 37.
2. All 57 bowhead users received bowhead. Only one of 56 beluga users could have gone without receiving it. At least **36** households both gave and received both species.
3. At most 25 of those households attempted to harvest marine mammals. At least **11** remained outside that activity.
4. Only nine of the 51 households giving any resource could have given no caribou. At least **two** of the 11 also gave caribou.

The lower bound of 11 depends on the use definition. If we discard use entirely, up to four of the 61 could have missed receiving bowhead and six could have missed receiving beluga. That still leaves at least 37 − 4 − 6 − 25 = **two** giving and receiving both species without a marine attempt, assuming the nested giving categories.

## What remains possible?

I enumerated 4,400 possible household activity patterns using the five rows above. A successful harvest requires an attempt. Harvest, receipt and giving each imply use. Every species activity belongs to the corresponding broader categories. I allowed unsuccessful attempts without use. An integer program assigned nonnegative counts to the patterns to match all 25 margins and the sample size, minimising and maximising each overlap separately.

| Household activity | Minimum | Maximum |
|---|---:|---:|
| Receive and give bowhead without attempting bowhead | 27 | 41 |
| Receive and give bowhead without attempting any marine mammal | 20 | 34 |
| Receive and give both whales without harvesting any marine mammal | 15 | 37 |
| Receive and give both whales without attempting any marine mammal | 11 | 34 |
| Same as previous row and also give caribou | 2 | 34 |
| Give both whales and harvest caribou | 12 | 34 |

These are feasible extremes under the selected margins. Other survey rows or direct observations could narrow them. The 83 nonresponding households could differ considerably. Even among respondents, giving and receiving could involve different portions, years of storage, different people in the household or separate events. The results cannot count transfers, establish reciprocity or show that one household brokered access for another.

## What could survive in a coastal record?

Whale remains and caribou remains together could mark a place where shares came together. They might also come from a household that pursued both animals, or from separate visits. Even a record of consumption would leave the work of storage, transport and distribution largely invisible. In a reconstruction of an older coast I would allow the distribution of expertise, access to food and exposure to dangerous work to vary separately.

The [Arctic genetic analysis](ARCTICAGES.md) raises a related question about shared diet and specialised exposure. This survey measures neither individual diets nor genotypes. It gives a contemporary example of how access could extend beyond harvesting. The [Lamalera crew study](../ecology/CREWS.md) examines a different part of the same question, how people from different families get on a boat together.

## Reproduce

Run `sh replay_whaleshares.sh` here with curl, uv and Lean 4.36.0 via elan. An optional first argument supplies the same PDF locally. The [calculation](whaleshares.py) checks the source hash, extracts the percentages and verifies each integer solution against every selected margin. [All bounds](whaleshares.txt) · [Tests](test_whaleshares.py) · [Lean arithmetic](WhaleShares.lean). The proof takes the overlap inequalities as assumptions. It does not certify the solver, survey coding or population representativeness.
