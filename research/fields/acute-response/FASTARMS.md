# How often can scoring reverse a radiotherapy comparison?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFASTARMS.md). Please use public evidence only.

**13 of 80 symptom comparisons could favour either schedule when one response step could count twice as much as another. Randomly dividing the same answers between groups gave an expected 12.5.** The reversals clustered around small differences. The largest reversible equal-step contrast occupied just 1.16% of the scale.

We applied the [ordinal scoring check](TBRANK.md) to a second breast cancer study. The FAST-Forward nodal sub-study randomly assigned radiotherapy schedules. We used the descriptive two-year data in [the Institute of Cancer Research copy of the report](https://repository.icr.ac.uk/bitstreams/2d5693ce-d8dc-42c2-94ed-7b0936cb76be/download#page=135), tables 23–26 on PDF pages 135–142. We used the captions in this copy because the surrounding prose uses different table numbers.

## What changes with scoring?

Each comparison covers one of 20 questions at 3, 6, 12 or 24 months. We used four severity counts per arm among those answering the item. The comparison with 27 Gy uses earlier concurrent controls. It overlaps with the 26 Gy comparison.

| Five fractions versus 40 Gy in 15 fractions | 26 Gy | 27 Gy |
|---|---:|---:|
| Comparisons | 80 | 80 |
| Direction depends on where severity is dichotomised | 46 | 47 |
| Either direction possible with at most twofold step differences | 13 | 16 |
| Same test with fourfold differences | 21 | 28 |
| Equal spacing and moderate-or-worse threshold point opposite ways | 11 | 12 |
| One fixed rule doubling only the first step reverses equal spacing | 9 | 9 |
| Expected twofold reversals under random division | 12.51 | 12.41 |

At 24 months, affected-side finger numbness was reported at any level by 35/125 on 40 Gy and 43/130 on 26 Gy. At the most severe level the counts were 5/125 and 1/130. Equal spacing puts 26 Gy slightly higher in mean severity. Doubling the last step puts it slightly lower. In contrast, arm or hand swelling at 24 months was less frequent on 26 Gy at all three cutoffs among respondents, so every increasing scale gives the same direction.

For each cutoff subtract the control proportion reaching it from the short-course proportion. The contrast in means is the sum of these differences times their respective step sizes. To minimise it give negative differences maximum weight and positive ones minimum weight. Reverse for the maximum. We require strictly opposite signs. The sensitivity rule can vary by comparison except in the fixed-rule row. These are descriptive directions, with no significance or clinical importance requirement.

## A control for small differences

Within each comparison we pooled the four counts, then sampled 30,000 splits without replacement with the observed response counts per arm. We summed the proportions of reversible splits. This estimates an expected count under exchangeability of observed answers. Repeated participants, missing forms and shared controls prevent interpreting these independent splits as a joint randomisation test. Individual trajectories cannot be reconstructed from these tables.

The [checker](fastarms.py) also adds each column's four counts and reported missing entries. Twelve of 400 item-by-arm columns including baseline differ from the header N. For example, the 27 Gy baseline arm/shoulder pain column on page 137 adds to 108 against 103 and repeats the adjacent control counts. We cannot determine the intended values. Dropping every post-baseline comparison with either column failing this check leaves **11/73** reversible against 11.43 expected for 26 Gy, and **14/77** against 11.94 for 27 Gy. No counts were repaired.

## What survives?

The [later five-year analysis](https://pubmed.ncbi.nlm.nih.gov/40379410/) used moderate or marked arm or hand swelling as its primary endpoint. It reported 11/107 on 40 Gy and 13/116 on 26 Gy, with a 90% interval for the difference of −6 to +8 percentage points. Changing the spacing while preserving the categories cannot change those counts. This audit gives no basis for reversing the primary conclusion. It shows why a system that ranks treatments by the direction of every small mean difference could give unstable advice.

The aggregate checker verifies the source hash, uses rational comparisons and checks all eight twofold step combinations. Simulation used NumPy 2.6.0 and seed 20270102. The [scoring identity](TbRank.lean) applies to integer gaps. The data extraction and simulation are separate empirical checks.
