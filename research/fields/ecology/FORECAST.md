# A dietary pattern that two histories predict equally well

> **Working reconstruction · open for review.** AI-assisted comparison of published measurements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Matjes%20time%20and%20diet). Particularly useful are comparable dates and isotopes from the same tissue across different maternal branches.

At Matjes River on the southern Cape, [one arrangement of eight people](MATERNAL.md) stood out among 280. Those sharing broad maternal branches had remarkably similar dietary isotope measurements. I had given the possibility of inherited food traditions more weight on that basis. **I now give the ranking much less weight. Every branch assignment in these eight observations can be recovered from dating history and period alone.**

The finding still needs an explanation. A family could have retained the right to hunt at a particular place. A community without inherited rights could have switched prey as nearshore habitats changed. Researchers could also have sampled different tissues or different parts of the population in successive projects. In these data the last two possibilities together can mimic the first exactly.

## Recover the grouping without the genetics

Read the prior dating flags from [Supplementary Data File 1 and the calibrated age ranges from File 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM3_ESM.xlsx). Set aside the three people whose dates were previously published. Separate the remaining five according to whether the date falls between 4,000 and 7,500 calibrated years before present.

| Classification from the dating information | Entries | Maternal branch in all entries |
|---|---:|---|
| Previously dated | 3 | L0d1 |
| Newly dated, outside the interval | 3 | L0d2 |
| Newly dated, inside the interval | 2 | L0d3 |

The same split holds anywhere inside the reported ranges for those five if the younger boundary is 3,386–5,480 years and the older boundary 6,395–7,689 years. This only describes the printed ranges. [The study supplement, pp. 11–12](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM1_ESM.pdf#page=12) explains the absence of individual marine reservoir corrections.

That interval was chosen after seeing the pattern. It is not an independently dated ecological transition. The supplement's approximate 4,000–8,000-year Wilton interval changes one assignment at the range midpoints. Using a [regional sea-level highstand of 7,300–6,000 years BP](https://essd.copernicus.org/articles/13/953/2021/) also changes one. The prior dating flag records the history of the evidence. It could reflect which remains were available or differences between measurements. It cannot itself have changed what anyone ate.

## What happens when we hide one person's food signals?

For each entry I hid both isotope values, predicted them from the other seven and compared with the hidden values. Smaller errors are better. The first two columns are mean absolute errors in per mil. The last averages the straight-line distances in the two-isotope plane.

| Prediction from the other entries | Carbon | Nitrogen | Joint |
|---|---:|---:|---:|
| Overall mean | 0.943 | 1.486 | 1.900 |
| Linear trend over time | 0.960 | 1.636 | 1.977 |
| Nearest date | 1.550 | 1.012 | 2.015 |
| Before, during or after the interval | 1.200 | 0.775 | 1.536 |
| Inside versus outside, pooling both ends | 1.180 | 0.790 | 1.515 |
| Previously dated versus newly dated | 0.725 | 1.275 | 1.552 |
| Maternal branch | 0.875 | 0.787 | 1.273 |
| Prior dating first, then period | 0.875 | 0.787 | 1.273 |
| Carbon by prior dating, nitrogen by period | 0.725 | 0.790 | 1.164 |

Group predictions use the remaining group mean, falling back to the remaining overall mean for a singleton. Time uses midpoints. Even searching every split into two, three or four consecutive periods with at least two people each gives a best joint error of 1.536. A simple change through time has trouble with carbon. Separating the two signals helps, although reversing their roles increases joint error to 1.833.

The predictions hide each person's measurements, but the choice of rules benefited from seeing the whole sample. The scores are exploratory. The exact tie has a more general reason. Once the groupings coincide, **any** branch-specific prediction can be assigned to the corresponding dating category. Dropping the three previously dated entries leaves the same problem. The remaining five split identically by period and branch, giving 1.539‰ either way.

## A challenge from the same shelter

[Dewar and Pfeiffer, Table 1](https://doi.org/10.1017/S0033822200056344), give two adult bone collagen measurements from Grave 1. Their conventional radiocarbon dates of 5,148 and 5,368 BP fall between the two middle entries at 4,860 and 5,560 BP. Here all four ages are on the **uncalibrated** scale. The smallest gap between either additional date and any of the original eight is 192 radiocarbon years, or 62 after allowing twice each quoted error.

The middle pair's mean predicts these two additional food signals with an average distance of **2.84‰**. The full eight-person mean does better at **1.96‰**. Across the four measurements nitrogen spans 3.6‰. A single uniform food signal for the period looks unconvincing. The two adults were found together in a museum box. The paper discusses uncertainty about simultaneous burial and marine corrections. I cannot verify distinct identities across collections or assign maternal branches to the two additional measurements. This is a check on a proposed period average, not a replication of the genetic comparison.

## Which history should we carry back to an earlier shore?

I would keep a community with several ways of obtaining food high on the list. At a single shelter people might have arrived from different fishing grounds, or one group might have changed what it brought home from season to season. A claim passed through relatives could matter most during a failure of the usual food supply and barely affect the ordinary diet. [Physical access to a changing shore](NEIGHBOURS.md) and [the ability to get food from others](CHENEGA.md) are separate questions.

The decisive missing comparison is a person from a different branch in the same period, measured on comparable tissue under the same sampling scheme. Repeated examples could tell us whether the association survives when the alternatives make different predictions. Even then, shared maternal ancestry could track residence, teaching or access through a wider family. The data here cannot identify who controlled a landing or tell us how early such arrangements arose.

[Reproduce with sh](replay_forecast.sh), curl, uv and Lean via elan. [Code](forecast.py) · [results](forecast.txt) · [tests](test_forecast.py) · [Lean](Forecast.lean). The runner fetches the [additional source PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A48456C096942709BAB1A80C82F66E21/S0033822200056344a.pdf/approaches_to_estimating_marine_protein_in_human_collagen_for_radiocarbon_date_calibration.pdf#page=7) and the [original inputs](maternal.py), checks digests and compares aggregate results. Tests perturb hidden outcomes and verify the date bounds. Lean proves the conditional equivalence and the interval arithmetic. Neither establishes the actual cause.
