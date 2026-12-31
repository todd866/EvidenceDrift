# What came back when a coastal community rebuilt?

> **Working reconstruction · open for review.** AI-assisted reanalysis of published aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Chenega%20household%20comparison).

**The teachers came back before most of the old fishing grounds came back into use.** Twenty years after the 1964 tsunami destroyed much of Chenega, Alaska, five experienced harvesters from the old village were hunting and fishing from the new one. They took sons and other young men along. Other experts stayed elsewhere. The new settlement on Evans Island was still exploring nearby waters. [Stratton and Chisum, pp. 111–112](https://www.adfg.alaska.gov/techpap/tp139.pdf#page=123).

The right to settle also had its own history. Survivors first went to Cordova and then to Tatitlek, where there were relatives and space for housing. [The early federal account](https://pubs.usgs.gov/pp/0541/pp541.pdf#page=106) describes assistance replacing equipment. [The later field report, pp. 2–4](https://www.adfg.alaska.gov/techpap/tp139.pdf#page=14), follows land acquisition under the Alaska Native Claims Settlement Act, the choice of a different island and the work of securing housing and infrastructure. Most of the move took place in 1984.

Suppose all we knew was that families at both settlements used shellfish. Could we tell who could supply their own households, who knew the shore and who had a claim on other people's catches?

## The same households could gather and depend on others

I asked how many households harvested clams, used both king crab and shrimp, and harvested neither of those two crustaceans. Clams provide a comparison with gathering at low tide. Commercial vessels brought crustaceans for gift, exchange or sale. The report describes both practices [on pp. 68 and 78](https://www.adfg.alaska.gov/techpap/tp139.pdf#page=80). Use alone does not establish how something was acquired.

| Household count | Old Chenega, recalled early 1960s | Chenega Bay, 1985–86 |
|---|---:|---:|
| Reports used here | 14 | 15 |
| Harvested clams excluding razor clams | 14 | 14 |
| Used king crab | 3 | 14 |
| Used shrimp | 4 | 15 |
| Did not harvest king crab | 13 | 14 |
| Did not harvest shrimp | 13 | 11 |
| **All five conditions together** | **0–3** | **8–11** |
| Also require use of those clams | 0–3 | 7–11 |

Inputs are from [Table 2](https://www.adfg.alaska.gov/techpap/tp139.pdf#page=32) and [Table 6](https://www.adfg.alaska.gov/techpap/tp139.pdf#page=75), using the category labelled other clams. The ranges cover every possible overlap of the specified counts. They require a common set of respondents within each column.

In the later survey, at most one household misses the clam condition, one misses king crab use, none misses shrimp use, one harvested king crab and four harvested shrimp. Even placing every exception in a different household leaves eight. At most eleven qualify because four harvested shrimp. The earlier ceiling of three follows from king crab use alone.

Requiring explicit receipt of both crustaceans as well widens the later possibilities to 1–10. All 15 used shrimp, four harvested and ten reported receipt. At least one user falls outside those last two categories. A forced choice between gathering and receiving would lose information. The tables cannot assign that gap to purchase, storage, classification or reporting.

### Where the comparison could fail

[Methods, pp. 7–10](https://www.adfg.alaska.gov/techpap/tp139.pdf#page=19), describe 18 retrospective interviews covering 14 of roughly 23 old households. In the new settlement 16 of 17 households participated, one only partly. Some had yet to spend a full year there. These are different samples. Five household classifications would need to change to erase the smallest observed difference in proportions. A shared recall bias could affect several at once.

At a frame of 23 old households, all nine unrepresented cases could qualify, giving 12/23 against as few as 8/17 later. **The village-wide ordering can reverse.** With at most 20 old households it would hold under every completion of the missing cases. The report's approximate frame is larger.

## What a common diet can conceal

[Page 70](https://www.adfg.alaska.gov/techpap/tp139.pdf#page=82) separates households with and without a former resident and, separately, those participating in commercial fishing. These are reported wild resource pounds per person. The two comparisons cover different numbers of households and lack a joint breakdown.

| Group with / without | Harvest | Use | Share of harvest gap visible in use |
|---|---:|---:|---:|
| Former resident (9 / 7 households) | 487 / 187 | 287 / 182 | 105/300 = 35% |
| Commercial fishing (5 / 10) | 569 / 249 | 265 / 240 | 25/320 ≈ 8% |

The first result is compatible with a valuable stock of knowledge, and also with differences in household composition, time in residence or equipment. The second shows how similar use can coexist with very different production. Neither ratio estimates how much was redistributed. People also shared outside the settlement. Pounds used need not be pounds eaten, let alone remains deposited at home.

Pooling species can hide the same distinction. [Table 7](https://www.adfg.alaska.gov/techpap/tp139.pdf#page=78) gives 96.9 lb harvested against 733.6 lb used for king crab and shrimp together. Even directing the entire recorded harvest to those users covers only 13.2% by weight. Add halibut and the apparent shortfall becomes a surplus of 239.3 lb. Halibut cannot account for the missing shrimp. This is bookkeeping over selected foods, with no assumption that the settlement was closed or that the surplus paid for the shortfall.

## Which history should we imagine at a much older landing?

For a changing coast around 100,000 years ago, I would give more weight to **continuity of teachers alongside turnover in fishing grounds and suppliers** than a simple account of a lost settlement followed by independent invention. That judgement is conditional on survivors finding hosts, retaining access to learners and reaching another productive shore. If a move separated the teachers from the young, an equally productive destination might still see skills disappear. [Reassembling a crew](RETIES.md) and [keeping a place to gather](GATHER.md) are separate historical questions.

The political possibilities diverge even with the same food on the floor. A family that supplies several others might gain authority over who joins the next trip. It might instead owe its catch to those who sheltered it. In the first history a young adult might have to impress a supplier. In the second, relatives could guarantee a place. [The rewards for taking physical risks](../face/CONTESTS.md) could differ while diets converge. Inland families receiving displaced relatives at a river could face the same choices.

Neither the survey nor a midden distinguishes those political histories on its own. Modern land law, commercial fishing, powered boats and publicly financed rebuilding mattered here. A tsunami also destroys a settlement much faster than most shoreline migration. The useful comparison is how several forms of continuity can separate even when people make a concerted effort to rebuild.

## Reproduction

Run [replay_chenega.sh](replay_chenega.sh) with sh, Python 3 and Lean via elan. Optionally pass the local path of [Technical Paper 139](https://www.adfg.alaska.gov/techpap/tp139.pdf) to verify the edition by SHA-256. Inputs are manually transcribed aggregates. The digest does not check transcription. [Code](chenega.py) and [results](chenega.txt) include alternative definitions, coverage and rounding checks. [Tests](test_chenega.py) independently count feasible overlaps by adding one survey column at a time. [Lean](Chenega.lean) checks the conditional lower bound, robustness to four changes, coverage threshold and weight reversal. No household records are reconstructed.
