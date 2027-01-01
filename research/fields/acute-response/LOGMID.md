# Which disagreements reached the NICE depression committee?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLOGMID.md). Please use public evidence only.

**Reversing the treatment and comparator changes 23 of 113 binary screening decisions under the rule that reproduces NICE's tables.** The clinical evidence stays the same. The inconsistency arises when an odds ratio threshold is applied as an additive difference.

[Evidence review B, pages 46–48](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=46) and [125–127](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=125) describe a check for important discrepancies between pairwise and network meta-analysis (NMA). The committee discusses the summary and cites 11% on [page 160](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=160). This is a supplementary comparison of estimates. Formal network inconsistency checks were separate.

## Replay across the entire comparison workbook

The stated threshold for binary effects is an absolute log odds ratio difference of 0.25. For positive odds ratios a and b, this means max(a/b,b/a) ≥ exp(0.25) ≈ 1.284. The [B4 workbook](https://www.nice.org.uk/guidance/ng222/evidence/b4-pairwise-and-nma-comparisons-for-review-questions-2.12.2-excel-400716158874) instead displays b − a. Applying |b − a| ≥ 1.28, and leaving the standardized mean difference (SMD) threshold at 0.5, recovers **all 58 published numerical entries** in Tables 15, 16, 30 and 31 combined. We matched the six numbers per entry including both intervals with multiplicity. This identifies a rule consistent with the tables. We do not have the authors' selection code.

| Printed inputs | Less severe | More severe | Total |
|---|---:|---:|---:|
| All contrasts | 93 | 160 | 253 |
| Binary contrasts | 29 | 84 | 113 |
| Binary flagged by additive rule | 8 | 10 | 18 |
| Binary flagged by stated log rule | 14 | 38 | 52 |
| Binary decisions changing on inversion under additive rule | 11 | 12 | 23 |
| All outcomes flagged as published | 26 | 32 | 58 |
| All outcomes flagged with log rule | 32 | 60 | 92 |

The log rule adds 37 comparisons and removes three. Allowing each displayed binary point estimate to vary by ±0.005 independently gives 48–52 binary flags. This is a precision sensitivity check assuming rounding to hundredths. B4 labels one column SMD/log OR, but the published comparison tables label the binary entries OR. In the example below the underlying log estimates independently recover the displayed ratio.

## Two examples

* **Less severe, row 68, SSRI versus pill placebo.** Pairwise OR 0.31 [0.16, 0.63], network OR 1.21 [0.07, 19.8]. [Table 6](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=33) gives log effects of 2.74 and 2.55 relative to usual care. Exponentiating their difference gives 1.21. The raw gap of 0.90 misses the threshold. Inverting both odds ratios gives a gap of 2.40, which passes. The log gap is 1.36 either way. [B2 figure 305](https://www.nice.org.uk/guidance/ng222/evidence/b2-forest-plots-for-treatment-of-a-new-episode-of-less-severe-depression-pdf-400716158872#page=87) has just one direct comparison, Kranzler 2006 group B, with 23/70 versus 42/69 responses. The [trial](https://pubmed.ncbi.nlm.nih.gov/16415699/) involved co-occurring alcohol dependence. The network interval is very wide. A flag warrants examining comparability, not inferring harm from SSRIs generally.
* **More severe, row 48, group problem solving versus waitlist.** Remission ORs 15.29 and 18.89 differ by 3.60, yet the absolute log gap is only 0.21. This comparison drops out under the log rule.

## What happens to the headline discrepancy rate?

NICE also asks whether the network point lies outside the pairwise 95% interval. Using the stated log rule, 12/93 and 20/160 pass both conditions, compared with the published 11/93 and 17/160. The increase in this stricter subset is smaller than the increase in the initial screen. The check ignores the uncertainty of the network estimate and is not a calibrated test of two independent estimates.

One classification differs even under the additive replay. More severe row 66, supported versus unsupported self-help, appears in Table 30. Its network estimate +0.47 lies **inside** the pairwise interval [−1.01, +0.60]. Recomputing interval membership gives 16 outside rather than 17 before changing the odds rule.

## Where the exercise result went

All three [exercise contrasts](SCALEB1.md) appear in B4. More severe row 132, exercise plus antidepressant versus no treatment, reached Table 30 with direct SMD −0.32 [−1.04, 0.40] versus network −1.19 [−2.29, −0.16]. Row 89 reached Table 31. Row 128 missed the 0.5 threshold by 0.01. These are continuous outcomes and the odds rule does not alter them.

[Page 95](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=95) lists 15 high-intensity exercise plus sertraline participants among 40 in the combination class, consistent with the disputed arm. Against **pill placebo**, a different comparator, the [base case](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=98) gives −1.13 [−2.21, −0.09] and the [bias-adjusted analysis](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=116) gives −0.96 [−2.25, 0.27]. The [narrative](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=142) uses the latter. We have not verified the exact network input vector or rerun that model. [Page 163](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=163) discusses individual exercise, cost effectiveness and the availability of group exercise. No change to a recommendation is established.

[Python replay](logmid.py) prints the reclassified and inversion-sensitive rows. [Lean 4.34.1](OddsDirection.lean) verifies inversion invariance for cross-multiplied factor comparisons and the exact rational counterexample for the additive rule. The source interpretation and clinical conclusions remain outside the proof.
