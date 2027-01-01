# Who could stop the fishing?

[Who inherits the house, and who takes over the fishery?](SUCCESSION.md)

> **Working comparison · open for review.** AI-assisted analysis of a historical survey. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fishing%20and%20local%20leadership). The observations describe ethnographic records, sometimes spanning several political communities. They cannot characterise people alive today.

At Celilo Falls on the Columbia River, a whistle marked the fishing day. If someone fell into the river, fishing stopped for the rest of the day. The [Columbia River Inter-Tribal Fish Commission](https://critfc.org/salmon-culture/tribal-salmon-culture/celilo-falls/) also describes a share for people without anyone able to fish for them, supplies for visitors and a family claim on what remained. A household could have a strong claim on its catch while someone else could stop every fisher on the river at that place.

**The regional comparison changes direction depending on which political question we ask.** Among records with abundant fish and weirs equipped with traps, the Northwest Coast sample more often describes rank within kin groups. The inland sample more often describes a local leader with assistants or a formal council. Seven inland records combine that office with slavery and no recorded kin rank. A community could organise work, use coerced labour and give relatives quite different rights from those of a neighbouring community.

## Comparing productive fisheries

I used the regions in [the earlier comparison](FISHSTORE.md) and added an inland comparison covering parts of western Canada and the western United States. I selected the highest annual fish production band (135 = 7, 800–1,000 pounds per square mile) and weirs with traps (146 = 3). Every record in the top band in these regions already has that technology. This sample cannot separate its contribution from the rest of the fishing economy.

| Survey sample | Records | Ranked kin units | Leader with assistants or council | Both | Slavery recorded | Office plus slavery without kin rank |
|---|---:|---:|---:|---:|---:|---:|
| Northwest Coast | 34 | 29 | 5 | 4 | 33 | 1 |
| Inland | 15 | 1 | 10 | 0 | 11 | 7 |
| California | 17 | 1 | 6 | 0 | 5 | 0 |

Rank is 318 = 3. Office is 335 = 3, a single local leader with functional assistants, a formal council or assembly, or both, without an elaborate political hierarchy. A leader with only an informal council falls outside this definition. Slavery is 436 = 2 or 3. The other code includes both absence and rarity. The survey does not establish that enslaved people built these weirs or that officeholders controlled them.

Two qualifications make a big difference.

* **Who could be ranked?** Only 29 Northwest, three inland and four California records have a descent unit beyond the individual’s bilateral kindred (312 ≠ 1). Within that subset, rank appears in 29/29, 1/3 and 1/4. The inland sample gives very little information about how often comparable descent units developed internal rank. Twelve of the 15 inland records lack that kind of unit.
* **What counts as leadership?** Include every leadership code except dispersed authority (335 = 1) and the inland advantage shrinks to 13/15 versus 28/34. Restrict both regions to fish as the leading staple and fishing parties largely made up of male relatives (136 = 5, 245 = 4) and this broader comparison reverses to 5/7 versus 25/31. The narrower office comparison still gives 4/7 versus 5/31, and kin rank 1/7 versus 26/31. California has six records in this restriction and none with the specified office.

## The power to call a halt

Of the 21 records across the three regions with the specified office, 20 report no authority above the residential kin group for allocating access to subsistence resources among families (340 = 1). One lacks that answer. This question leaves room for authority over the timing of work or emergency responses. The Celilo account illustrates the distinction. I have not assigned it to a survey row.

Likewise, 36 of the 66 records describe outsiders getting some access to local food resources (260 > 1). None reports redistribution of goods or food between communities under 259. Only two of 172 records in the entire survey have a positive code there. Admission to a fishing place and organised transfers of goods could have different histories. The near absence of variation also makes this transfer measure a poor basis for estimating how often people helped visiting relatives.

## What disappears in one number?

[Smith and Codding, pp. 9–10](https://faculty.washington.edu/easmith/Smith%26Codding2026-JAR.pdf#page=9) combine kin ranking, distribution and slavery to study inequality. They explicitly address the absence of some kin units. Here is a different exercise for anyone trying to use a single scale for political complexity.

Give kin rank a weight between zero and one and the specified local office the remaining weight. With the table above, the Northwest mean exceeds the inland mean once rank gets more than 265/666 of the weight, about 40%. In the smaller fishing-party comparison it takes 89/240, about 37%. Neither threshold tells us what the weights should be. An index of inequality could be well suited to its purpose and still say little about who could coordinate a rescue.

Dropping each language code in turn preserves both original directions in each sample. So do all eight ways of including or excluding the three records with a dominant fish staple and missing fishing-party information in the Northwest and inland samples. These checks leave shared history, dependent reports and uneven coverage unresolved. The choices were exploratory.

## Reconstructing an earlier coastline

An inland bottleneck can concentrate visitors, work and risk even when the people involved spend much of the year apart. A coast with many landing places might instead support powerful families able to move crews among them. Either could depend on the other for food during a failed season. The fish themselves connect the ocean to inland reaches. Treating the two regions as independent ecological experiments would obscure that relationship.

A surviving weir would be valuable evidence about harvesting. It would leave open who gave the signal to begin, who could claim food without working, and whether a leader kept authority after the season. A lost shore could have sustained all three arrangements. The survey gives no date for their appearance and no reason to carry a particular historical institution back 100,000 years.

## Reproduce

J. G. Jorgensen (1980), *Western Indians*, via [D-PLACE WNAI v3.2](https://doi.org/10.5281/zenodo.17602055), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Noncommercial research using [codes](https://github.com/D-PLACE/dplace-dataset-wnai/blob/934e2a499d1b5810aa9a3e4271c22d049e3909c9/cldf/codes.csv) and [variable definitions](https://github.com/D-PLACE/dplace-dataset-wnai/blob/934e2a499d1b5810aa9a3e4271c22d049e3909c9/cldf/variables.csv). Northwest 1–34, California 35–90 excluding 79, inland 93–113. Regions include several kinds of waterways. The annual production measure leaves run timing, alternative food sources and control over storage unresolved.

Run these commands here with Python 3.11+, curl and Lean via elan. The [analysis](runs.py) uses the [hash-checking reader](feuds.py). [Results](runs.txt) · [tests](test_runs.py) · [Lean](Runs.lean). Lean verifies the two weighting thresholds and leadership comparisons given the stated counts. It cannot verify the historical coding.

```sh
python3 -B -m unittest test_runs
python3 -B runs.py | diff -u runs.txt -
lean +leanprover/lean4:v4.36.0 Runs.lean
```
