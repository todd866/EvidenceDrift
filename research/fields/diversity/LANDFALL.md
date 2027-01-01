# Did the maternal lineages split before the crossing to Sahul?

> **Working note · open for review.** AI-assisted reanalysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sahul%20chronology).

[What could a later crossing bring to Sahul?](VOYAGES.md)

[Group size and the time between arrivals](LANDINGS.md)

[Later movement through Wallacea and traces of the first crossing](WALLACEA.md)

People could have learned to maintain boats, ferry children and revisit islands for thousands of years before a community established itself in Sahul, the landmass that included Australia and New Guinea. The first landing, the arrival of the ancestors of surviving communities and the oldest shared maternal ancestor are three different events.

## Reconstructing the long chronology

The [2,456-mitogenome study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12662211/) uses the overlap of three reported intervals to quote approximate lineage ages. I extracted aggregate Table S3 in the [workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC12662211.1/sciadv.ady9493_data_s1_and_tables_s1_to_s3.zip). For haplogroup P the overlaps recover the paper's approximate 60–63 thousand years. All dates below are thousands of years before present.

| Lineage | Maximum likelihood | Rho | Bayesian skyline | Overlap |
|---|---:|---:|---:|---:|
| P | 59.51–70.01 | 42.74–63.44 | 45.98–68.98 | 59.51–63.44 |
| P11 | 56.09–68.12 | 37.02–79.77 | 41.04–63.98 | 56.09–63.98 |
| S | 50.68–66.89 | 38.00–57.15 | 45.60–68.23 | 50.68–57.15 |
| M15′16 | 59.91–76.71 | 45.34–85.15 | 45.22–72.16 | 59.91–72.16 |

These methods reuse observations. Their intervals include both confidence and posterior intervals. The overlap has no established 95% coverage. I use it as an input to a sensitivity analysis. Displayed digits make the arithmetic reproducible and greatly exceed historical precision.

## What turns a lineage age into a landfall date?

First suppose P diversified outside Sahul and descendants crossed during one founding movement. This gives an upper age limit from P. Then suppose the Australian branches P5, P6, P7, P8, P11 and P12 each diversified inside Sahul. The oldest required minimum among them is P11 at 56.09. The implied entry window is **56.09–63.44**.

For a stronger scenario, require the same arrival for the founders of S, O, M15′16, M42a and M42c, with each listed split after entry and the M and N roots before entry. The window becomes **59.91–63.44**. This is my single-arrival construction. The study considers multiple routes. The two edges now come from different lineages, and the younger edge comes entirely from the maximum-likelihood lower limit for M15′16. [Table S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC12662211.1/sciadv.ady9493_sm.pdf#page=35) groups M14, M15 and M16 together in just five of 359 Australian sequences after its exclusions. Their rarity today cannot locate the ancestral split.

| Interval choice, same strong assumptions | Permitted arrival ages |
|---|---:|
| Three-method overlap | 59.91–63.44 |
| Leave maximum likelihood out | 45.60–63.44 |
| Leave rho out | 59.91–68.98 |
| Leave skyline out | 59.91–63.44 |
| Skyline with the alternative mutation rate alone | 37.47–58.44 |
| Constant-size model alone | 48.23–80.14 |

**Correction on M14.** I removed M14 from the requirement for local branching. The study describes one Australian sequence and one from Saudi Arabia. Their shared ancestor does not date a split within Sahul. The printed windows are unchanged on replay. The connection between M15 and M16 is also weak. Dropping that joint date under the three-method rule moves the lower limit to P11 at 56.09. [What does a younger crossing require of the founding group?](MOTHERSAHUL.md)

These are feasibility limits using marginal intervals. They omit joint uncertainty, correlated age estimates and constraints elsewhere on the tree. The alternative rate has calibration and selection issues discussed in the paper. Giving all models equal credibility would require further justification.

## What each rival history has to explain

* **Arrival at 50.5.** Under the three-method rule the M15′16 split must predate entry by at least 9.41 thousand years and P11 by at least 5.59. Several related maternal lines could travel together or join each other later. The source population could lose those lineages. This history requires an explanation for their modern geography.
* **Arrival at 60.** The strong scenario allows it. A [recombination study](https://pubmed.ncbi.nlm.nih.gov/39666853/) places most shared Neanderthal gene flow around 50.5–43.5. If that timing holds, an isolated population already in Sahul by 60 could not receive that later ancestry without subsequent contact. A [short chronology argument](https://doi.org/10.1002/arco.70002) gives this substantial weight. Testing later contact requires joint demographic fits. Maternal persistence can coexist with substantial genome-wide turnover.
* **Arrival at 65.** The [Madjedbebe interpretation](https://doi.org/10.1038/nature22968) can coexist with the P ceiling if the P-bearing entry occurred at least 1.56 thousand years later, or if the root geography or clock differs. A first visit need leave no surviving maternal descendants.

I would keep repeated crossings and uneven survival in the reconstruction. These calculations cannot choose a route or establish the age of seafaring in Africa. Archaeological dates used to favour a clock cannot then provide a fully independent confirmation of that same chronology.

## Reproduce

[Code](landfall.py) · [Results](landfall.txt) · [Conditional bounds](Landfall.lean). The script checks the archive hash and reads only the two aggregate S3 sheets in memory. It matches repeated method blocks by lineage name. Lean checks the timing implications given the endpoints. Run here with curl, uv and Lean installed.

```sh
uv run --python 3.13 --with openpyxl==3.1.5 python landfall.py > landfall.tmp && diff -u landfall.txt landfall.tmp
lean +leanprover/lean4:v4.36.0 Landfall.lean
```
