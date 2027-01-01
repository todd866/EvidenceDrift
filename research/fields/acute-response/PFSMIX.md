# How did one prostate cohort become a three-study survival benefit?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPFSMIX.md). Please use public evidence only.

**One observational cohort supplies 95.3% of the reconstructed weight** in the progression-free survival (PFS) result in [Shokr et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12570484/#Tab3). The original investigators found a crude association. They also reported that statin use was no longer statistically significant in their multivariable analysis. The later review pooled counts that do not carry that adjustment forward.

## Follow the weight

| Table 3 inputs, statin first | Counts as printed | Weight |
|---|---:|---:|
| [Soto, prostate cancer](https://pubmed.ncbi.nlm.nih.gov/18722651/) | 147/220 vs 426/748 | 95.27% |
| [El-Hamamsy, brain metastases](https://pmc.ncbi.nlm.nih.gov/articles/PMC7838650/) | 3/15 vs 1/15 | 1.66% |
| [Sharifian, head and neck cancer](https://www.virascience.com/en/paper/the-role-of-lovastatin-in-curative-chemoradiotherapy-for-patients-with-head-and-neck-cancer-a-randomized-trial/) | 3/18 vs 3/17 | 3.07% |

| Reconstruction | Odds ratio for remaining progression-free (95% CI) | Two-sided p |
|---|---:|---:|
| All three | 1.520 (1.117–2.069) | 0.0077 |
| Prostate cohort alone | 1.522 (1.110–2.087) | 0.0091 |
| Two randomised rows alone | 1.484 (0.360–6.119) | 0.585 |
| Excluding the disputed brain-metastasis row | 1.499 (1.099–2.045) | 0.0107 |

The [checker](pfsmix.py) reconstructs the review's 1.52 (1.12–2.07) using inverse-variance log odds ratios and DerSimonian–Laird pooling. Q = 0.763 on two degrees of freedom gives zero estimated between-study variance. With two small, imprecise rows, that tells us little about clinical comparability. Dropping the prostate cohort mostly changes precision. The remaining point estimate is similar and compatible with a wide range of effects.

## What did the cohort actually measure?

[Soto et al.](https://doi.org/10.1016/j.urology.2008.02.055) included biochemical failure, clinical failure, initiation of androgen deprivation and death in the endpoint. A clinical decision to start another treatment could therefore end progression-free time. In the brain-metastasis study, the definition mentions loss to follow-up and the review uses [attendance counts](BRAINVISIT.md). The printed rows alone do not establish a common event definition or a common time horizon.

The prostate paper's abstract reports five-year PFS of 70% versus 59%, with p = 0.03 for the unadjusted comparison. None of its three risk strata had a statistically significant statin association. The multivariable p value for statin use was 0.48. The review's counts yield 66.82% versus 56.95%. The abstract does not establish how those counts were derived. Crude fractions and survival estimates with censoring can differ legitimately. Neither the adjusted p value nor the unadjusted odds ratio supplies an adjusted five-year treatment effect.

## Exactly what disappears when the table is flattened?

Keep the four prostate counts fixed. Give the statin group 143 people in stratum A and 77 in B. Give the comparison group 286 in A and 462 in B. Even with those extra totals fixed, the direction within both strata can change.

| Synthetic completion | A, statin vs comparison | B, statin vs comparison | Difference standardised to the same mix |
|---|---|---|---:|
| Higher in both | 108/143 vs 204/286 | 39/77 vs 222/462 | +3.13 pp |
| Equal in both | 114/143 vs 228/286 | 33/77 vs 198/462 | 0 pp |
| Lower in both | 120/143 vs 252/286 | 27/77 vs 174/462 | −3.13 pp |

Every row collapses to **147/220 versus 426/748**, an apparent advantage of 9.87 percentage points. Standardisation uses the combined shares 324/968 and 644/968. We chose these strata to exhibit the ambiguity. They are not recovered risk groups, causal effects or bounds on the actual adjusted estimate.

[Lean 4.37.1](PfsMix.lean) checks an integer family of 13 such completions. For each step k, the two conditional differences are −2k/286 and −2k/462. In particular, for positive k any common positive weighting gives a negative contrast while the aggregate remains positive.

The review acknowledges residual confounding. The specific problem for reuse is that its significant PFS estimate retains almost exclusively the crude association from a cohort whose own adjusted analysis raised doubts. A clinical evidence system should preserve that analysis alongside the pooled result, including the timing and definition of progression. The [overall survival analysis](RTORDER.md) is a separate endpoint.
