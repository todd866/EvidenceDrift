# How many staging conflicts disappear when two groups are pooled?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHCCSTAGE.md). Please use public evidence only.

In 26 liver cancer papers with comparable tables, three had more node-positive patients than advanced-stage patients in the pooled counts. **Five more passed that check overall but failed it within a subgroup.** Eighteen had neither signal. The [original NEDD4 case](NODESTAGE.md) was outside this search.

These are conditional checks on published counts. Stages I and II require N0 under [standard HCC TNM grouping, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4062385/). The rule applies if nodal status and stage describe the same people at the same assessment, using compatible definitions. A preoperative stage and later pathological or follow-up findings can differ. Study-specific timing, edition and coding have not been established across the sample.

## An example where the overall counts work

[Table 1 of a 2025 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376455/#Tab1) explicitly identifies AJCC stage. The total of 13 node-positive patients could fit inside the 18 advanced cases. The marker split makes that impossible under the common-assessment rule.

| CTHRC1 | People | Stage III–IV | Node positive | Minimum early and positive |
|---|---:|---:|---:|---:|
| Low | 27 | 4 | 8 | 4 |
| High | 27 | 14 | 5 | 0 |
| Pooled without group labels | 54 | 18 | 13 | 0 |

The high group has nine spare advanced cases. Pooling allows four people in the low group to use that capacity on paper. In the actual partition they cannot change groups. [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376455/#Tab3) gives another split with seven positives and two advanced in one group. Its caption names Notch1/NICD while the headers name CTHRC1. We checked both tables against the PDF. We do not add four and five or assume independent cohorts.

## All flagged papers

The numbers below are lower bounds for the indicated tables, never estimates of individual errors. Each link goes to the archived table.

| Source | Pooled | Keeping both groups |
|---|---:|---:|
| [CTHRC1, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376455/#Tab1) / [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376455/#Tab3) | 0 / 0 | 4 / 5 |
| [PRL-3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6243833/#t1-medscimonit-24-8105) | 0 | 1 |
| [miR-505](https://pmc.ncbi.nlm.nih.gov/articles/PMC6603277/#T1) | 0 | 1 |
| [miR-183-5p](https://pmc.ncbi.nlm.nih.gov/articles/PMC7601345/#T1) | 0 | 1 |
| [CircHIPK3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8974013/#t0002) | 0 | 2 |
| [LINC00978](https://pmc.ncbi.nlm.nih.gov/articles/PMC7064789/#T1) | 1 | 3 |
| [miR-320a](https://pmc.ncbi.nlm.nih.gov/articles/PMC7218457/#table2-0300060519896144) | 10 | 10 |
| [circGSE1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9207376/#cas15365-tbl-0001) | 9 | 9 |

## Why the difference is predictable

For a group with y positives and a advanced cases, the least possible number of early positives is max(0, y − a). Put as many positives as possible into advanced cases to attain the bound. The [Lean 4.37.1 proof](HccStage.lean) shows exactly how much pooling hides. It is the smaller of total excess positives and total spare advanced capacity across the two groups. This is a property of the projection from a joint table to its margins. It requires no model for how cancer progresses.

## Selection and reproducibility

Europe PMC search on 1 January 2027 UTC, frozen in the [checker](hccstage.py) as 169 PMC identifiers with SHA-256 hashes of the version-1 open XML files.

```
TITLE:"hepatocellular carcinoma" AND OPEN_ACCESS:Y AND TABLE:"lymph node metastasis" AND TABLE:"TNM stage" AND PUB_YEAR:[2015 TO 2025]
```

The parser requires explicit TNM stage and lymph node metastasis row headings, I–II and III–IV rows, binary nodal labels and matching count denominators. At least one count column qualified in 64 tables from 55 papers. After inspecting formats we restricted the comparison to the first three data columns giving a total and two groups that sum exactly for all four categories. This left 29 tables from 26 papers, with 20 unflagged tables, six subgroup-only and three pooled flags. A pooled flag takes precedence when classifying a paper. Output after the table identifier gives three triples (people, advanced, positive) for the total and each group, then the pooled and stratified bounds.

This exploratory format filter can miss valid studies. The 143 other papers are unclassified. The count is by article, not by independent cohort. The snapshot includes a [paper with an expression of concern](https://pubmed.ncbi.nlm.nih.gov/39526366/) among the subgroup-only flags and a [retracted paper](https://pubmed.ncbi.nlm.nih.gov/43068323/) and [paper with an erratum](https://pubmed.ncbi.nlm.nih.gov/31897222/) among those passing. Dropping those three leaves three pooled, four subgroup-only and sixteen unflagged papers. No connection to the reasons for the notices is assumed.

The check cannot diagnose misconduct, validate a passing paper, or estimate a field-wide rate. The follow-up request for a flagged table is a group-specific stage-by-node cross-tabulation with dates and clinical versus pathological staging basis. A contradiction disappears if the definition linking the variables does not apply.
