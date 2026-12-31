# How many components did the trials isolate?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcbt.md). Please use public evidence only.

In the [depression CBT data](https://rdrr.io/cran/metadat/man/dat.lopez2019.html), three of 76 studies directly compared packages differing in just one coded content component at the same delivery type. All three compared the same change, adding cognitive techniques to face-to-face behavioural activation. None isolated behavioural activation itself by this criterion. Other differences such as treatment intensity can remain.

The [review](https://doi.org/10.1017/S003329171900120X) covered 91 studies and explicitly discussed imprecision. We analysed the 76 study labels available for the symptom outcome. This audit asks what the design could establish even with perfectly known contrast means. It estimates no treatment effects.

## What changes when components can interact?

For each of 101 CBT arms, switch one of eleven binary content codes while preserving delivery. This gives 1,111 questions, or 616 after counting each of 56 distinct starting packages once per switch. Reverse directions count separately. Some imagined therapies may be infeasible.

| Assumptions | Rank / columns | Arm questions supported | Distinct questions supported | Behavioural activation out of 101 |
|---|---:|---:|---:|---:|
| Additive content effects | 17/17 | 1,111 | 616 | 101 |
| Allow all content pairs to interact | 46/72 | 497 | 240 | 58 |
| Also allow delivery-specific main content effects | 57/94 | 241 | 90 | 33 |
| Separate effect per observed package | 57/60 | 206 | 72 | 31 |
| Direct within-study evidence only | — | 14 | 2 | 0 |

The 14 matches count every starting arm for which the comparison exists somewhere in the data. They trace to three actual arm pairs. The intermediate models are our sensitivity analyses. Neither additivity nor the richer alternatives are validated by counting estimable contrasts.

With unrestricted packages, **77 of 206** supported questions survive every single-study deletion, including 17 of 31 for behavioural activation. Removing any one of 21 studies loses at least one question, with a maximum loss of 22. The question list stays fixed even if a package disappears. Including group delivery and tailoring in package identity leaves 147 supported, 56 robust, and three direct pairs spanning two distinct undirected comparisons. The distinct count becomes 78 supported out of 748, including four direct directions.

## How to check the inference

The [plan](cbt_plan.md) preceded scoring. Study deletion was exploratory. The [checker](cbt.py) pins the source bytes and uses 96 within-study differences from 172 arms, with usual care as reference for the linear models. Exact rational row reduction tests whether each contrast is fixed by those differences. The [certificate procedure](design.py) cross-checks the first example of each observed answer per linear model.

[Lean](ComponentPath.lean) proves that agreement on every edge difference forces agreement on a target difference exactly when a path exists. Otherwise shifting a whole connected component leaves every observed difference unchanged. An unobserved target has no path. This theorem assumes one effect per node. Applying it across trials assumes comparable packages, populations and controls. It cannot establish those assumptions, validate coding or guarantee precision.

The practical audit question is whether a proposed recommendation depends on a component effect staying constant when the rest of therapy changes. Collecting the missing comparison in that context tests the assumption directly.
