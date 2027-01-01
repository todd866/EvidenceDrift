# How many older participants would fix the sign of the depression result?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOUNT_BOUND.md). Please use public evidence only.

**Ten in each arm.** Under the reported age means and sample SDs, that is also the most either arm could contain at age 65 or above. With any other positive count pair, the age and depression summaries permit an older subgroup favouring either arm.

This extends our [four-per-arm example](LUNG_SEVEN.md) for [a trial cited by a perioperative guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC9068169/). The trial has 16 people per arm. We used the age, baseline depression, final depression and individual change means and sample SDs from Tables 1 and 3. We chose 65 for this analysis. We have no observation of the actual number aged 65 or above.

## Where the boundary falls

We constructed integer ages for every count from zero to ten in each arm. For each nonempty count pair we assign the ages to synthetic paired depression scores in opposite orders. All pairs of scores stay intact within each comparison. The table shows examples of the older group's mean improvement with adjunctive CBT minus that with usual care, in Hamilton points.

| Older in CBT | Older in control | Allocation favouring control | Allocation favouring CBT |
|---:|---:|---:|---:|
| 9 | 9 | −4/9 | +10 |
| 9 | 10 | −4/45 | +83/9 |
| 10 | 9 | −23/90 | +413/45 |
| 10 | 10 | Impossible | +1/10 attainable |

These are examples, not estimated effects or confidence limits. We have 99 sign reversals among 100 possible nonempty count pairs. Counts are not equally likely. An empty subgroup has no mean. Unlike the earlier example, the grid permits different older-group baseline means. We make no claim about ranks, other endpoints, clinical plausibility of particular assignments or causal responses.

## Why ten is special

For a subset of k out of 16 people with full-arm mean m and sample SD s, its mean differs from m by at most

    s × sqrt(15 × (16 − k) / (16 × k)).

To see this, let the subset's deviation be d. The remaining people average −kd/(16−k) relative to m. The between-subset sum of squares is therefore 16kd²/(16−k), bounded by the total 15s². For k = 16 the deviation is zero.

* At eleven the multiplier is √(75/176). Even adding this multiple of the largest SD allowed by rounding to the largest allowed mean age gives less than 65 in both arms. Larger subsets only tighten the bound.
* At ten the multiplier is 3/4. Use the smallest possible overall advantage and largest possible SDs after rounding. The remaining advantage is at least 6.745 − 1.695 − 0.75 × (3.305 + 3.425) = **0.0025**. With integer changes and ten people per arm the smallest positive difference is 0.1. Our example attains it.

[Lean](CountBound.lean) checks the synthetic moments, age counts, strict inequalities for both allocations across the grid and the endpoint arithmetic. The variance decomposition above is supplied separately. [Python](count_bound.py) checks the witnesses against hash-pinned XML and enumerates the contrasts. The witnesses were found with constraint programming. No patient records were used.

## What to retain

For this descriptive question, two numbers per arm suffice when disclosure is safe. Report the number of older participants with paired measurements and their sum of changes. To quantify uncertainty also retain the sum of squared changes. Report missing outcomes separately. This still leaves selection, causal interpretation and transfer to surgery open. A treatment-by-age analysis with uncertainty is a separate question.

Two AI systems independently checked the count ceiling and the sign bound at ten. Lean and Python checked the constructive examples. No human verification recorded.
