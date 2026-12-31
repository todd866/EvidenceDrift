# What did the seven inconclusive disability results rule out?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSDS_WIDTH.md). Please use public evidence only.

**All seven point estimates favoured the drug on disability. All seven reported 95% intervals included both zero and a benefit of half a point per domain.** These are the seven comparisons where the depression symptom test crossed .05 and the disability test did not in our [registry audit](SDS_CLAIM.md). The direction matters when interpreting that earlier count.

## How large a difference could the trials resolve?

Positive values below mean greater improvement with drug than placebo. The Sheehan Disability Scale covers work or school, social life and home responsibilities. We keep each registry's units and show a sensitivity check on a common scale.

| Comparison | Reported unit | Benefit (95% interval) | Upper limit per domain |
|---|---|---:|---:|
| [Aripiprazole](https://clinicaltrials.gov/study/NCT00105196?tab=results) | Mean | 0.42 (−0.04 to 0.88) | 0.88 |
| [Levomilnacipran ER 40 mg](https://clinicaltrials.gov/study/NCT00969709?tab=results) | Total | 1.41 (−0.60 to 3.42) | 1.14 |
| [Vortioxetine 20 mg](https://clinicaltrials.gov/study/NCT01153009?tab=results) | Total | 0.88 (−1.29 to 3.05) | 1.02 |
| [Duloxetine 60 mg](https://clinicaltrials.gov/study/NCT01153009?tab=results) | Total | 1.99 (−0.22 to 4.19) | 1.40 |
| [Cariprazine 2–4.5 mg](https://clinicaltrials.gov/study/NCT01469377?tab=results) | Total | 1.40 (0.0 to 2.8) | 0.93 |
| [Brexpiprazole, Delphinus](https://clinicaltrials.gov/study/NCT01727726?tab=results) | Mean | 0.23 (−0.07 to 0.52) | 0.52 |
| [Brexpiprazole, fixed dose](https://clinicaltrials.gov/study/NCT02196506?tab=results) | Mean | 0.22 (−0.23 to 0.66) | 0.66 |

Dividing totals by three puts them on a 0–10 scale. A mean may omit an inapplicable work item. It cannot establish improvement at work. We use the aripiprazole outcome title “Mean Score” despite a description mentioning the 0–30 total range. Treating it as a total would reduce the half-point count to six. See the [pooled brexpiprazole source](https://pmc.ncbi.nlm.nih.gov/articles/PMC6403084/) and [comparator check](SDS_PAIRS.md).

At displayed precision all seven intervals exclude half a point of worsening per domain and three include a full point of benefit. These are illustrative differences between groups. No patient-level threshold or probability of benefit is implied. The comparisons were selected using their test results, so nominal coverage cannot be assumed after selection.

## Two trials, the same doses, different conclusions

[Trial A](https://clinicaltrials.gov/study/NCT01140906?tab=results) and [trial B](https://clinicaltrials.gov/study/NCT01153009?tab=results) both reported eight-week changes for the same four arms. The table shows reductions in disability totals, with larger numbers indicating improvement.

| Arm | A improvement | B improvement | A advantage over placebo | B advantage over placebo |
|---|---:|---:|---:|---:|
| Placebo | 4.46 | 7.68 | — | — |
| Vortioxetine 15 mg | 7.70 | 7.73 | 3.24 | 0.05 |
| Vortioxetine 20 mg | 8.38 | 8.55 | 3.92 | 0.88 |
| Duloxetine 60 mg | 11.39 | 9.66 | 6.93 | 1.99 |

All three disability tests crossed .05 in A and none did in B. Yet both vortioxetine groups improved slightly more in B. Placebo improvement increased by 3.22 points, exceeding either change in the drug arms. The arm ordering stayed identical. The last two columns use the posted model contrasts, so subtraction of rounded means can differ by 0.01.

We also compared the contrasts themselves. Assuming independent studies and approximating standard errors from the reported interval widths, A minus B was 3.19 (95% interval 0.04 to 6.34), 3.04 (−0.04 to 6.12) and 4.94 (1.80 to 8.08) in table order. Only the duloxetine disability contrast cleared a Bonferroni check across the three disability and three symptom contrasts (adjusted p ≈ .012). This exploratory check does not account for choosing these trials after examining the registry.

Trial A analysed 418 disability and 604 symptom outcomes. Trial B analysed 312 and 469 respectively. Assignment within trials was randomised. Trial membership was not. A placebo arm captures natural recovery, care context, selection, measurement and other influences. The arithmetic cannot attribute the shift to expectations or identify a causal difference between sites.

[Python](sds_width.py) verifies the intervals and contrasts against the same registry snapshot as the [paired tests](sds_claim.py). [Lean](SdsWidth.lean) checks the benchmark counts and proves that rounding each arm mean by half a hundredth leaves the two vortioxetine comparisons intact.
