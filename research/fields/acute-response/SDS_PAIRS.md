# Which treatment did the registry actually compare?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSDS_PAIRS.md). Please use public evidence only.

In [Delphinus, NCT01727726](https://clinicaltrials.gov/api/v2/studies/NCT01727726), the US results link the first analysis on each of two six-week outcomes to brexpiprazole and quetiapine, each added to antidepressant therapy. The [European results](https://www.clinicaltrialsregister.eu/ctr-search/trial/2012-003948-67/results) name brexpiprazole and placebo for both (396 participants, 191 + 205). Quetiapine has 99. The [Australian assessment, p 18](https://www.tga.gov.au/sites/default/files/auspar-brexpiprazole-210304.pdf#page=18) confirms the primary placebo comparison.

| Change | Brexpiprazole | Quetiapine | Placebo | First estimate | vs quetiapine from means | vs placebo from means |
|---|---:|---:|---:|---:|---:|---:|
| MADRS |−6.04|−4.86|−4.57|−1.48 (p=.0078)|−1.18|−1.47|
| SDS mean |−0.97|−0.32|−0.74|−0.23 (p=.1334)|−0.65|−0.23|

A system trusting groupIds would create a significant head-to-head finding from a placebo comparison. No evidence here establishes that a particular system did so. This is a registry linkage error. Its origin is unknown.

[Python](sds_pairs.py) checks outcomes 0, 1, 2 and 8 (zero-based), including weeks two and four and three SDS domains. All seven first contrasts fit placebo within rounding and none fit the linked active comparison. All seven second contrasts fit quetiapine versus placebo. Five other pairs of analyses remain unadjudicated. This test assumes contrasts of the displayed adjusted means. [Lean](SdsPairs.lean) checks the first two examples allowing three half-unit rounding errors.

## Does the choice of endpoint change the ranking?

Across the [42 trials](SDS_REGISTRY.md), compare all unordered pairs of arms including doses, matching arm titles within trial. Use the first matched symptom and disability measures, taking the total where disability domains are also reported. Compare the sign of differences within each scale. No cross-scale subtraction.

| Reported counts in both arms across scales | Same ordering | Opposite | Tie on either | Opposite beyond rounding |
|---|---:|---:|---:|---:|
| Equal |26|4|1|4|
| Different in at least one arm |69|9|3|8|

13 of 112 pairs in 11 of 42 trials reverse. Requiring both differences to exceed the sum of the two half-units at displayed precision leaves 12 in 10 trials. Multi-arm trials contribute correlated comparisons. Equal counts need not mean equal membership. These are point rankings. Sampling noise, different participants and genuinely different outcomes could all produce them. They cannot identify individual deterioration or attribute reversals to missingness.

In [NCT01179516](https://clinicaltrials.gov/study/NCT01179516?tab=results), vortioxetine 15 mg versus placebo gives −0.49 MADRS (p=.745) and +0.69 SDS (p=.600). Counts fall from 113 to 62 and 126 to 77 respectively. Suppose samples nest, the displayed adjusted changes behave like arithmetic means and the unrepresented placebo participants match their observed arm. Then the 51 unrepresented drug participants would have to improve by more than 113 × 0.69 / 51 = 1.529 points beyond −8.69 to reverse the disability ranking. Lean checks the first sufficient hundredth (1.53). This illustrates sensitivity under stipulated mixing, without refitting the trial model.

[What reached the WHO Essential Medicines application?](ARM_LINKS.md)
