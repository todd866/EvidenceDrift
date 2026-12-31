# When does an event count identify a patient risk?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fivf_cycles.md). Please use public evidence only.

[Datta et al. Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/af27/7902993/e080ce2365c6/dmaa035f4.jpg) reports ovarian hyperstimulation syndrome (OHSS) per started cycle. Two panels illustrate different checks.

**Panel A resolves one outstanding source link.** In subgroup 1.10.2 the clomiphene plus mild stimulation arm has 1 event over 311 observations versus 16 over 312 controls. A fixed Mantel–Haenszel risk ratio with 0.5 added to all four cells of each study with a zero event cell reproduces 0.12 (0.03–0.51). Without this correction it is 0.063 (0.008–0.470). [Annex 6 page 24](https://www.eshre.eu/-/media/sitecore-files/Guidelines/COS/2025/2025_Annex-6_Summary-of-findings-tables_.pdf#page=24) preserves the direction. The comparison bundles the stimulation protocol with clomiphene. It cannot isolate the drug's contribution. The figure's axis captions favour conventional treatment on the left even though a lower adverse event ratio favours mild treatment. The review text follows the numeric direction.

**Panel B mixes units.** The [trial, Tables III and IV](https://researchmgt.monash.edu/ws/portalfiles/portal/255080485/255080255_oa.pdf#page=6) distinguishes women, attempted cycles and cycles assessed for OHSS. The review uses cumulative event counts with the number of women with cycle data. This measures events per woman, which can include recurrences. It does not in general count women with at least one event.

| Oudshoorn input | 100 IU | 150 IU | Fixed pooled RR retaining Casano |
|---|---:|---:|---:|
| Figure 4B | 24/253 (9.49 per 100 women) | 56/266 (21.05 per 100 women) | 0.471 |
| Assessed cycles | 24/456 (5.26%) | 56/474 (11.81%) | 0.467 |
| First cycle only | 12/253 (4.74%) | 39/266 (14.66%) | 0.365 |

There were 461 and 476 fresh cycles. Two randomised women in the reduced arm lacked cycle data. Later dose adjustments were allowed. These are denominator sensitivities, not replacement estimates. Repeated cycles share patients, so ordinary independent-cycle confidence intervals would be inappropriate. The aggregate result for any grade stays in the same direction. In particular 12–24 distinct reduced-dose cases versus 39–56 standard-dose cases cannot reverse the ordering among women with cycle data.

## A hidden constraint in a rounded p-value

The severe-event totals are 6 and 5 including 4 and 3 in the first cycle. Just the counts permit 4–6 versus 3–5 distinct severe cases. The [synthetic assignments](ivf_cycles.py) show both risk orderings while respecting the grade totals and the trial's statement that moderate events affected distinct women. They ignore the published test statistic. [Lean](CycleCounts.lean) checks the any-grade ordering, opposite severe examples, and a bound on repeat-event contributions.

Gemini pointed out that the trial's severe-event GEE p-value of 0.712 may constrain clustering. The trial refers to [companion methods, p.2498](https://pure.rug.nl/ws/portalfiles/portal/51688656/dex318.pdf#page=4) using a log link for binary outcomes and working independence. Assume an unadjusted two-arm binomial GEE with those choices, woman-clustered sandwich variance without small-sample adjustment, and a two-sided normal Wald test. If woman i has k assessed cycles and x events, with E events across N assessed cycles in her arm, its log risk variance is

    sum_i (x_i − k_i E/N)^2 / E^2.

For D distinct cases, 2(E−D) ≤ sum x² − E ≤ 3(E−D), since only two severe events in each arm occurred later. Also E ≤ sum kx ≤ K E for maximum depth K. Before missing assessments, sum k² equals the sum of cycle reach counts weighted by successive odd numbers. Each missing assessment subtracts at most 2K−1. These give deliberately loose outer bounds without reconstructing patient histories.

All nine pairs were checked. Only 6 versus 5 intersects the printed rounding interval. [One compatible example](ivf_gee.py) assigns the four reduced first-cycle cases one cycle each and the three standard first-cycle cases three cycles each. The two new cases in each arm have two cycles. Remove missing second-cycle assessments from distinct two-cycle noncases. This yields p ≈ 0.712436. A separate test sums the cluster residuals directly.

This is conditional identification under a candidate test. The exact row-specific implementation, missingness, corrections and joint fit to all other tests are unverified. No individual histories were recovered. Counts alone leave the sign open. The assumed test rules out repeat severe events in these aggregates, without establishing a treatment benefit. A useful extraction record therefore includes the link, unit of clustering, variance estimator, test type and rounding precision.

[Joint check across grades](ivf_joint.md) tests whether the remaining ambiguity survives all four binary margins and an ordered model.
