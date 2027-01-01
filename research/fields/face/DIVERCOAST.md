# Who worked as a diver beyond Jeju?

> **Working analysis · open for review.** AI-assisted recalculation of published aggregate counts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Korean%20diving%20origins). The original 1993 instructions for classifying native place would help most.

An account from Ulsan describes a young local worker who saw what visiting divers earned while caring for a diver's children. She learned from women from Jeju. Food shortages drew other women into the water intermittently. A new occupation could travel through paid household work, then expand or contract with conditions ashore. That is one reported route into diving, with no estimate of its frequency.

The [Jeju Haenyeo Association](https://www.jejuhaenyeos.com/en/story) also describes teaching by mothers, mothers-in-law and senior divers. Even the phrase *family transmission* covers different relationships. Learning through marriage can bring a new diver into a household without her having inherited anything from her teacher.

## An east–west difference survives the missing ages

I checked [Why do Korean Women Dive?](https://www.asianfisheriessociety.org/publication/abstract.php?id=why-do-korean-women-dive-a-discussion-from-the-viewpoint-of-gender), Table 1 on p. 51, against the accompanying account and the cases on pp. 56–57. The 1993 table gives two separate breakdowns within each province, one by native place and one by age. I call the two native-place columns Jeju and local, following the paper's interpretation. **These labels cannot tell us whether a locally born woman had parents from Jeju.**

| Work area | Local among all divers | Unknown age | Possible local share among divers aged 20–49 |
|---|---:|---:|---:|
| East | 575 / 897 (64.10%) | 85 | 23.52–100% |
| West | 22 / 183 (12.02%) | 0 | 0–17.19% |
| South excluding Jeju | 1,660 / 3,301 (50.29%) | 1,747 | 3.53–97.08% |
| All outside Jeju | 2,257 / 4,381 (51.52%) | 1,832 | 7.07–93.33% |

Even the lowest possible east share exceeds the highest possible west share by **6.33 percentage points** after rounding the difference. This holds for the people tabulated, assuming the printed classifications and totals. Unknown ages can fall anywhere. Sampling error, omitted workers and mistakes in the labels lie outside these bounds. Age 20–49 is a convenient set of printed bands. It cannot date entry into diving or establish exposure during pregnancy.

The accompanying prose appears to give Jeju divers the numerical advantage on the east coast. Both eastern rows favour locals (351 to 269 and 224 to 53). The west favours Jeju. Another ambiguity concerns the reported figure of around 60%. The Jeju work row contains 6,727 of 11,108 divers (60.56%), while the Jeju native-place column contains 8,851 (79.68%). A geographic reading fits the first figure. The distinction matters because **2,124 women recorded as coming from Jeju worked elsewhere**. I retained the printed column order throughout. The Jeju row itself places all 6,727 in the Jeju column.

## How geography recovers information

In the second eastern province, 152 women were recorded as 20–49 and only 53 came from Jeju. At least 99 younger women were local. In the first province, all 264 recorded younger women could have come from Jeju, with room for just five more from the unknown ages before reaching its Jeju total of 269. The smallest possible eastern share is therefore 99 / (152 + 269). In the west only 22 locals are available among 128 younger divers at most, giving an upper share of 22 / 128.

More generally, let L and J be local and Jeju counts, Y the recorded younger count and U the missing ages. To minimise the local fraction, assign max(0, Y − J) younger locals and min(J, Y + U) younger Jeju divers. Those counts can occur together. Fill the Y recorded places first, assigning any excess to the missing ages. Exchange L and J to maximise the fraction. Sum each pair of counts across provinces before dividing. These endpoints are attainable because the table places no further restrictions on the joint counts.

Pooling the six off-island rows first gives **0–100%**. Keeping the provinces gives 7.07–93.33%. Restricting attention to recorded ages gives 10.55–89.65% for that subset. The overall majority among all ages cannot settle whether a majority of the younger divers were local.

## What changes in a reconstruction?

The paper describes village sharing, union sales and arrangements with boat owners and companies (p. 52). Consider two shores with similar catches. One might draw experienced itinerant crews through a broker. Another might spread skills through households that take in workers. Both could sustain specialised diving while producing very different ties between maritime labour, residence and kinship. The table cannot assign either arrangement to a coast.

The [earlier simulation](DIVERKIN.md) lets a child follow a mother's occupation or draw from the whole village. The field accounts suggest a third route through a particular employer or spouse's family. That creates a reason to track teachers, partners and access to fishing grounds separately. The counts here cannot calibrate maternal transmission, mating or a selective advantage. They give a modern example of what [workforce totals](COHORTS.md) can hide. Extending those institutions back 100,000 years would require independent evidence.

## Reproduce

Run `sh research/fields/face/replay_divercoast.sh` from the public root. [Replay](replay_divercoast.sh) used Python 3.12.3 and Lean 4.36.0. The [calculation](divercoast.py) uses hand-checked aggregate margins from [the issue PDF, page 63](https://marineagronomy.org/sites/default/files/Improving%20Gender%20Equity%20in%20Aquaculture%20Education%20and%20Training%20-%2030%20years%20of%20Experiences%20in%20the%20Pond%20Dynamics%20Aquaculture%2C%20Aquaculture%2C%20and%20AquaFish%20Collaborative%20Research%20Support%20Programs.pdf#page=63), SHA-256 `1e9cf2dbb1204b4af87569f02d937160bb065b584aec79ea5e2d1e9c252c24e3`. [Results](divercoast.txt) include the endpoints as counts. [Tests](test_divercoast.py) check row and column sums and enumerate small feasible tables. [Lean](DiverCoast.lean) checks the count inequalities only.
