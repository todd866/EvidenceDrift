# How many fishing communities can we compare on similar terms?

> **Working note · open for review.** AI-assisted historical comparison of aggregate survey codes. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fishing%20and%20storage). The units may span several communities and say nothing about the character of individuals or present populations.

**One pair across the Northwest Coast and California matches on the selected fish, diet, storage and ownership categories.** Both records describe internal kin ranking, some slavery and access for outsiders. We cannot tell whether they had similar levels of interpersonal conflict. One side lacks both duel and offensive raid information.

This is a problem for two explanations of political differences. [Resource control](https://doi.org/10.1073/pnas.2016134118) could give some families power over other people's labour. Neighbours could also [choose contrasting institutions](https://davidgraeber.org/articles/many-seasons-ago-slavery-and-its-rejection-amongforagers-on-the-pacific-coast-of-north-america/). To distinguish them, we need cases where people had comparable opportunities to control food but organised access differently. Similar annual production can conceal differences in when runs arrive, how much catch can be held back, and where a household can go after a refusal.

## Storage duration barely separates these cases

I used Jorgensen (1980), [D-PLACE Western Indians v3.2](https://doi.org/10.5281/zenodo.17602055), CC BY-NC 4.0, for noncommercial research. The [recent comparison, pp. 9–13](https://faculty.washington.edu/easmith/Smith%26Codding2026-JAR.pdf) explicitly discusses both the limited storage measure and the absence of some kinds of kin groups. I follow its regional selection of 34 Northwest Coast records (1–34) and 55 California records (35–90 excluding 79). Some fishing takes place inland. These survey regions are historical comparisons, not reconstructions of Pleistocene societies.

Across all 89, storage longer than a year appears in 13 California records and none in the Northwest. Restrict the comparison to the highest annual fish production category (135 = 7) with fishing-site ownership (271 = 2–10). **All 34 Northwest and 12 California records now report maximum food storage of seven months to a year** (216 = 3). The code covers any food. It does not measure fish stocks, control of stores, spoilage, the length of the hungry season or obligations to share.

## What does a difference in rank mean?

[Code 318](https://github.com/D-PLACE/dplace-dataset-wnai/blob/934e2a499d1b5810aa9a3e4271c22d049e3909c9/cldf/codes.csv) describes relationships inside a kinship unit traced through descent. A separate survey field, code 312, gives its form. In all 46 records the absence category corresponds to a kindred centred on the individual with no further descent unit.

| Selected region | No such unit | Unit with egalitarian code | Unit with ranks | Ranked among those with a unit |
|---|---:|---:|---:|---:|
| Northwest Coast | 5 | 0 | 29 | 29/29 |
| California | 9 | 2 | 1 | 1/3 |

A striking difference in the prevalence of ranked units, 85.3% versus 8.3%, combines two changes. Express prevalence as the share with a unit times the share ranked among those units. Starting from California, changing unit prevalence first adds 20.1 percentage points and changing conditional rank adds 56.9. Reverse the order and the contributions become 60.3 for prevalence and 16.7 for conditional rank. Both add to the same 77.0 points. There is no unique causal decomposition here.

All three California units in that last column are patrilineages. Only three of the 29 Northwest units are patrilineages, and all three are ranked. The remaining 26 consist of 19 demes and seven matrilineages. A code for no such unit cannot establish political equality. The [dispute comparison](COUNCILS.md) gives other measures of authority.

## What changes when we match more closely?

Require fish as the dominant staple (136 = 5) and the main storage location to be a dwelling, high platform or roof (215 = 3). That leaves 29 Northwest and five California records. Compare presence or rarity of Chinook, coho, pink, sockeye, chum and steelhead separately (122–127). Same owner means the same code for the type of fishing-site owner. It does not require the same specific kin group.

Each row uses as many pairs as possible without reusing any record. The ranges give Northwest counts minus California counts over **all** maximum matchings. A positive value means more records with that code on the Northwest side. Ranges for different outcomes can come from different matchings.

| Species differences allowed per pair | Match owner type | Pairs | Ranked unit | Slavery recorded | Deny outside access |
|---|---|---:|---:|---:|---:|
| Any | No | 5 | 0 to 4 | 0 to 1 | 0 to 5 |
| At most one | No | 5 | 2 to 4 | 0 to 1 | 0 |
| At most one | Yes | 3 | 1 to 3 | −1 to 1 | 0 |
| None | No | 1 | −1 to 0 | −1 to 0 | 0 |
| None | Yes | 1 | 0 | 0 | 0 |

Dropping only the chum code while keeping owner type gives three pairs. Dropping any one of the other five gives one pair. This identifies a constraint on comparison. It cannot tell us whether chum caused an institutional difference. Presence codes omit local run timing and abundance. Owner type itself could result from a political struggle. Matching it answers a narrower question and could remove part of the process we want to explain.

The exact pair has codes 318 = 3, 436 = 2 and 260 = 4 on both sides. Outsider access concerns most local foods rather than a particular fishing station. Even allowing one species mismatch and requiring the same owner type, the difference in reported within-community duels can range from −2 to 2 across three pairs when missing answers are allowed either value. There is no basis here for assigning repeated facial impacts to a population.

## Replay

The [script](fishstore.py) calls the [digest-checked data reader](feuds.py). Only [aggregate results](fishstore.txt) are stored. The algorithm processes one Northwest record at a time, retaining the extreme differences for each subset of California records used. Skipping a record is always allowed. It retains only the largest final subsets when reporting ranges.

Output uses 436 ≥ 2 for slavery and 436 = 3 for the highest category, 260 = 1 for denial, 361 = 3 for frequent offensive raids and 352 ≥ 2 for local duels. Missing answers contribute both possibilities. The exact pair section reports distinct code combinations only. Shared sources, neighbouring histories, colonial disruption and sampling omissions constrain generalisation.

```sh
set -eu
python3 fishstore.py > /tmp/fishstore.out
diff -u fishstore.txt /tmp/fishstore.out
python3 -m unittest test_fishstore
lean +leanprover/lean4:v4.36.0 FishStore.lean
```

[Tests](test_fishstore.py) compare the algorithm with exhaustive enumeration on all 512 three-by-three eligibility graphs and check missing answers and reuse. [Lean](FishStore.lean) checks decomposition arithmetic, the conditional one-counterpart bound and a count identity. It does not certify the ethnographic codes or causal explanations.
