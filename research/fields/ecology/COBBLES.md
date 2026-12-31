# Did people follow the retreating shore for stone?

> **Working note · open for review.** AI-assisted reanalysis of open archaeological data. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Pinnacle%20Point%20stone%20sources). A recording batch can also identify different excavated deposits. The comparison cannot assign a cause to the difference between batches.

**At Pinnacle Point 5–6, the shift away from silcrete cobbles as the sea retreated is much clearer than the subsequent return.** The return appears in the published totals. Its direction changes under some ways of comparing like with like. Quartzite provides a useful counterexample. Most classified quartzite still came from cobbles even in the glacial period.

Imagine hunters leaving the cave to work on the exposed plain. A party could obtain silcrete at an inland outcrop while other members still visited the shore. A second possibility is that people based nearer the moving shore brought selected tools to the cave. The same stone counts could arise in either history. [Seasonal shell collection](SEASONS.md) supplies a different line of evidence for visits. Neither tells us how many people stayed at camps that are now underwater.

## A cave and a moving coastline

The [original study, Tables 1–3 and Figure 1](https://doi.org/10.1371/journal.pone.0174051) groups cave deposits by marine isotope stage (MIS). Its two sampled MIS 5 units have mean age estimates of 89 and 81 thousand years. These are later than the proposed transition around 100 thousand years ago. The distances below use Table 1's approximate means. Within MIS 4 the coast fluctuated substantially.

| Stage, oldest first | Mean distance to shore | Silcrete cobbles among classified pieces | Quartzite cobbles among classified pieces |
|---|---:|---:|---:|
| MIS 5 | 1.4 km | 34/56 (61%) | 506/522 (97%) |
| MIS 4 | 15 km | 102/700 (15%) | 323/374 (86%) |
| MIS 3 | 8 km | 22/66 (33%) | 77/81 (95%) |

The study places primary silcrete sources about 8.5 km away. A retreat could make outcrops more attractive even if people continued to harvest shellfish. Some MIS 4 levels contain dense shell remains. Water wear can also predate collection. The paper describes quartzite cobbles in conglomerates as well as on beaches. The table cannot demonstrate a journey to the contemporary waterline.

## Where the apparent rebound comes from

The supplement records whether an artefact was inferred to come from a cobble or an outcrop. Most pieces have neither label. The paper describes combining an earlier study with a new recording campaign. I split the data by the recording code with the most MIS 4 silcrete pieces, chosen by sample size alone, versus the other five pooled. I use these as batches because coverage differs. No individual attribution is needed.

| Silcrete | Largest MIS 4 batch | Other batches pooled | Classified in total |
|---|---:|---:|---:|
| MIS 5 | 10/17 (59%) | 24/39 (62%) | 56/777 |
| MIS 4 | 85/657 (13%) | 17/43 (40%) | 700/5,421 |
| MIS 3 | 7/20 (35%) | 15/46 (33%) | 66/1,483 |

Both columns fall from MIS 5 to MIS 4. From MIS 4 to MIS 3 one rises by 22.1 percentage points while the other falls by 6.9. The largest batch supplies 94% of classified MIS 4 silcrete and 30% of classified MIS 3 silcrete.

* Give that batch the same share in each stage and the later change switches direction at **23.89%**. Equal halves give 26.2% then 33.8%. Giving the largest batch one sixth and pooling the rest gives 35.1% then 33.0%.
* Giving **each of the six codes** one sixth gives 23.4% then 35.0%. Three of six rise. The distinction matters because pooling weights the other five by how many classified pieces they have. A few small samples can heavily influence equal weighting.
* Restricting to flakes and flake fragments preserves the disagreement. The largest batch rises from 65/450 to 5/15. The rest fall from 11/24 to 10/25. Requiring partial or full cortex also preserves the opposing directions.
* For quartzite the later change is positive in both broad groups, by 9.7 and 2.2 points. Only two of six individual codes increase strictly. Both broad groups start close to the maximum possible share.

These are alternative descriptions of excavated material. None of the weights measures how often people visited a source. Several artefacts can come from one nodule, and the sample covers selected excavation lots. Treating every piece as an independent procurement decision would overstate the precision.

## How much information was retained?

The largest batch has no entries for chatter marks or roundness in these two materials. Other records sometimes include both fields. The blank fields do not establish which observations were made at the time. The batches also cover different elevations.

Within MIS 4, I grouped silcrete by the integer part of recorded elevation and retained bins represented in both batches. I weighted each bin by the smaller of the two batch counts. On that shared distribution **12.65% versus 3.55%** of pieces have a source label. A metre of deposit can span different occupations and excavation areas. This check leaves both recording practice and genuine differences in the stone as explanations.

A separate calculation counts recorded silcrete cobbles per **all** silcrete pieces. That yield falls from 102/5,421 (1.88%) to 22/1,483 (1.48%) even while the fraction among classified pieces rises. This measures the visibility of evidence. It leaves the origin of unclassified pieces unknown. A useful next comparison would have independent observers rescore a common sample from the same layers with source, period and earlier labels concealed.

## Reproduction

Wilkins et al. (2017), [Lithic technological responses to Late Pleistocene glacial cycling at Pinnacle Point Site 5-6, South Africa](https://doi.org/10.1371/journal.pone.0174051), CC BY. New aggregate calculations from [S4](https://doi.org/10.1371/journal.pone.0174051.s004) and [S5](https://doi.org/10.1371/journal.pone.0174051.s005). The [script](cobbles.py) checks both workbook hashes, reproduces the three Table 3 stage totals when an artefact class is present and checks the material totals and both source counts against S4 Tables A and D. The material analysis retains rows without an artefact class as in Table A.

[Output](cobbles.txt) · [Tests](test_cobbles.py) · [Lean](Cobbles.lean). Lean verifies the two-batch weighting threshold, the earlier silcrete comparison and the denominator reversal given the counts. It cannot certify archaeological source assignments.

```sh
uv run --with openpyxl==3.1.5 python cobbles.py > /tmp/cobbles.out
diff -u cobbles.txt /tmp/cobbles.out
uv run --with openpyxl==3.1.5 python -m unittest test_cobbles
lean +leanprover/lean4:v4.36.0 Cobbles.lean
```
