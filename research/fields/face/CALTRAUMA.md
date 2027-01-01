# Does resource scarcity predict the injuries a brow might prevent?

[Did coastal conflict put more pressure on the brow?](COASTTRAUMA.md)

[Frontal bone injuries and projectiles at Jebel Sahaba](SAHABA.md)

> **Working note · open for review.** AI-assisted reanalysis of published aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=California%20injury%20comparison).

**The clearest association in central California concerns sharp injuries.** Blunt cranial injury, the closer of the two measures to the brow protection question, gives a much less stable comparison. Neither measure identifies punches to the face.

The [study and Table S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5087046/) cover 127 sites assigned to 19 historical territories, roughly 1,530–230 calibrated years before present. The study reports 3,939 assessments for sharp trauma and 3,947 for blunt trauma. The two sets may overlap. I used the published group counts and percentages. There are no individual burial records in this analysis.

## How much difference survives rounding?

I split the rows at 0.80 on the reported net primary productivity scale to show the influence of the largest row, which sits at that value. This is an exploratory cutoff. Productivity measures modern plant growth and serves as a proxy for ancient food supply.

| Evidence | Assessed below 0.80 | Assessed at or above 0.80 | Difference in percentage points, lower minus higher |
|---|---:|---:|---:|
| Sharp force | 1,730 | 2,209 | +5.41 to +6.89 |
| Blunt cranial | 1,673 | 2,274 | −0.91 to +0.43 |

These are arithmetic bounds. The table gives proportions to two decimal places. For each denominator I kept every integer injury count within half a percentage point of the displayed rate, including ties. This gives 4,752 complete sharp count combinations and 1,584 blunt combinations. One row has no blunt assessments and contributes no information to that outcome.

The paper also reports 286/303 sharp cases and 36/153 blunt cases classified as occurring around death. If the denominators are exactly the injury totals for these rows, 216 sharp combinations and 72 blunt remain. The differences then narrow to +5.87 to +6.79 and −0.30 to +0.43 points. Timing around death cannot on its own establish what caused death. The [Lean check](CalTrauma.lean) verifies two sharp lower bounds and the opposite signs for the blunt endpoints given the count constraints.

## Can productivity and politics be separated?

The [published models](https://pmc.ncbi.nlm.nih.gov/articles/PMC5087046/) fit smooth relationships and consider leadership and territorial organization separately alongside productivity. I used a different, descriptive comparison. How does the injury percentage change per 0.10 increase in reported productivity if we compare territories with the same political codes? I used separate intercepts for the codes and a common linear slope, weighting rows by numbers assessed. These results condition on the injury totals above.

| Comparison | Sharp slope, percentage points | Blunt slope, percentage points |
|---|---:|---:|
| All territories | −2.60 to −2.28 | +0.05 to +0.31 |
| Same leadership code | −1.53 to −1.20 | +1.19 to +1.49 |
| Same territorial code | −1.77 to −1.42 | −0.20 to +0.07 |
| Same pair of political codes | +0.46 to +0.81 | +0.78 to +1.08 |
| Same pair, excluding largest row | −1.01 to −0.38 | −1.26 to −0.68 |

The overall negative sharp slope survives dropping any one territory or any one reported productivity value. It also survives weighting territories equally. The positive sharp slope within political pairs turns negative with equal territory weights. Both signs can arise without any change in the underlying records.

Only two of the five political combinations contain variation in productivity. One of those two contains just two rows, with 31 and 2,177 sharp assessments. That pair supplies 43.4% of the weighted productivity variation within political categories. Its sharp slope is positive, while the other informative category has a negative slope. In the opposite direction, no two territories with identical reported productivity have different political codes. This makes an exact comparison of politics at constant reported productivity impossible. It also leaves much room for different political arrangements within a territory.

## How accurate must the productivity proxy be?

Giving successive distinct productivity values equal spacing keeps the overall sharp slope negative. The overall blunt slope can then take either sign. Holding only the order fixed is weaker still. The [calculation](caltrauma.py) expresses the association as a sum over cuts between successive values, weighted by their spacing. Both signs occur among the cuts for each injury type. A sufficiently large spacing at a cut of the opposite sign can change the overall result without changing rank order.

As a second check I allowed each territory's productivity to move independently by up to the same amount, even if ranks change. For each count reconstruction, I calculated the smallest allowance that could bring the slope to zero. The overall sharp slope needs 0.0895–0.0968 units. Within both political codes the allowance falls to 0.0035–0.0062 units. In 126 of 216 reconstructions it falls below 0.005. If identical displayed productivity values must move together, none reaches zero within 0.005. This matters because several territorial subdivisions share a reported estimate. Counts of reconstructions are not probabilities.

## Reconstructing coastal conflict

A productive fishery can support many households while exposing others to seasonal exclusion. The productivity measure does not tell us who could fish, which harvests failed together or who could call on allies. The [duel and raid comparison](../ecology/FEUDS.md) covers different units and periods. I have not assigned the reported injuries to those events. A system that reduced everyday blows while increasing exposure to projectiles could leave a strong scarcity association for one injury type and little for the other. Recovery, survival and recording differences could also separate the two patterns.

These are much later populations than the proposed Pleistocene coastal networks. The lesson for [orbital protection](OFFSET.md) is to keep the weapon and location of impact explicit. No result here estimates selection for a brow or the political behaviour of a living community.

## Reproduce

[Code and numeric inputs](caltrauma.py) · [Output](caltrauma.txt). The code checks slopes against a separate least-squares fit. For burial weights the sign also follows from the logistic score at zero slope. Within each political category subtract the expected case count at that category's pooled rate from each observed count. The sum of those residuals times productivity gives the score. Dividing its absolute value by the sum of absolute residuals gives the minimum independent perturbation. For tied values sum their residuals first. The intervals cover count rounding alone and leave sampling, dependence, site recovery and historical classification uncertain.

```sh
OPENBLAS_NUM_THREADS=1 uv run --python 3.13 --with numpy==2.6.0 python caltrauma.py > caltrauma.tmp
diff -u caltrauma.txt caltrauma.tmp
lean +leanprover/lean4:v4.36.0 CalTrauma.lean
```
