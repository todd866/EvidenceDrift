# When observation was surgery

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcomparator.md). Please use public evidence only.

[Liu et al. 2024](https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2024.1361358/full) pooled uterine septum surgery versus expectant management. The largest weight for live birth, **42.0%**, comes from a trial in which everyone had surgery. [Reference 16](https://pubmed.ncbi.nlm.nih.gov/16600229/) randomised 28 women undergoing metroplasty to dividing or preserving the cervical septum. That design can address the additional cervical procedure. There is no untreated arm.

## Where 114 participants went

[Publisher PDF, Table 1 and page 5](https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2024.1361358/pdf#page=5). Identify the plot by the pooled RR and event totals. Read the counts as events / arm size.

| Reference | Patients column | Surgery column | Comparator column | Gap |
|---|---:|---:|---:|---:|
| 16, active comparison | 132 | 13/15 | 11/13 | 104 |
| 17, cohort | 257 | 32/151 | 36/106 | 0 |
| 18, randomised | 79 | 12/36 | 12/33 | 10 |
| Total | 468 | 57/202 | 59/152 | 114 |

The 132 conflicts with both the primary abstract and the review's own arms. The other ten reflect the change from intention-to-treat (ITT) to per-protocol (PP) in [Tables III and V](https://pmc.ncbi.nlm.nih.gov/articles/PMC8058590/). The published calculation uses 354. Correcting the headline alone leaves every weight unchanged.

## Which choice moves the result?

| Live birth comparison | N | Risk ratio (95% CI) |
|---|---:|---:|
| Reconstructed publication | 354 | 0.838 (0.562–1.251) |
| Remove cervical comparison | 326 | 0.696 (0.493–0.982) |
| Also restore ITT | 336 | 0.690 (0.490–0.971) |
| Randomised direct comparison only, PP | 69 | 0.917 (0.481–1.749) |
| Randomised direct comparison only, ITT | 79 | 0.879 (0.467–1.655) |

The threshold crossing depends on retaining a highly imbalanced cohort. [Rikken 2020, pp. 1583–86](https://researchmgt.monash.edu/ws/portalfiles/portal/318476008/318109580_oa.pdf#page=6) reports 19 already pregnant at diagnosis in the observation arm and zero in surgery. After removing reference 16 the cohort takes 71.6% of the PP weight. Its raw counts discard adjustment and time-to-event information. The paper gives 36 and 37.1% for one-year control births, while 36/106 is 34.0%. We retain the plot denominator to audit the review. The one-year clock from diagnosis also differs from the trial's conception window after randomisation.

The cohort's Table IV does give subfertility outcomes (32/60 versus 17/28, adjusted HR 0.90, 95% CI 0.63–1.28). Those belong to a different population and follow-up. They cannot supply the [missing randomised cross-tabulation](septum_scope.md).

This is a sensitivity analysis. The nominal interval below one does not establish surgical harm. The direct randomised interval admits substantial effects in both directions. [Cochrane 2025](https://www.cochrane.org/evidence/CD008576_does-septum-resection-improve-chance-live-birth-women-childbearing-age-septate-uterus) also identifies one eligible randomised trial. We have no evidence this review changed a guideline or that the discrepancies were deliberate.

## Audit contract

Record each arm's actual procedures before assigning the comparison. Then reconcile the reported study size, plotted denominator and analysis population independently. Preserve the original synthesis before filtering. For these positive cells the [calculator](comparator.py) uses log risk ratios, Q centred on the Mantel–Haenszel estimate, DerSimonian–Laird variance and normal intervals. With one study Q and variance are zero placeholders. With two studies the variance estimate hits zero and normal intervals can be particularly fragile.

The arm meanings and plot counts are manual extractions. Code pins the review XML and trial, checks Table 1 arm totals and trial PP counts, and [tests](test_comparator.py) the printed RR, interval, Q, variance and each weight. Full sensitivity output. Publisher PDF SHA256 810861470186ac66d4b8d5ea2c7ce5fc36ddfc56106dd28f21b2a76486b04718.

[How 468 participants became 468 operations](lineage.md) tracks this count into a later guideline and compares its previous edition.

[Embryo culture timing](arm_screen.md) applies this calculation to an arm reversal found by screening fertility reviews.
