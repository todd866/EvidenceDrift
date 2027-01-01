# Can a correct AUC tell us which eight patients the model flagged?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOVBINDING.md). Please use public evidence only.

**Four different groups of eight survive the same outcome comparisons and all three cross-model rank correlations.** This is a conditional identification test using the 19 validation observations in [Chowdhury et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414761/). It asks what could be recovered if the link from score rows to people were lost.

## What we held fixed

The [alignment audit](OVORDER.md) found that clinical row order recovers AUC 88/90 whereas matching the joint sheet by name gives 45/90. We take clinical order as a hypothesis and set aside the disputed name column. We do **not** treat the alternative assignments as equally likely, or claim that the workbook contains 74 errors. If a trusted record establishes the correct mapping, use it.

Each score row keeps its three prediction columns and the hypothesised chemotherapy outcome. Each person keeps their outcome and separate protein-only score. We allow a one-to-one match only within outcome groups. The rule flags joint scores strictly above the highest score in the sensitive group, selecting eight refractory cases. This retrospective rule illustrates identification. It is not a clinical recommendation.

| Information preserved | Compatible assignments | Distinct sets of eight |
|---|---:|---:|
| All outcome and score rows, ignoring names | 1,316,818,944,000 | 45 |
| Also joint versus protein-only Spearman correlation | 651,751 | 7 |
| Also both other correlations with protein-only scores | 74 | 4 |

Under the strongest checks, five people are always flagged and nine appear in at least one selection. Any two distinct selections exchange one person for another.

The first count is 10! × 9! and any eight of ten refractory people could be flagged. Every row in the table preserves the same three ROC curves and paired DeLong calculations **among the three columns on the joint sheet**. This preserves the discrepancies found in the earlier audit as well. Comparisons against a different workbook column can change.

## How to check the count

The [analysis](ovbinding.py) uses the [pinned score and clinical workbooks](OVSCORES.md). The joint and protein-only ranks are untied. Their squared rank distance is 46, equivalent to Spearman correlation 0.959649 rounded. Assigning people within outcome groups preserves marginal ranks, so preserving each remaining correlation amounts to preserving an integer dot product using doubled midranks for ties.

One calculation counts assignments separately within each group and matches complementary costs and dot products. A second searches both groups together and checks all three rank products directly using SciPy ranks. No patient identifiers or per-person predictions are exported.

## Formal scope

[OvBinding.lean](OvBinding.lean), checked with Lean 4.37.1 and Std, proves that any report computed from the outcome and score rows is unchanged under outcome-preserving reassignment. If two such assignments also agree on an auxiliary check yet flag a particular person differently, no decoder using those observations can always recover the correct individual decision. This applies even when the observer has the full joint score matrix.

Lean proves the implication. The numerical counts and existence of alternative links for this example are computational checks in Python. The result explains why reproducing an impressive cohort statistic cannot by itself repair a broken identity link.
