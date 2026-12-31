# Did the people who brought shells inland leave descendants at the cave?

> **Working comparison · open for review.** AI-assisted reanalysis of published model summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Kilifi%20reference%20comparisons). No new DNA analysis or assignment of ancestry to living people.

A family could maintain ties to a fishing place by sending children to relatives there, marrying into another community or taking over a route after its former users left. All three histories could leave a coastal connection at an inland cave. Which part could we recover genetically at Panga ya Saidi in Kenya?

**The burial and the best-known cone shell concentrations are separated by over 30,000 years.** The genetic evidence supports regional connections in the much later period. It leaves the direction of movement and the earlier history of the cave open. Even for the later period, one published ancestry estimate changes from 10.8% to 3.1% when the comparison moves from an Ethiopian cave to a Kenyan lakeshore.

## The same place, two different records

[The burial report, supplementary methods](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/Skoglund_Cell_2017_3.pdf#page=17) gives a direct date of 496–322 years before present and identifies context 403. The authors describe marine shell beads in sediment around the burial. There is no context beginning with 403 among the 70 listed in the [shell workbook](https://doi.org/10.1371/journal.pone.0256761.s005). The [shell study](https://doi.org/10.1371/journal.pone.0256761) excluded 41 disc or circular beads of uncertain origin. I cannot tell whether these included any from the fill. Shells in burial sediment could also predate the burial.

The youngest layer in the shell table has an age of about 450 years, within the burial interval. That numerical overlap cannot assign its shells to this burial. The [cone shell concentrations](../ecology/PANGA.md) in Layers 9 and 10 are far older, around 33–48 thousand years. No genetic sequence through those layers is supplied by the burial.

## What changes with the genetic reference?

[Wang and colleagues](https://doi.org/10.1126/sciadv.aaz0183) report around 11% ancestry related to an ancient Levantine reference for the Panga comparison. They point out that this ancestry could have been widespread in northeastern Africa. Their separate test of allele sharing also finds extra affinity to western Eurasian populations relative to Mota. That gives reason to take the signal seriously without requiring a direct journey from the Levant.

I read the alternative fits in [Table S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC7292641.1/aaz0183_Tables_S1_to_S10.xlsx). The model asks how well the target's genetic relationships to a comparison panel can be represented using the specified sources. Mota is an Ethiopian reference about 4,500 years old. Nyarindi is a Kenyan reference from the Lake Victoria region about 3,500 years old. Neither stands for all eastern African foragers.

| Panga model | S3 row | Fit p | Levant-related estimate | Approximate 95% interval |
|---|---:|---:|---:|---:|
| Mota alone | 17 | 0.103 | No separate term | — |
| Mota and ancient Levant | 9 | 0.842 | 10.8% | 5.12 to 16.48% |
| Nyarindi and ancient Levant | 12 | 0.560 | 3.1% | −0.82 to 7.02% |

All three clear a descriptive p ≥ 0.05 screen. A fit p measures compatibility with that model’s restrictions. It gives no probability that a history happened. The one-source test and the coefficient interval answer different questions. A negative endpoint reflects estimation uncertainty. The study used transversions with the allsnps option, so comparisons can use different subsets of genetic markers.

The change of reference alters what is left for the second source to explain. In a hypothetical mixture along one axis, a reference already 77/969 of the way from Mota to the Levantine reference would give 3.1% + 96.9% × 77/969 = 10.8%. This identity illustrates the ambiguity. **It gives no estimate of Nyarindi ancestry.** The published Nyarindi fit using Mota alone has p = 0.00081, and adding a southern African reference still gives p = 0.002. Other dimensions of population history matter.

The two Panga estimates share data. Without their covariance the standard error of their 7.7 percentage point difference can range from 0.9 to 4.9 points given the reported marginal errors. The comparison with 1.96 standard errors changes across those endpoints. That rules out a confident significance claim from the marginal errors alone.

## What holds up across sites?

Holding the two references fixed at Mota and the ancient Levant, two of four additional eastern African comparisons in rows 20–23 clear the same screen. Molo Cave gives 28.0% and Luxmanda 37.1%. Their differences from Panga are 17.2 and 26.3 points. Even the largest possible standard errors from the reported pairs are 4.3 and 4.4 points respectively. Lukenya Hill and Hyrax Hill have fit p values of 0.018 and 0.013. The paper also considers more complex models. The accepted two-source comparisons span different centuries, environments and subsistence histories. They do not measure an effect of living on the coast.

The nearby island comparisons warn against simply favouring whichever reference produces the smaller number. These models use a **southern African** second reference, so their percentages describe a different relationship.

* On Pemba the estimate moves from 3.6% to −2.1%. The latter is outside the physical range despite a fit p of 0.663.
* On Zanzibar it moves from 19.5% to 6.3%. The larger estimate comes from a model with p = 0.004. The smaller comes from one with p = 0.378 and an approximate interval of 2.38–10.22%.

Conversely, a similar percentage can occur with a different ancestry background. Row 33 gives 11.6% for a western Kenyan comparison with a Dinka reference alongside the Levantine one. The resemblance to 10.8% tells us little about a shared route.

## A history worth keeping open

The original study considers whether reliable food at lakes and sea coasts helped foraging communities remain numerous or resist incorporation. Another possibility is that relatives moved between those productive places, maintaining a wider population as particular settlements changed hands. A household might adopt new tools and trade widely while mostly finding partners in that network. Occasional marriage with neighbouring food producers could yield similar genetic affinities. These possibilities make different claims about access, residence and political independence. A single late burial cannot decide among them.

For the much older coastal question, the missing evidence is a sequence of contemporary communities on both ends of a route. Similar ancestry at two places can persist after people stop travelling. A shared shell practice can persist after the people change. At this cave the two records do not yet tell a continuous story.

## Reproduce

[Code](kilifi.py) · [Output](kilifi.txt) · [Tests](test_kilifi.py) · [Lean](Kilifi.lean). Run with uv, curl and Lean via elan. The script checks two workbook hashes and reads the published model table and shell context list. The reader may warn about unsupported spreadsheet extensions. I checked the principal numeric cells against the underlying worksheet XML. No source workbooks are redistributed.

```sh
uv run --with openpyxl==3.1.5 python -B -m unittest test_kilifi
uv run --with openpyxl==3.1.5 python -B kilifi.py | diff -u kilifi.txt -
lean +leanprover/lean4:v4.36.0 Kilifi.lean
```

Intervals use the printed coefficient ± 1.96 standard errors with no adjustment for model selection. For errors s and t, the standard error of a difference lies between |s − t| and s + t because correlation lies between −1 and 1. These bounds cover sampling uncertainty under supplied errors only. Lean verifies the mixture identity and threshold comparisons for the printed numbers. It cannot verify reference suitability, sample dates, population continuity or migration.
