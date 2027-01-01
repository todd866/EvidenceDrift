# Did the chosen breast cancer model win on both published criteria?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FAAMRANK.md). Please use public evidence only.

The [January 2026 PLOS ONE article](https://doi.org/10.1371/journal.pone.0340586) states in the Results accompanying Figure 2A that its chosen 13-gene signature had both the highest average concordance and the smallest variance among methods using 5–15 genes. **Neither ranking holds in the published three-cohort summaries.** All 98 means and sample variances in [S2 Table](https://doi.org/10.1371/journal.pone.0340586.s010) reproduce from the cohort scores to within 10⁻¹².

## Five eligible rows, three distinct performance profiles

| Worksheet rows | Pipeline | Genes | Mean C-index | Sample variance | Mean excluding TCGA |
|---|---|---:|---:|---:|---:|
| 3, 76 | Lasso then StepCox, both or backward | 13 | 0.665137 | 0.004573 | **0.632404** |
| 55, 56 | RSF then StepCox, both or backward | 9 | 0.661363 | **0.004331** | 0.626041 |
| 96 | Lasso then RSF | 9 | **0.725804** | 0.041808 | 0.614680 |

The selected method is row 3. Paired rows have identical reported score triples, which does not establish identical predictions. [Figure 2A](https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0340586.g002) also shows the higher mean near the bottom and the lower variance in the middle. The choice is understandable as a compromise. No row wins both criteria.

## What would make the choice defensible?

Row 96 scores 0.9481 on TCGA, the training cohort, versus 0.5457 and 0.6837 elsewhere. If the other two cohorts share the remaining weight equally, its mean overtakes row 3 as soon as TCGA receives more than 7.54% of the weight. Dropping TCGA gives the chosen method a tie for best mean. Rows 55 and 56 still have smaller variance.

A hypothetical score of mean minus a penalty times variance also favours the selected profile for penalties between about 1.63 and 15.62, using the full three-cohort values. This is our sensitivity analysis. We found no such numerical trade-off specified in the cited selection description. Variation across three cohorts measures neither uncertainty within a cohort nor patient-level agreement.

## How independent was the evaluation?

The Methods and Results describe using overall survival in TCGA, METABRIC and GSE96058 to screen the 89 candidate genes. The last two are also called independent validation datasets and contribute to the choice among 98 models. Even with distinct participants, their outcomes informed development. Their scores cannot give an untouched evaluation of the whole selection procedure. GSE20685 is mentioned separately and has no score column in S2. This check does not assess every other validation or establish the size of any optimism, treatment benefit or intent.

The [checker](aamrank.py) compares the journal and [archived workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC12788691.1/pone.0340586.s010.xlsx) byte for byte and uses exact fractions on the stored decimals. We also read the workbook with openpyxl and inspected the figure. A separate GLM check of the eligible scores agreed on rank order but used population variance. The table above uses the workbook’s sample variance. These are AI-assisted checks, open for independent review.
