# When everyone needs the same shore

[Who could eat at the next landing?](BAY.md)

> **Working reconstruction · open for review.** AI-assisted comparison of modern observations and an imagined system of visiting rights. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20shoals)

Imagine seventeen parties arriving in the same season. There are fish off the coast. The landing has room for five parties. Whose children eat there this year?

That question changes how I picture a southern African coast around 100,000 years ago. A place that could support visitors through an ordinary shortage could become politically important during the few seasons when nearly everyone wanted in. People inland might spend years maintaining rights that mattered only twice in a generation. Someone who knew another landing, could settle a dispute, or could teach a second crew to operate independently might change the survival prospects of many households at once.

We can check one premise of that story with contemporary observations. Do shortages on land cluster enough for the number of people arriving together to matter, even if the sea offers a second food supply?

## Land and sea in the same years

I paired [CHIRPS v3 annual rainfall](https://www.chc.ucsb.edu/data/chirps3) with the South African [pelagic biomass survey, Table 3](https://sapfia.org.za/wp-content/uploads/2023/05/FISHERIES_2023_FEB_SWG-PEL_02-Final-survey-results.pdf#page=5). There are 38 comparable survey years from 1984 through 2022. The report excludes 2021 from comparison. I used the [same 21 pairs of locations](REFUGE.md) along the southern Cape and about 100 km inland, reranking rainfall within these 38 years.

For each inland location take its nine driest years. Of the resulting **189 dry place-years**, the coastal point at the same longitude was also in its own driest nine on 115 occasions. Compare that with the number coinciding with the lowest nine survey years east of Cape Agulhas.

| What counts as a low marine year | Overlap with 189 inland dry place-years | Overlap with 115 dry at both points |
|---|---:|---:|
| Anchovy | 52 | 32 |
| Sardine | 63 | 38 |
| Round herring | 66 | 37 |
| Anchovy and sardine tonnes added before ranking | 67 | 44 |
| All three added before ranking | 56 | 30 |

The shelf series offers a different pattern of bad years from the local weather. It gives little reason to think fish were especially abundant in dry years. Assigning the nine low survey years uniformly among 38 gives an average overlap of 44.76 with inland dry years. Across all 163,011,640 assignments the 2.5th and 97.5th percentiles are 12 and 81. Of 38 circular shifts of the observed three-species indicator, including the actual alignment, 12 give at least 56. This second check keeps runs together except at the wrap and treats the missing survey as a gap of zero intervening observations. Neither comparison accounts for every long-term environmental change.

Every inland location shares one regional fish series. The 189 entries weight years by how many places were dry. Treating them as independent observations would give spurious precision. The comparison also changes spatial scale from paired points on land to a large area at sea. Someone confined to a single beach could have a very different experience.

## What happens at the landing?

Give each dry inland point one visiting party. Assume the paired coastal point can receive it if local rainfall clears the threshold. This disposes of 74 requests. Pool the remaining 115 across a coastal network and let that network receive up to a fixed number of parties per year when the eastern three-species total clears its threshold. Unused places expire. Everyone can reach the network. These are invented rules.

Those 115 requests arrive in just **12 years**. In the nine qualifying years the counts are 7, 1, 3, 17, 2, 12, 13, 16 and 14. In the three low years they are 14, 12 and 4.

| Places each year | Requests served under the survey rule | Requests served if open every year |
|---|---:|---:|
| 1 | 9 | 12 |
| 3 | 24 | 33 |
| 5 | 36 | 50 |
| 10 | 63 | 87 |
| 15 | 82 | 112 |
| 21 | 85 | 115 |

At five places, keeping the landing open through every low year gains 14 visits. Expanding to eight places in the original qualifying years gains 17. Seven places gain only 12. [Lean checks this crossover](Shoals.lean) for the listed counts. The two changes have unknown costs. A place might require fresh water, a skilled crew, food to share, or the consent of established residents. Extra labour could raise the catch, while crowding could deplete it.

The bottleneck shifts. With five places, changing which eastern fish series determines access yields 31–36 admissions. Removing 1984 and 2016–18 for the survey check below and reranking eight lows leaves 92 requests, 71 qualifying and 28 served at five places. Calling fourteen years low instead of nine in the full series gives 188 requests, 91 qualifying and 41 served. Under that harsher rule, scarcity at sea accounts for more lost visits than the five-place limit. No single ordering follows from the geography.

## Three histories of the same concentration

* **Reciprocal refuge.** Families disperse in good years and support one another in bad ones. A dense deposit at the coast could mark exceptional gatherings. The people sustaining the tradition might usually live far apart.
* **Controlled entry.** A resident group allocates places to allies and dependants. Those forced inland could be the people who lost access to the best habitat. A survey of their descendants could make that habitat look peripheral to their history.
* **Seasonal specialisation.** Inland households send experts to bring food back. The coastal deposit could grow without a mass movement of families. The scarce places might be seats in a crew.

The same regional shortage can make conflict resolution valuable and exclusion profitable. People might protect working partners from injury while tolerating public contests over status or coercion at the boundary. That leaves different histories of exposure to blows within one interdependent society. Facial form alone cannot tell us which roles existed or who occupied them.

The historical comparison I would pursue is **who moved during exceptional seasons**. Repeated family stays, a small returning group of specialists, and food travelling inland without its collectors would give different combinations of seasonal occupation, provisioning and childhood mobility. Loss of the landing itself would make the inland end of that exchange particularly important.

## Where the analogy stops

These are modern acoustic estimates over a shelf affected by industrial fishing. The nominal November survey can extend into December. Fish may be far offshore, too deep, or absent during the actual hunger season. Nothing here establishes that people 100,000 years ago caught these species, operated boats here, or could substitute one tonne of one species for another. [Intertidal collecting](TIDES.md) has different constraints. Annual rainfall is also an imperfect measure of food or drinking water. The calculation uses point estimates and omits survey uncertainty. It measures the timing of two proxies and explores admission rules.

I checked the regional sums against [Table 2 of the same report](https://sapfia.org.za/wp-content/uploads/2023/05/FISHERIES_2023_FEB_SWG-PEL_02-Final-survey-results.pdf#page=4). Four species-year differences exceed 5% of the Table 2 figure. In 1984 the anchovy sum is lower by 188,280 tonnes. In 2016–18 the round herring figures in Table 2 equal the western entries alone while Table 3 also gives positive eastern estimates. Regional shares agree with the reported west fractions to rounding. The calculation retains Table 3 as printed and checks omissions separately. I have not established why the tables differ.

## Reproduce

Run `sh replay_shoals.sh` here with uv, curl, xargs and Lean via elan. The [script](replay_shoals.sh) fetches the survey and annual grids. To reuse downloads set `SHOALS_PDF` to the PDF and `REFUGE_DATA` to the directory containing 1981.tif through 2024.tif. [Code](shoals.py) uses the [existing grid reader](refuge.py), verifies the PDF digest and checks the full output including the grid window digest against [the recorded run](shoals.txt). [Tests](test_shoals.py) enumerate a small assignment problem, check source cells, reject cutoff ties and independently reconstruct the request lists.

Output columns follow the five eastern measures above and the western total. Lag checks move rainfall one calendar year either side of the survey. The two 19-observation subsets rerank separately. The last two omissions in the period table remove 2016–18 and then also 1984. The single-year omissions rerank nine lows in the remaining 37 surveys.
