# What happened to cardiac risk when two reviews reused the same lung cancer cohort?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHEARTMIX.md). Please use public evidence only.

Of 305 statin users, 45 had at least one major adverse cardiac event. Of 443 nonusers, 32 did. [Atkins et al., Table 1 and MACE analysis](https://scholarworks.indianapolis.iu.edu/bitstreams/3aebb45d-5d95-4819-9d42-4103f9cae2a4/download#page=4) show that coronary artery disease was already present in 44.9% versus 17.8%. The [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12570484/#Tab6) reports the crude odds ratio in its abstract. The [2026 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12882525/#Fig3) uses the same counts in a rate analysis.

| Question | Estimate (95% CI) |
|---|---|
| Odds of an event recorded during available follow-up, 2025 review | 2.22 (1.38–3.59) |
| Ratio using estimated person-time, 2026 review | 2.04 (1.30–3.21) |
| Original unadjusted Fine–Gray subdistribution hazard ratio | 2.16 (1.37–3.39) |
| Original adjusted Fine–Gray subdistribution hazard ratio | 1.18 (0.52–2.68) |

Only the last two rows compare adjustment within the same model family. The original authors treated noncardiac death as a competing event and included baseline cardiac conditions among the adjustment variables. They also report 533 deaths among 748 patients. The adjusted result remains compatible with substantial benefit or harm. Neither review row independently replicates this cohort.

## How far can baseline risk alone take us?

The crude difference in observed event proportions is +7.53 percentage points. We asked what would happen if both exposure groups had the same mix of baseline cardiac risk, keeping only the reported aggregate constraints. This exercise ignores follow-up time and competing death. It cannot reconstruct the adjusted hazard ratio.

The text reports 496 high-risk patients, 51.2% taking statins. This implies 254 users and 242 nonusers. The MACE analysis reports 11 lower-risk events. We take these to be 11 distinct patients with a first event and assume the risk groups exhaust the cohort. The authors include existing coronary artery disease (CAD) in the high-risk definition.

| Risk group | Statin | No statin |
|---|---:|---:|
| CAD | 137 | 79 |
| Other high risk | 117 | 163 |
| Lower risk | 51 | 201 |

For each possible allocation of the 77 affected patients we average within-group differences using the pooled population shares. With just high and lower risk, the standardised difference ranges from +4.15 to +7.37 points. Distinguishing CAD within high risk expands it to **−0.035 to +10.80 points**.

Only one of 13,222 integer allocations makes that three-group difference nonpositive. It puts all 45 affected users and 21 affected nonusers in CAD, nobody in other high risk and 11 affected nonusers in lower risk. The number of allocations is not a probability. [Lean 4.37.1](HeartMix.lean) proves the uniqueness result by exact arithmetic under the displayed margins. It provides a counterweight to assuming that any crude difference can easily be reversed by stratifying.

There is a two-person discrepancy. Table 1's low and moderate Framingham categories add to 52 users and 202 nonusers, 254 people versus 252 implied by the text. Using those alternative counts yields −0.040 to +10.74 points, again with just one nonpositive allocation. We cannot resolve the classification from the report.

## What happens when a median becomes person-time?

The 2026 Methods disclose the use of median follow-up when person-years are unavailable. Figure 3 gives Atkins 518.5 and 753.1 person-years, exactly 305 and 443 times 1.7 years. The shared multiplier cancels in the ratio. This recovers the crude risk ratio, while actual time at risk would require individual durations or their sums.

There is a direct test in another row. [Alvi et al., Table 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC9367378/#cancers-14-03651-t008) report **23 and 27 events per 1,000 person-years**. Their ratio is 0.852. Even allowing rounding to the nearest whole rate gives 0.818–0.887. The review instead gives 0.957 from 53 and 139 events over 288 × 6.6 and 723 × 6.6 person-years. Alvi explicitly distinguishes those recurrent event totals from the 45 and 123 people affected. Atkins counts people with at least one event. A common column heading conceals the different units.

The [checker](heartmix.py) reproduces the five-study pooled incidence rate ratio of 0.990 (0.671–1.463) using the printed between-study variance of 0.1666. Substituting 23/27 for Alvi while holding weights fixed gives 0.967 (0.655–1.428). This one-row sensitivity check leaves the overall inference intact. A full reanalysis would need common event definitions, appropriate recurrent-event variances and observed time at risk.

The primary Atkins figures are manually transcribed. The checker verifies the 2025 row and Alvi table from archived XML and pins the 2026 forest plot. These data do not establish that statins caused the observed excess.
