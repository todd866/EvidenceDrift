# A guideline draws the line at 36. The trial drew it at 35.

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcutoff.md). Please use public evidence only.

In the [Indian consensus guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC8656313/), the section on PGT-A indications cites a 35–40 subgroup for a 14-point gain in ongoing pregnancy per transfer. Its recommendation lists advanced maternal age **36–40**. The section also invokes registry data, other studies and earlier consensus. We cannot attribute the cutoff to STAR alone.

[NICE evidence review N, pp. 10 and 15](https://www.nice.org.uk/guidance/ng257/evidence/n-evidence-report-for-pre-implantation-genetic-testing-for-aneuploidy-as-a-fertility-treatment-pdf-563921039705) identifies STAR in the Cochrane evidence and explicitly relies on the loss of the older subgroup result under intention-to-treat analysis when judging evidence in older women insufficient. The [2026 recommendation](https://www.nice.org.uk/guidance/ng257/chapter/Procedures-used-during-in-vitro-fertilisation-IVF) advises against offering PGT-A to improve live birth rates. Its purpose matters. The Indian statement concerns indications more generally. The reviews differ in date and evidence available. This documents use of the denominator in deliberation, without establishing how a committee would have voted in its absence.

## Two allocations compatible with the same outcome totals

Start with [the reconstructed STAR age margins](star_age.md). Suppose exactly 25 people aged 35 in each arm all reached transfer. Allocate their ongoing pregnancies as shown. Hold all other margins in that analysis fixed, including the extra control event in the randomised analysis. Both examples are hypothetical.

| Events at age 35, tested and control | Ages 36–40 per randomised patient | Difference | Ages 36–40 per transfer | Difference |
|---|---|---:|---|---:|
| 11 and 11 | 51/126 vs 44/129 | +6.37 points | 51/97 vs 43/120 | +16.74 points |
| 16 and 7 | 46/126 vs 48/129 | −0.70 points | 46/97 vs 47/120 | +8.26 points |

Even the sign for the recommended age range depends on the unreported split. The second example retains an apparent advantage among transfers while reversing the randomised point estimate. Neither allocation establishes efficacy or harm.

## How much information is missing?

If k of n patients are removed from a group with y successes, the retained successes range from max(0, y − k) to min(y, n − k). Both endpoints can be attained. The [calculator](cutoff.py) allows different excluded counts in each arm. At 25 per arm, the unrestricted randomised difference spans −13.27 to +25.95 points. No probability model assigns likelihood to these extremes.

[Lean](Cutoff.lean) checks the general count bounds and two exact thresholds when equal numbers are excluded in each arm. A negative randomised difference first becomes possible at nine excluded per arm. For the per-transfer analysis, the corresponding threshold is 18 excluded transfers per arm. These thresholds allow extreme allocations of events. They say nothing about the actual number aged 35. The [tests](test_cutoff.py) enumerate all exclusions for groups of up to eight.

To resolve the sample contrast, obtain age-35 counts in each arm for randomisation, transfer, and events on each basis. Even then, a clinical age threshold needs independent support. The source checks pin the consensus XML and NICE review PDF, verify that the age bands occur in the same indications section, and locate the NICE rationale. They cannot establish motive, implementation, or the weight each committee gave each study.

[The first transfer in the cycle group](horizon_pool.md) separates denominator choice from cumulative follow-up in a second trial and an 11-study synthesis.
