# How many independent samples support the breast cancer comparison?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTROMAFIELDS.md). Please use public evidence only.

In [Figure 4d–e of a Nature Communications study](https://doi.org/10.1038/s41467-026-73163-4), 22 of 24 immune marker comparisons fall below p = 0.05. Giving each tissue sample equal weight brings that count to **8 of 24**. All 24 mean differences keep their direction.

[Strange Models on 27 December 2026](https://strangemodels.com/five-cancer-papers/) questioned which tissue compartment two boxes in Figure 4d show. We asked a separate question. How much evidence about differences between cancers comes from looking at more places in the same specimen?

## Where the result changes

The paper reports lower tumour CD8 and CD20 in Li-Fraumeni syndrome (LFS) across both HER2 groups. For HER2-positive disease, 76 fields versus 28 come from only 10 versus 4 sample labels. For tumour CD8, the LFS deficit shifts modestly from 2,438 to 2,280 fluorescence units while the two-sided Welch p-value moves from 2.42 × 10⁻⁹ to 0.056. For tumour CD20 it moves from 2.81 × 10⁻⁸ to 0.148. Both markers remain below 0.001 in HER2-negative disease using sample means.

| Panel and ER-positive subgroup | Fields LFS / comparison | Sample labels LFS / comparison | Below 0.05 by field | Below 0.05 by sample |
|---|---:|---:|---:|---:|
| 4d HER2− | 40 / 128 | 4 / 14 | 6 | 6 |
| 4d HER2+ | 76 / 28 | 10 / 4 | 5 | 1 |
| 4e HER2− | 60 / 132 | 3 / 13 | 5 | 0 |
| 4e HER2+ | 80 / 29 | 8 / 4 | 6 | 1 |

Each row covers three markers in tumour and surrounding tissue. The [published caption on page 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC13402668.1/PMC13402668.1.pdf#page=9) explicitly counts fields. It repeats the 4d counts for 4e. The 4e worksheet has **301 fields versus the caption's 272**. Its 301 rows reproduce all twelve 4e tests.

## What the data can support

More fields can reveal genuine variation within a tumour. They cannot establish how that tumour differs from other people's tumours with the precision of independent specimens. A larger biopsy can also carry more weight in the field average. Collapsing to sample means changes both weighting and uncertainty and discards spatial information. A hierarchical analysis with patient, specimen and field identifiers could separate those effects.

[The checker](stromafields.py) takes the [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC13402668.1/41467_2026_73163_MOESM6_ESM.xlsx) as its argument. It checks the file hash and reproduces all 24 workbook p-values to three significant figures from columns D–I of Fig4d and Fig4e. It repeats the same Welch tests after averaging within column C separately for each group and subtype. Sample labels are proxies. We have no independent patient linkage and do not sum people across panels.

The threshold counts are descriptive, correlated and unadjusted for multiple comparisons. With as few as three labels in one group, sample-level estimates are uncertain. This sensitivity check weakens the evidence for uniformity across subtypes. It neither establishes a subtype interaction nor rules out the biological effect. It does not resolve the original plotting question or establish a treatment consequence.
