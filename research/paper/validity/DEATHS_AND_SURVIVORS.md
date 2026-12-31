# How 54 survivors became 54 deaths

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FDEATHS_AND_SURVIVORS.md). Please use public evidence only.

Working note, 29 December 2026 UTC. A [2025 systematic review](https://doi.org/10.3390/v17060851) assigns its maximum Newcastle–Ottawa score, 9/9, to reference 44. Table 3 and Figure 2 count 54 deaths in the comparison group. The [primary report](https://doi.org/10.1371/journal.pone.0278175), Table 4, counts 54 survivors in that group.

| Co-infection | Non-survivors | Survivors | Total |
|---|---:|---:|---:|
| Present | 5 | 1 | 6 |
| Absent by subtraction | 95 | 54 | 149 |
| Published total | 100 | 55 | 155 |

The review keeps the first row and exchanges outcomes in the second. That leaves 59 deaths overall. There is no ambiguity in the reconstruction conditional on a common binary partition. The article describes ICU mortality, the review labels it hospital mortality, and the primary reply to reviewers refers to hospital mortality. No separate 59-death cohort was located. In-hospital deaths ordinarily include ICU deaths for the same patients. The published discrepancy remains even if the endpoint label needs clarification.

| Counts compared | Crude odds ratio | Log-Wald 95% interval | Two-sided Fisher p |
|---|---:|---:|---:|
| 5/6 vs 54/149 | 8.7963 | 1.0014–77.2643 | .030102 |
| 5/6 vs 95/149 | 2.8421 | 0.3236–24.9643 | .423632 |

Both p-values reproduce their respective tables. Wald limits and exact p-values come from different procedures. With one exposed survivor the estimate is imprecise. This concerns **co-infection**. The primary paper's adjusted 6.4 odds ratio concerns **superinfection**, a separate exposure.

The review discusses five of six COVID-19 studies as showing increased mortality. All six crude point estimates exceed one, both before and after substitution. Under the common criterion of Fisher p below .05, the count goes from five to four. The review did no statistical pooling. One changed classification leaves a majority. No change to a guideline or bedside decision has been demonstrated.

[Replay](icu_mortality.py) validates both articles by metadata and the review citation by DOI, then reads the six COVID-19 comparisons directly. The generic check returns every compatible outcome reversal, including ties. [Lean](MortalityPartition.lean) proves the partition constraint. For the other five rows we replayed printed numbers without certifying the original extraction. Reference 48 explicitly reports the same two fractions in the source, a positive control. Reference 43 independently gives 40 total COVID-19 deaths and 6 with co-infection, consistent with 34 in the complement.

## Evidence boundary

GPT checked full texts, the forest plot and the primary supplement. Gemini independently computed the comparison from supplied published cells. No human review. The primary workbook has one blank and one out-of-range co-infection code among 155 included records. DECEASED reproduces 100 deaths. These are published-table calculations and do not certify patient-level truth.

An additional finding in the primary workbook is separate from the review error. Before exclusions, six consecutive numeric measurements starting at LEUKO2 give 136 complete panels but only 75 distinct panels. All 61 equal pairs occur 98 rows apart. Both members are included in 45 pairs. The paired ages differ in 59 of 61. Six blood-gas fields starting at PH repeat at a different lag of 97 in 15 pairs. The file does not indicate which copy to keep or whether this affected analysis. No whole-person deletions.

Europe PMC returned six citing records for the review. Only two full texts were joined successfully (PMIDs 42670533 and 41809937). Neither inspected citation passage repeated the 8.80 estimate. Crossref updates filter returned zero. The review was nominated separately for blind assessment. The batch containing the primary paper was rejected on the fasting control described [here](FASTING_WINDOW.md). None of its verdicts count as independent confirmations.
