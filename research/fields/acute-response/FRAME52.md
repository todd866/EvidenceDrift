# How did six serum tests become urine tests?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFRAME52.md). Please use public evidence only.

A [2025 bladder cancer network meta-analysis](https://doi.org/10.3389/fonc.2025.1649420) lists six Yu results under urine in Table 1. [Yu et al.](https://doi.org/10.1080/07853890.2023.2172206) measured serum. **All twelve sensitivity and specificity values match the primary paper’s Table 3.** The specimen, study phase and number of people behind the rates are separate questions.

| What is being counted? | Cancer | Controls |
|---|---:|---:|
| Yu screening phase | 28 | 28 |
| Yu validation phase | 84 | 84 |
| Whole study | 112 | 112 |
| Each of six reconstructed diagnostic tables in the review | 112 | 112 |
| Review sample-size columns in successive rows | 112 through 117 | 112 through 117 |

All twelve rates can be obtained by rounding integer fractions over 84 to four decimal places. Only five can be obtained over 112. Multiplying each rate by 112 and rounding reproduces all twelve published true-positive and true-negative counts. For example the three-marker panel’s 86.90% sensitivity and 77.38% specificity fit 73/84 and 65/84. The review lists 97/112 and 87/112.

The review compares urine and blood biomarkers separately in Figures 3 and 4. Its charts aggregate markers. We cannot tell from them whether the model used the table’s specimen assignments or which sample sizes entered the fit. No change in ranking has been established. A serum result cannot validate a urine assay. Six markers or panels measured on one group also do not supply six independent cohorts.

## How often did the counts disagree?

A Europe PMC search on 2 January 2027 returned 52 open-access records. The [audit](frame52.py) pins the version-one PMC XML set and expands merged table cells. It looks for distinct TP, FP, FN and TN headers in the first four rows, reads equal-width rows with four integer counts and compares TP + FN and TN + FP to separately stated group sizes. A mismatch in either group counts once.

| Stage | Papers | Rows |
|---|---:|---:|
| Matching headers and readable counts | 18 | 331 |
| Both group sizes also readable | 15 | 275 |
| At least one mismatch using printed headers | 3 | 24 |

* Bladder cancer, 13 rows. Besides Yu, the Gayed and Yang blocks also increment both size columns while the cell totals stay fixed within each block. One further row gives 26 controls with cells accounting for 22.
* [Lung miR-21](LUNG21.md), one row. The review lists 64 cases and accounts for 63.
* [Lung miR-148/152](https://doi.org/10.1097/MD.0000000000028061), all ten rows. Reading the last two columns as FN then TN instead of the printed TN then FN reconciles four. Three Li comparisons use 20 controls instead of 30, consistent with [the primary study’s](https://pubmed.ncbi.nlm.nih.gov/25904302/) benign pulmonary disease comparison excluding ten healthy volunteers. Three Yang comparisons imply **300 cases and 152 controls**. [Yang et al.](https://pubmed.ncbi.nlm.nih.gov/25501703/) report 152 cases and 300 controls. Even before resolving the headers, the TP entries of 255, 249 and 225 exceed 152. The [forest plot](https://pmc-oa-opendata.s3.amazonaws.com/PMC9191337.1/medi-100-e28061-g005.jpg) shows sensitivities of 85%, 83% and 75%, consistent with division by 300. The review’s abstract counts eight trials in four studies while its results and plot use ten comparisons in five studies.

This is a screen for incompatible descriptions. A different analysis subset, a heading error and a wrong denominator require different responses. Rows cluster within studies. The 37 papers outside the paired check are unclassified, including the [breast cancer example](HUNDRED.md) that prompted the search. Even matching totals cannot verify assay identity or cohort independence. The fraction 3/15 describes this extraction only.

```
TITLE_ABS:"microRNA" AND TITLE_ABS:"sensitivity" AND TITLE_ABS:"specificity" AND TITLE:"meta-analysis" AND (TITLE:"cancer" OR TITLE:"carcinoma") AND OPEN_ACCESS:Y AND FIRST_PDATE:[2010-01-01 TO 2026-12-31]
```

The code reads local PMC XML files if present and otherwise fetches individual public objects. The group-size column map was inspected manually. It excludes tables with only a combined sample size. Irregular row widths exclude most rows in PMC7877941. The Yang comparison and forest plot were checked manually.
