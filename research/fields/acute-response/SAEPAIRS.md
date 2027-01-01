# Would every pair of serious adverse events tell us who accumulated more?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSAEPAIRS.md). Please use public evidence only.

**In at least 88 of 150 cancer trial records we could reverse the group ranking while keeping every pair count identical between two synthetic reconstructions.** We asked which group had a larger fraction of all people at risk listed under two or more distinct serious adverse-event terms. A single illness can generate several terms, and the terms can occur months apart.

Both reconstructions reproduce the registry’s affected count for each term, the number affected by any serious event and the denominator in each group. They agree with each other on every within-group pair. **The pair counts are constructed.** Actual pair counts could rule out both reconstructions. This tests what information a reporting format can lose, without estimating any patient's experience or alleging a trial error.

## A bladder cancer example

In the [NIAGARA registry results](https://clinicaltrials.gov/study/NCT03732677?tab=results), 326/530 people in the durvalumab group and 287/526 in the comparison group had a serious event. Across terms the affected counts sum to 621 and 502. All six numbers stay fixed.

| Synthetic allocation | Durvalumab group with multiple terms | Comparison group with multiple terms | Difference |
|---|---:|---:|---:|
| A | 141/530 | 167/526 | −5.15 percentage points |
| B | 172/530 | 143/526 | +5.27 percentage points |

The [trial regimens](https://doi.org/10.1056/NEJMoa2408154) differed in postoperative exposure. The registry window depends on last dose, surgery and subsequent treatment. These raw fractions do not compare risk per unit time or establish a treatment effect.

## Where the information disappears

Give four people a shared term. For three other terms, assign one person none and three people a different pair each. Alternatively give three people one apiece and the fourth all three. Each varying term appears twice and each varying pair once. Everyone remains affected. The count with multiple terms moves from three to four.

[Lean](SaePairs.lean) checks the exact boundary for these summaries. If no one has more than three terms, the affected total, sum of term counts and sum of pair intersections determine how many people have multiple terms. With a cap of four, the remaining change in that number equals the change in how many have exactly four terms. Adding the sum of triple intersections resolves it. These are identities for count histograms. [The quartet proof](SwParity.lean) covers preservation of individual pairs.

## How widespread was the ambiguity?

We reused the [two pinned registry searches, exclusions and assumptions](SAETERMS.md). Among 150 eligible records first posting results in 2025 or 2026, 118 admitted both strict rankings from term counts and union alone. Restricting synthetic people to at most four terms left 100. The cap is a stress test, with no claim it held in the trials.

| First results posted | Eligible | Either ranking under cap | Also identical pairs | At least 2 percentage points each way |
|---|---:|---:|---:|---:|
| 2025 | 75 | 49 | 43 | 18 |
| 2026 | 75 | 51 | 45 | 17 |
| Total | 150 | 100 | 88 | 35 |

Of 100 records with at least 100 at risk per group, 73 had paired constructions and 33 cleared the two-point threshold. Six of all 150 cleared five points each way. These are descriptive sensitivity thresholds. Records can include subpopulations of other trials.

[The checker](saepairs.py) uses [the screened numerical inputs](saeterms.py), greedily reserves quartets from the four largest remaining columns, then distributes remaining incidences over singletons and people with multiple terms. It verifies both synthetic matrices directly, including every pair, and prints group sizes and low and high counts by registry ID. It runs with assertions enabled. Failure to find a construction for 12 of the 100 leaves those records unresolved. The cap forces a strict ranking in 40 other records and allows a tie without both rankings in ten.

For this question, simply publishing the number of people with at least two distinct serious-event terms in each group would be more informative than publishing thousands of pair counts.
