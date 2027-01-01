# What survives when every pair of breast cancer tests agrees just as often?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOPTIMAVOTE.md). Please use public evidence only.

Our earlier [three-test bounds](OPTIMATHREE.md) survive a stronger check. We constructed synthetic populations at both extremes, **103 and 108 tumours with conflicting calls among the first three tests**, that also match all ten rounded risk kappas and the five-test agreement counts. Each has 143 tumours with conflicting calls among all five. The published tables can coexist under this interpretation.

We checked [OPTIMA prelim](https://pmc.ncbi.nlm.nih.gov/articles/PMC5939629/) Tables 3–5 using the high versus low/intermediate split, ordinary pairwise-complete Cohen kappa rounded to two places, 26 uniformly high and 93 uniformly low panels. We allowed 236 to 247 complete risk panels given 236 complete all-test results and four and seven missing results for the two additional subtype tests. We did not impose confidence intervals, continuous scores, finer categories or outcome tables.

## What a pairwise audit misses

Consider a hypothetical majority vote among Oncotype DX, Prosigna and MammaPrint. Add IHC4 and IHC4-AQUA and vote again. Within the two synthetic populations below, **all ten pair tables are exactly identical**, including missing calls. Every incomplete five-test pattern has the same frequency. The 240 complete panels give these results.

| Three votes → five votes | Population A | Population B |
|---|---:|---:|
| Low → low | 159 | 157 |
| Low → high | 8 | 6 |
| High → low | 13 | 15 |
| High → high | 60 | 62 |

Both finish with 68 high votes and 21 switches. The direction counts differ. Even exact pairwise data and the reported agreement summaries leave that distinction unresolved. These examples establish possibility, without claiming the largest possible difference. Voting is a thought experiment. The trial did not allocate chemotherapy by majority vote.

## Why the total stayed fixed

For complete panels let F count switches, D count disagreements between the two added tests, and A count 3–2 splits. Let T count added-test calls belonging to a group of two matching calls and S count added-test calls that stand alone. Count calls for T and S, panels for F, D and A.

**2F + D + T = 2A + S.**

In a 3–2 split the vote changes exactly when both added tests join the majority. If they split, D and T each contribute one. If both join the minority, T contributes two. In a 4–1 split D equals S. Unanimous panels contribute nothing.

The [Lean proof](OptimaVote.lean) checks all binary panels and proves the sum identity over arbitrary lists with Lean 4.37.1. Holding incomplete patterns fixed lets us subtract their contributions from Table 5 to recover complete-panel A, T and S. The fixed pair table supplies D after the same subtraction. Published rounded kappas alone do not supply these inputs.

The [Python checker](optimavote.py) verifies the three synthetic frequency tables directly with integer and rational arithmetic. OR-Tools and SciPy found the examples. No solver is required to check them. Lean proves the counting identity only.
