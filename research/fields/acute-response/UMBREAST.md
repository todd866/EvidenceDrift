# How 22 breast cancer reviews became 30 rows and 46,019 observations

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FUMBREAST.md). Please use public evidence only.

A [2023 umbrella review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9885171/) reports 28,765 patients and 17,254 healthy individuals in its diagnostic analysis. Summing the 30 rows of [Supplementary Table S10](https://pmc-oa-opendata.s3.amazonaws.com/PMC9885171.1/DataSheet2.ZIP) reproduces both totals exactly. **Six rows contributing 4,008 of those entries are marker subgroups of two reviews already counted in full.** That is 8.7% of the headline sum before considering overlap between different reviews.

## Follow the participants

[Figure 2](https://www.frontiersin.org/files/Articles/1096524/fmolb-10-1096524-HTML/image_m/fmolb-10-1096524-g002.jpg) displays four estimates each for Yu and Jiang. S10 identifies the overall estimate and three subgroups for each.

| Source | Overall cases / controls | MALAT1 | H19 | HOTAIR | Additional subgroup entries |
|---|---:|---:|---:|---:|---:|
| [Yu, Tables 1 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5860138/) |835 / 725|320 / 207|315 / 284|244 / 246|1,616|
| [Jiang, Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7238389/) |2,425 / 2,075|744 / 526|246 / 182|344 / 350|2,392|

For Yu, matching the marker names in the original study list reproduces all six subgroup counts. One study alone contributes the same 86 cases and 60 controls to all three marker lists. For Jiang, summing the diagnostic cells in Table 1 reproduces five of six counts. HOTAIR yields 334 cases, ten fewer than S10. Jiang's Table 2 total of 684 agrees with 334 + 350. Its MALAT1 total of 1,670 differs from the Table 1 sum of 1,270.

Removing these six printed subgroup rows leaves **26,552 case entries and 15,459 control entries**. This is still a sum of study counts. We have not resolved overlap across reviews, other repeated estimates such as Cai, or whether controls were healthy. The ten-case discrepancy means 4,008 is the contribution of the printed rows, not a count of verified duplicate people.

## The same point estimate gains precision

We arrived here by tracing [Xin et al.](XIN.md) forward. The [2017 review, pp. 284 and 289](https://www.europeanreview.org/wp/wp-content/uploads/284-291-Diagnostic-value-of-microRNAs-in-breast-cancer-a-meta-analysis.pdf) and the umbrella review's Figure 2 show the following values for Xin ZC, 2017.

| Measure | Original 95% interval | Umbrella plot 95% interval | Width ratio, original / later |
|---|---:|---:|---:|
| Sensitivity 0.85 |0.81–0.88|0.84–0.86|3.50|
| Specificity 0.77 |0.69–0.82|0.75–0.79|3.25|

The umbrella row retains Xin's reported 2,351 cases and 2,230 controls. Its narrower intervals are close to what a single binomial sample of that size would yield. That comparison cannot establish the authors' computation. The plot carries forward summary rates. It does not reproduce Xin's two blood rows directly. We cannot infer the impact of those individual rows on the umbrella estimate from the citation alone.

## What the totals support

Reporting marker subgroups helps readers compare tests. Counting a subgroup again in the participant total changes the unit from people to contributions. A synthesis needs the links between marker, sample, cohort and review to tell those quantities apart. The umbrella authors themselves flagged methodological weaknesses in the underlying reviews. This audit does not estimate a corrected pooled sensitivity or demonstrate a change in clinical practice.

[Replay](umbreast.py) checks four pinned files in order, the S10 ZIP above and version-one PMC XML for [Yu](https://pmc-oa-opendata.s3.amazonaws.com/PMC5860138.1/PMC5860138.1.xml), [Jiang](https://pmc-oa-opendata.s3.amazonaws.com/PMC7238389.1/PMC7238389.1.xml) and [the umbrella review](https://pmc-oa-opendata.s3.amazonaws.com/PMC9885171.1/PMC9885171.1.xml). Interval endpoints were transcribed from the published figures and text. Widths use displayed precision.
