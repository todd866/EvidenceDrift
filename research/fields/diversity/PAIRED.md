# How much of an old coastal contrast must survive recent mixing?

> **Working note · open for review.** AI-assisted sensitivity analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Shared%20habitat%20map). These are bounds on hypothetical ancestry shares. No coastal ancestry has been measured.

A predominantly coastal history fits these models for a simple reason. Give every ancestral branch a 90% coastal share and every later sample has that share. Giving every branch 10% works equally well. **The models alone give no preference between those histories.**

A sharper question is whether a strong *difference* between two groups could disappear. The [first analysis](ROUTES.md) optimized a separate habitat map for each sampling date. Here I hold the map fixed and ask what the same history implies for descendants.

## One map, two sampling dates

At 100,000 years ago assign each model branch a probability of living on the coast. Trace a lineage from each of the branches labelled Nama and Gumuz in the [published models](https://github.com/apragsdale/african-structure-paper/tree/1abc7eebce673f26d9dd80c3a0c34399677fedf4/demes_models). Call these starting branches A and B. The [original study](https://doi.org/10.1038/s41586-023-06055-y) estimated demographic histories. I added the habitat question.

Suppose lineages sampled 5,000 years ago on A and B would trace at least 80% and at most 20% respectively to coastal habitat at 100,000 years. These are illustrative thresholds. No ancient genomes or observations of residence enter the calculation. Now trace lineages from the same model branches **today**, using the same map at 100,000 years.

| History | Smallest present difference | Largest present difference |
|---|---:|---:|
| Main continuous migration fit | 34.8 points | 38.5 points |
| Main merger fit | 35.6 points | 44.6 points |
| Extremes across 19 feasible fits | 33.5 points | 53.8 points |

One of twenty fits with exchange between early stems excludes the premise. Requiring that same 80/20 contrast for samples at 5, 20, 40, 60 and 80 thousand years simultaneously leaves the same endpoints to three decimals in each feasible fit. The fits share data and assumptions. The table gives model limits, without sampling confidence intervals.

The result depends on how strongly we separate habitats. With 60/40 at 5,000 years the minimum present difference across fits falls to 8.4 points. And imposing 80/20 requires some ancient branches to be concentrated in one habitat. Requiring every branch to have at least 5% in each habitat leaves 11 feasible fits. A 10% minimum leaves none. Requiring each branch to occupy just one habitat leaves 12. Different assignments across fits are allowed.

## Families can take different routes

Imagine a landing shared by fishing and hunting households. Some families send more descendants along the shore, others into the interior. Here are two ways that could matter.

**Different routes out of the same ancient branch.** Let the coastal share of a branch 100,000 years ago depend freely on which branch the lineage passes through at 5,000 years. Hold that conditional share common to descendants in both present samples. All twenty fits now permit 80/20, but the smallest remaining present difference is still **26.4 points**. For the main continuous and merger fits the minima are 28.6 and 28.3 points.

**Different descendants within the same intermediate branch.** Now allow the families represented in each present sample to differ from the 5,000-year reference share in A or B by up to a common allowance. Keep other intermediate branches free to take any share common to both present samples. Erasing the present difference requires an allowance of at least **17.4 to 23.2 percentage points**, depending on the fit. These are best cases for erasure. The deviations may be coordinated in opposite directions and need not conserve averages across the two samples. This is a sensitivity bound, with no estimate of actual family sorting.

Here a surviving difference is a difference in **modelled ancestry from an assigned habitat**. We have no genetic marker for a shoreline. Even a large difference in these shares could be invisible in observed genomes. Nor do shore access, political membership, fighting exposure or swimming ability follow from a branch label. A useful archaeological comparison would distinguish families with sustained access to particular landing sites from visiting crews, then ask how representative the recovered burials are of each.

## Checks and reproduction

For each starting date the [script](paired.py) computes distributions over branches at 100,000 years using the [transition calculation](routes.py). A linear program minimizes and maximizes the present difference subject to the earlier thresholds. It checks dual bounds and independently enumerates feasible vertices for the five-thousand-year comparison. Restricting every weight to [m,1−m] changes the earlier balanced ceiling s to m + (1−2m)s.

For the conditional analysis, the program checks that multiplying the two successive transition matrices reproduces the direct calculation, including events exactly at the intermediate date. Under unrestricted route differences, let p and q be the fractions of each present sample passing through one intermediate branch. Its contribution is (p−q) times that branch's share. The minimum uses the smallest allowed share when p exceeds q and the largest otherwise. Allowing descendants to differ by e can reduce that term by at most (p+q)e. [Lean](Paired.lean) checks the positive-weight inequality in integer units. The script clips shares at zero and one and checks the resulting threshold against a second linear program for all 100 combinations of fit and intermediate date.

[Output](paired.txt) reports percentages or percentage points. The five hidden columns limit the spread of conditional shares to 0, 25, 50, 75 or 100 points. The sixth gives the allowance for erasure under descendant sorting. Ages other than 5,000 in this sensitivity check are separate scenarios. Inputs are pinned by the [manifest](stem-inputs.tsv).

```sh
OPENBLAS_NUM_THREADS=1 uv run --python 3.13 --with-requirements stem-requirements.txt python paired.py > paired.tmp
diff -u paired.txt paired.tmp
lean +leanprover/lean4:v4.36.0 Paired.lean
```
