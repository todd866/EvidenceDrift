# Who inherits the house, and who takes over the fishery?

> **Working comparison · open for review.** AI-assisted exploratory analysis of historical survey codes. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fishing%20succession). Historical records can combine several communities. They do not describe the rights of present-day peoples.

Imagine arriving at a familiar fishing place after the death of the relative who used to receive you. The house may have passed to one person and responsibility for the fishing place to another. Would a promise of hospitality still hold? A family might need ties to both successors to keep its old seasonal circuit.

**The survey gives good reason to separate those two successions.** In nine records the eldest child succeeds at the fishery while a child judged most capable succeeds at the house. In nine others the house passes to the eldest child while the fishing place passes to a relative judged most capable, potentially outside the immediate family. Both arrangements occur among productive fisheries with the same broad harvesting equipment.

This matters for histories built from settlement remains. Even if we knew a house stayed in the family, we could still get the line of authority at the fishery wrong. Inheritance here can mean supervision. The survey does not link named heirs across properties, and a single person could qualify under both rules.

## A striking difference in access

I used all 66 records in the highest fish production category of [Jorgensen’s survey](https://github.com/D-PLACE/dplace-dataset-wnai/tree/934e2a499d1b5810aa9a3e4271c22d049e3909c9). All report weirs with traps. [Earlier work](RUNS.md) compared offices and kin rank. Here are four combinations where both succession rules refer to kin leaders. These are all the records in that category with codes 279 in 3–5 and 281 in 2–4.

| Fishing place | House | Records | No outside access | Ranked kin units | Seasonal departures with a resident core |
|---|---|---:|---:|---:|---:|
| Eldest child | Most capable child | 9 | 9 | 9 | 9 |
| Eldest child | Eldest child | 2 | 1 | 2 | 2 |
| Most capable relative | Eldest child | 9 | 6 | 8 | 8 |
| Most capable relative | Most capable relative | 10 | 0 | 7 | 7 |

The final two rows hold the succession rule at the fishery fixed. The difference in recorded refusal is 67 percentage points. All 19 records have distinct language codes. Even so, they could share histories, neighbours and reporting conventions. I chose this comparison after inspecting the table. Outside the highest fish band just one record has either of these two combinations. It pairs two most-capable-relative rules with **no outside access**, a direct exception to the pattern in the last row.

The access question (260) concerns local food resources generally. It cannot establish who could fish at a given weir, settle permanently, marry in or take refuge during a shortage. Families excluded from prime habitat may also be missing from an account centred on residents. The records give no estimate of forced movement inland.

## How many genuinely different comparisons?

I paired records from the last two rows, requiring the same fishing ownership code (271) and kin rank code (318). Only two combinations of ownership and rank occur on both sides.

* For ownership by patridemes or patrihouseholds with ranked kin units, eight eldest-child house records face just one capable-relative house record. Six of the eight report refusal. The other two and the sole counterpart report access.
* For mixed individual and kin ownership with rank code 1, one record on each side reports access.

Code 318 = 1 means no demonstrated kinship units. Its coexistence with a code explicitly mentioning kin ownership raises a question about definitions or coding. Dropping this second stratum leaves one possible disjoint comparison at unrestricted distance, still with either zero or one difference.

That gives nine possible pairs, six showing a difference. **All six reuse the same comparison record.** Without reuse we can make at most two pairs. Depending on the choice, either zero or one shows a difference. A 100 km distance limit still allows both answers.

| Maximum straight-line separation | Eligible pairs | Most pairs without reuse | Pairs differing in refusal among those largest sets |
|---|---:|---:|---:|
| 50 km | 1 | 1 | 0 |
| 100 km | 3 | 2 | 0–1 |
| 200 km | 6 | 2 | 0–1 |
| No effective limit | 9 | 2 | 0–1 |

Distances use survey reference points on a sphere. Travel by water, seasonal territories and survey boundaries could all change who counted as neighbours. The [full results](succession.txt) include comparisons without these requirements. At 100 km with distance alone, the largest sets have three pairs, with one or two differences. Ownership and rank could themselves be part of the political history being explained. Holding them fixed asks a narrower question and discards much of the original variation.

## What I would carry back to a lost shore

A resident core could keep houses occupied while other members travelled between seasonal camps. Who welcomed returning families might depend on a sequence of deaths, marriages and choices about competence. A second possibility is that a wider kinship system determined house succession, ownership and obligations to visitors together. The survey leaves both histories open. The strongest lesson for a reconstruction around 100,000 years ago is to allow continuity of occupation alongside changes in who had a claim. This comparison supplies no date for such institutions.

## Reproduce

Noncommercial aggregate analysis of J. G. Jorgensen (1980), *Western Indians*, via [D-PLACE WNAI v3.2](https://doi.org/10.5281/zenodo.17602055), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). [Codebook](https://github.com/D-PLACE/dplace-dataset-wnai/blob/934e2a499d1b5810aa9a3e4271c22d049e3909c9/cldf/codes.csv). Selection uses 135 = 7 and checks 146 = 3. Refusal, rank and seasonal departures use 260 = 1, 318 = 3 and 284 = 4. The output includes all succession combinations and missing house codes.

[Python](succession.py) uses the [pinned reader](feuds.py). For each set of used right-hand records it tracks the smallest and largest difference in refusals after each left-hand record. [Tests](test_succession.py) check all 4,096 signed or absent edge patterns on two by three records against exhaustive enumeration. [Lean](Succession.lean) checks the sharp bounds given the two shared strata without a distance limit. It does not check the survey or geographic matching.

Run here with Python 3.11+, curl and Lean via elan.

```sh
python3 -B -m unittest test_succession
python3 -B succession.py | diff -u succession.txt -
lean +leanprover/lean4:v4.36.0 Succession.lean
```
