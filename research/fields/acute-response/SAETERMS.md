# Which group had more people with multiple serious adverse-event terms?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSAETERMS.md). Please use public evidence only.

**118 of 150 eligible cancer trial records allowed either group to have the higher proportion.** We held fixed every term's affected count, the total number of people affected by any serious event and each group's denominator. In 21 records those counts forced a strict ordering. In 11 a tie was possible without both strict orderings being possible.

This extends the [breast radiotherapy overlap check](FASTVERSION.md). Here we also know how many people had at least one serious event. We count people listed under two or more distinct serious adverse-event terms. One illness can generate several terms. Repeated episodes under one term count once. This is a question about co-occurrence anywhere in the reporting window, without any inference of simultaneity, causation or comparative safety.

## Two examples

In [NCT05288166](https://clinicaltrials.gov/study/NCT05288166?tab=results), a prostate cancer trial, the registry groups labelled abemaciclib and placebo each had 460 people at risk. The any-serious-event counts were 145 versus 68. The sum of person counts across terms was 212 versus 113. Even assuming nobody contributed more than four terms, **23–67 versus 15–45** could have had multiple terms. Either group can rank higher on that question. The difference in the any-event counts is fixed throughout.

In [LEAP-012](https://clinicaltrials.gov/study/NCT04246177?tab=results), a liver cancer trial, the analogous four-term ranges are 38–113 of 237 versus 11–32 of 241. Even the first group's minimum proportion exceeds the second group's maximum. Without the cap the lower bounds drop to one in both groups. The cap is a sensitivity assumption. The registry does not establish it.

## How much depends on allowing many terms per person?

| Maximum terms per person | Either ordering | Strict order forced | Tie possible only or with one direction | Incompatible |
|---|---:|---:|---:|---:|
| No added cap | 118 | 21 | 11 | 0 |
| 6 | 111 | 27 | 12 | 0 |
| 4 | 100 | 40 | 10 | 0 |
| 3 | 81 | 55 | 12 | 2 |
| 2 | 0 | 110 | 10 | 30 |

Restricting to the 100 records with at least 100 people at risk in each group leaves 89 permitting either direction without a cap and 77 with a four-term cap. Larger samples alone cannot recover a linkage that the table omits. Case mix differs across these subsets.

## What would settle it?

Publish one additional count per group, the number of distinct people with at least two terms. A histogram of distinct terms per person answers the same question for every threshold without releasing individual records. To study particular combinations, timing or recurrent events would require more information.

Let U be people with any term, S the sum of affected counts across terms and H those with at least two. The excess S − U is at least H and at most (K − 1)H under cap K. At K = 2 this pins down H exactly. The [Lean proof](SaeTerms.lean) covers this excess inequality and the two-term case.

For any proposed H, each term with count c requires at least max(c − H, 0) people outside the multiple-term group. The sum of those requirements cannot exceed U − H. Together with 0 ≤ H ≤ U and the excess inequalities this suffices. Reserve the required singletons, then assign unused incidences to the remaining singleton slots. Spread each term's remaining incidences cyclically over H people, continuing where the preceding term stopped. No term visits anyone twice, and loads differ by at most one. This proves attainability for binary membership tables. It does not impose clinical constraints on combinations of diagnoses.

The [checker](saeterms.py) verifies the endpoints constructively and compares all feasible counts against all 65,536 four-person four-term binary matrices under caps two through four. Group proportions are compared by integer cross-products.

## Registry scope

We queried the [ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/api) on 2 January 2027 Perth time with condition search cancer, phase including phase 3, randomised allocation and first results posting in 2025 or 2026. This is a search-defined sample using current records. The years describe posting, not trial conduct. Of 172 and 134 hits respectively, 75 qualified each year. Either direction was possible in 57 and 61 respectively.

Sequential exclusions across both years were 16 without a parallel design, 68 without two registered arms, 40 without two adverse-event groups, 18 without serious terms, one incomplete term, five repeated labels after trimming and case folding, one invalid group denominator and seven with inconsistent or missing term denominators or counts. We use participants affected, not event totals, following the [registry definitions](https://clinicaltrials.gov/policy/results-definitions). We assume each group's term rows describe the same at-risk population and exhaust its reported serious-event union. Equal denominators cannot prove that. Safety groups may reflect treatment received. The analysis does not audit all supplementary publications or allege misreporting.

Two pulls agreed on the following SHA-256 digests of study IDs mapped to exclusions or the numerical inputs. The live database can change.

* 2025 `a83d12652ccd92771065536b90aa54a75d8981d7468bf365002e0c9c63ab680e`
* 2026 `b695ecea852c08941dcac27ea3b7c177a93808ea874cf6f0dd1652915a696da6`
