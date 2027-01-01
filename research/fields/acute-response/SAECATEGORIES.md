# Were serious events in different categories concentrated in the same people?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSAECATEGORIES.md). Please use public evidence only.

**In 122 of 150 cancer trial records, either group could have the higher share of people with serious adverse events in two or more registry categories.** Every reported term count stays fixed, as does the number of people with any serious event.

We used the [same 2025–26 first-results cohort and exclusions](SAETERMS.md). For each safety group we divided by the number at risk. We grouped terms by the registry's [organ-system field](https://clinicaltrials.gov/policy/results-definitions), ignoring case and surrounding spaces. These categories include investigations and general disorders. They cannot establish injuries to separate organs, separate illnesses, simultaneity or treatment causation. The registry may use groups defined by treatment received.

## A control that fixes how many people had two terms

Suppose no person appears under more than two serious-event terms. This deliberately stringent assumption fails outright in 30 records. In the remaining 120, the number with two terms now equals the sum of all term counts minus the number with any. **Even with that number fixed, 88 of 120 comparisons still permit either ordering for two different categories.**

| Assumption | Either ordering | Strict ordering forced | Remaining cases allowing a tie | Incompatible |
|---|---:|---:|---:|---:|
| No additional cap | 122 | 7 | 21 | 0 |
| At most two categories per person | 115 | 13 | 20 | 2 |
| At most two terms per person | 88 | 13 | 19 | 30 |

A single category can contain many terms. That explains why the last two tests impose different restrictions. The first column includes comparisons that also permit a tie. We found no reason to assume either cap describes actual patients.

In [NCT05288166](https://clinicaltrials.gov/study/NCT05288166?tab=results), the two-term cap fixes the number of people with two terms at 67 versus 45, in groups of 460 each. But the number with terms in different categories can range from **0 to 67 versus 0 to 45**. All pairs can fit inside categories, or all can cross categories. In [LEAP-012](https://clinicaltrials.gov/study/NCT04246177?tab=results), the corresponding ranges are 3–113 of 237 and 0–32 of 241. Some cross-category overlap is unavoidable in the first group.

A histogram of terms per person would resolve the [previous question](SAETERMS.md). It can still leave this question open. A separate count of people in at least two categories would answer it without releasing individual records.

## How the bounds were checked

Let U be the number with any serious event. Within each category the number of distinct people lies between the largest term count and the smaller of U and the sum of its term counts. Every intermediate size is attainable by assigning term counts cyclically across that many people.

For a candidate H people with multiple categories, the checker starts at the category minima. The sum of category sizes must be at least U + H and at most U + (K − 1)H under category cap K. The H people can cover at most H slots in each category. The unavoidable excess beyond H must fit the U − H singletons. The category maxima, each clipped at H, must supply at least 2H slots. To attain the required sum, increase sizes up to H first, then above H if needed. This minimises singleton demand. The checker verifies both endpoints with the [cyclic construction](saeterms.py).

For the two-term cap, let E be the fixed number of pairs. To get H cross-category pairs, allocate E − H internal pairs. A category with T incidences and largest term count M can supply at most min(floor(T/2), T − M) internal pairs. With r incidences remaining, at most min(r,H) can feed cross-category pairs. Each successive internal pair reduces this capacity by zero, one or two, in nondecreasing order. Taking the cheapest reductions first maximises remaining capacity. At least 2H slots must survive. Pair opposite halves of the category-sorted slots with each category clipped to H. The same construction within each category keeps internal pairs from repeating a term.

The [Python checker](saecategories.py) constructs synthetic pairings at both extremes and checks every term count, affected union and cross-category count. It compares feasibility against exhaustive enumeration of 65,536 four-person four-term tables for each of five category partitions. These are mathematical possibilities under the reported margins, without assumptions about clinical compatibility between terms.

Two pulls agreed on the following SHA-256 pins for included IDs and category-specific numerical inputs.

* 2025 `6a7df81168d1987d15b2b90896bdba9a3762abd5e09371342864c428ed4a46d9`
* 2026 `74c89cf7fba48c25f219f354be55e69e584a65f9b02abc724e83353ece17412e`
