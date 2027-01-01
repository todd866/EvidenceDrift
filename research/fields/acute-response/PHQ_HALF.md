# Can a depression trial tell us which half did better?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPHQ_HALF.md). Please use public evidence only.

In **66 of 69 compatible comparisons**, the published arm summaries permit a subgroup half the size of each arm to favour either treatment. In three comparisons the overall difference is large enough relative to the spread to fix the direction. This is a test of what survives in an evidence database. It does not estimate how often treatment effects reverse in patients.

## Which comparisons?

We used [Metapsy depression psychotherapy versus control, release 24.0.2](https://github.com/metapsy-project/data-depression-psyctr/tree/24.0.2) ([database DOI](https://doi.org/10.5281/zenodo.7254845), ODC-By). Of 900 comparison rows, 95 used the PHQ-9. We took all 89 marked as post-treatment means and SDs, covering 82 study labels. We used no participant data.

We asked whether the entries could describe ordinary unweighted samples of [integer scores between 0 and 27](https://doi.org/10.1046/j.1525-1497.2001.016009606.x). We allow rounding by half a last displayed digit, treating whole numbers as tenths because trailing zeroes may disappear in CSV. This is an assumption. Twenty comparisons fail a necessary arithmetic test in at least one arm. Adjusted estimates, imputation, denominators or precision could explain this. We did not classify those studies as erroneous.

The 69 compatible comparisons cover 64 study labels. The 66 half-arm examples cover 61 labels. Rows may share controls. The unit here is a comparison, not an independent trial. If every summary is instead required to be accurate to at least two decimal places, 51 comparisons remain compatible and 48 permit both directions.

## How much room is there?

For each comparison we construct two integer score distributions, one per arm. We keep them fixed and vary which scores belong to an unspecified subgroup of the stated size in each arm, rounding its size down. We compare mean post-treatment symptoms. Lower is better.

| Fraction per arm | Witnesses for both directions | Examples reaching at least two points each way | Direction fixed by a variance bound |
|---|---:|---:|---:|
| 25% | 69 | 68 | 0 |
| 50% | 66 | 64 | 3 |
| 75% | 59 | 45 | 9 |
| 90% | 36 | 5 | 22 |

Every row uses the same 69 comparisons. The two-point column describes the constructed examples, without assigning clinical significance. The variance bound is sufficient only, so the first and last columns need not sum to 69. Fractions are separate exercises. No shared ordering or consistent subgroup across fractions or trials is assumed.

## How much association is needed?

Assigning the lowest scores in one arm and highest in the other is deliberately extreme. For the half-arm examples we also enumerated attainable subgroup score totals with a limit on the absolute Pearson correlation between membership and final score in each arm. Both allocations must satisfy the limit.

| Maximum absolute correlation | Comparisons with both signs demonstrated |
|---|---:|
| 0.10 | 7 |
| 0.20 | 26 |
| 0.30 | 40 |
| 0.50 | 55 |
| 1.00 | 66 |

These are lower bounds using one synthetic histogram pair per comparison. Membership can relate to outcomes differently in the two arms. No evidence here establishes that any particular baseline characteristic produces those associations. The scores are observable outcomes, not individual treatment effects.

## Checks

For n integer scores with sum U and sum of squares V, the sample variance is (nV − U²)/(n(n−1)). U and V have the same parity. [Python](phq_half.py) enumerates rounded moment candidates, constructs bounded integer scores and checks the resulting moments. For the correlation screen it enumerates possible sums T of k scores by dynamic programming. Squared correlation is (nT − kU)² / [k(n−k)(nV − U²)]. The independent [subset variance bound](COUNT_BOUND.md) applies to real scores as well.

[Lean 4.36.0](PHQHalf.lean) checks score limits, counts, rounded moment inequalities and opposite strict contrasts using the 66 generated half-arm witnesses. The script emits GeneratedPHQ.lean (SHA-256 `57aaaa7f118b86c7cebafd36151bea0785f43245213d79303cb7a24890d7cb5f`). Kernel checks cover those constructions. Selection, other fractions, correlation restrictions and exclusions are Python calculations. The correlation routine also agreed with brute force in 20 small checks. No human review recorded.

To answer a real subgroup question, define membership before treatment and retain its link to outcome, arm and missingness. The [FDA age analysis](AGE_MARGINS.md) illustrates what becomes possible when that information is available in a different evidence base.
