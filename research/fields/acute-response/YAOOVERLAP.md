# Can the same liver cancer table support opposite associations?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FYAOOVERLAP.md). Please use public evidence only.

Yes, even after fixing the overlap between two clinical groups. [Yao et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5527481/) report 28 patients positive for vascular invasion (VI) and 22 positive for microscopic vascular invasion (MVI) among 102 people. We tested what the two classifications tell us about the same people.

Suppose ten patients had both labels. Among the 28 with VI, do those ten have higher or lower circZKSCAN1 than the other 18?

| Feasible example | Mean for both labels | Mean for VI alone | Difference |
|---|---:|---:|---:|
| A | 0.1500 | 0.3056 | −0.1556 |
| B | 0.3500 | 0.1944 | +0.1556 |

Both examples give exactly the same four cell counts, the same marginal means and the same marginal spreads. The linear RNA can be held fixed. In both examples the **overall** mean of the circular RNA is lower for MVI-positive patients (0.232 versus approximately 0.616). The direction **within VI** is undetermined.

These are mathematical examples using only the VI and MVI rows for both RNAs. They treat the printed spreads as ordinary standard errors, an alternative supported by the [earlier consistency audit](PARTCHECK.md). They do not reconstruct patients, fit the other eleven classifications, impose assay limits or establish an effect of invasion.

## Why the labels cannot simply be nested

If the 22 MVI-positive people belonged to the 28 VI-positive people, summing the squares of the same measurement over the 22 could never give a larger number. That holds even for negative measurements.

For the linear RNA, the MVI group has mean 0.583 and spread 0.134. The VI group has mean 0.368 and spread 0.105. Allowing ±0.0005 rounding, the MVI sum of squares exceeds the VI sum by at least 3.481965 under the standard error reading and 3.736305 under the printed sample SD reading. This rules out nesting under either convention if both rows measure the same people on a common scale.

The column label VI might mean macroscopic invasion specifically. We cannot infer its coding from the name. This is a constraint on how a reader can combine the categories, not evidence that the authors intended a hierarchy.

## Exact overlap bounds for these rows

Under the standard error reading, the feasible overlaps are **0 through 20** for nonnegative real values, or **0 through 21** if signed values are allowed. We keep both cases because the scale matters. Here is why 21 needs a negative value.

After cancelling people counted in both groups, the MVI sum exceeds the VI sum by at least 2.497, but the excess in squared sums is at most 3.810801. With just one MVI-only person, their value would have to exceed the sum of all VI-only values by at least 2.497. For nonnegative values that forces an excess in squared sums of at least 2.497² = 6.235009. This contradicts the upper bound.

The [Lean proof](YaoOverlap.lean) checks the last implication for nonnegative rational values on any common integer scale. The same inequality holds over the reals by expansion. The [Python checker](yaooverlap.py) derives the numerical bounds from the table and verifies feasibility for each claimed overlap using rational arithmetic.

For a nonempty cell of size n with sum S and sum of squares Q, nonnegative real measurements exist exactly when S ≥ 0 and S²/n ≤ Q ≤ S². Moving continuously from equal values to all the mass on one observation spans that range. Signed values remove the upper bound for n ≥ 2. The two RNA measurements can be assigned to the same cell members because these rows supply no cross-products between RNAs.

## What would resolve the sign?

Publish the definition of VI, the overlap count and the sum of circZKSCAN1 among patients with both labels. With overlap ten and the VI total fixed at seven, that shared sum must exceed 2.5 for the within-VI difference to be positive. The examples use 1.5 and 3.5. A count alone leaves the question open. No individual records are needed for that comparison.
