# How much does the recovery rule change the verdict?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FNHS.md). Please use public evidence only.

England's [2024–25 Talking Therapies report](https://digital.nhs.uk/data-and-information/publications/statistical/nhs-talking-therapies-for-anxiety-and-depression-annual-reports/2024-25) covers anxiety and depression. Of 321,061 referrals counted as moving to recovery, 19,246 (5.99%) did not also meet reliable recovery. The latter requires reliable improvement as well as crossing below the clinical threshold. A small change near a cutoff can count under the first rule. A substantial improvement that leaves someone above threshold can miss both. The [NHS guide, p 27](https://digital.nhs.uk/binaries/content/assets/website-assets/data-and-information/datasets/iapt/iapt-v2.0-docs/iapt-v2.0-guidance-document.pdf#page=27) explains this problem.

The national denominator is 670,419 completed courses minus 35,234 starting below caseness, giving 635,185. Substituting the separate at-caseness count of 634,248 would silently drop 937 from the denominator. Their status cannot be resolved from these totals. The two rates reproduce 50.5% and 47.5% (301,815 reliable recoveries). These are referrals, potentially repeated, with no untreated comparison.

## Holding the bar fixed

The [manual, p 77](https://www.england.nhs.uk/wp-content/uploads/2018/06/nhs-talking-therapies-manual-v8.pdf#page=77) describes a changing performance standard. These retrospective comparisons hold a common bar fixed to isolate the definition. They do not classify historical compliance.

| Annual bar | Boards reaching it under recovery | Under reliable recovery | Switches | Guaranteed with ±2 per count | Guaranteed with ±5 |
|---|---:|---:|---:|---:|---:|
|47%|41|27|14|14|14|
|48%|40|17|23|23|22|
|50%|24|5|19|19|18|

[Analysis](nhs.py) uses the [annual archive](https://files.digital.nhs.uk/4E/2104A0/psych-ther-ann-rep-csv-2024-25-2.zip), Total rows for all 42 named integrated care boards, excluding UNKNOWN. Compare count ratios before rounding percentages. Of 861 board pairs, 53 reverse order strictly. Even allowing every count to vary independently by two, 39 reversals remain guaranteed, and 24 survive five. These are sensitivity bounds, not sampling intervals. The denominator can move twice as far as a single count. [Lean](Real.lean) proves the sufficient half-threshold inequalities under the two-count-unit assumption. Python checks the archive and computes the comparisons. Ranking changes cannot identify differences in quality of care or adjust for case mix.

## What could the institution be selecting?

[Turner et al.](https://pubmed.ncbi.nlm.nih.gov/35045113/) found transparent publication for 15/15 positive and 7/15 negative newer antidepressant trials. [Driessen et al.](https://pubmed.ncbi.nlm.nih.gov/26422604/) recovered unpublished NIH-funded psychotherapy evidence. Including six unpublished comparisons alongside twenty published comparisons reduced the estimated effect against controls from 0.52 to 0.39. These studies trace selection into print. The English comparison measures sensitivity to the definition alone. NHS reporting of both measures makes the discrepancy visible.

To test pressure on practice, link dated local performance rules to consecutive referrals, including early exits. Compare changes in discharge timing and reassessment just either side of the cutoff before and after a rule change, with unaffected thresholds as controls. Check pre-trends and case mix. Independently follow patient-chosen activities and functioning after discharge, including missing follow-up bounds. A shift confined to the rewarded score would warrant investigation. A parallel durable functional gain would weaken the claim that services merely learned to improve the metric. Neither result alone identifies a defensive mechanism or anyone's intent.

## Can we tell whether the same people improved at work?

The [annual archive](https://files.digital.nhs.uk/4E/2104A0/psych-ther-ann-rep-csv-2024-25-2.zip) records both directions. Among 392,770 completed referrals initially recorded as employed, 13,559 ended recorded as unemployed and actively seeking work (3.45%). Among 74,150 starting in the latter category, 13,630 ended employed (18.38%). Taken together these are 27,189 transitions and a balance of +71 into employment for this pair alone. The starting groups differ in size. Including every other category, the employed count went from 392,770 to 387,954, a change of −4,816. Missing or invalid status, retirement, study and other transitions complicate that comparison. These records cannot establish when someone changed jobs or why.

Which of these transitions occurred among the 301,815 reliably recovered referrals? The two national tables share a universe of 670,419 finished courses. The complement includes referrals ineligible for the recovery measure. Neither table links the recovery flag to the employment transition.

| Possible allocation within reliably recovered referrals | Employed to seeking | Seeking to employed | Balance for this pair |
|---|---:|---:|---:|
| All outward transitions and no inward ones | 13,559 | 0 | −13,559 |
| All inward transitions and no outward ones | 0 | 13,630 | +13,630 |

These are extreme mathematical witnesses, with no probability assigned. [Lean](Real.lean) proves every intermediate allocation fits these margins because both groups have room for both flows combined. [The archive check](follow.py) establishes this capacity separately within each of the 42 boards and UNKNOWN even allowing nearest-five rounding. This concerns those specific margins only. To identify the balance, publish a table of initial status by final status by reliable recovery, splitting ineligible and missing records out. To assess treatment effects would additionally require a credible comparison group. Employment itself captures only one aspect of functioning.

## Does the follow-up field settle durability?

The report gives 5,279 of 345,496 (1.53%). The [metadata workbook](https://files.digital.nhs.uk/85/0FD31C/psych-ther-ann-2024-25-meta.xlsx), Data measures (main), defines the first six months by discharge date. An appointment of type 06 at least 30 days later qualifies. It provides no six-month recovery assessment here. All three follow-up definitions explicitly specify April–September **2021** in the 2024–25 workbook. The release alone cannot distinguish a stale definition from a stale query. Treat the counts as published fields pending clarification.

Two boards (QUE and QU9), selected for the largest reported follow-up counts, contribute at least 53.9% of these contacts by referral while accounting for at most 5.11% of the denominator, allowing for rounding. This makes extrapolation particularly fragile. Other services, coding practices and missing submissions could all matter. The field cannot measure all subsequent care.

Workbook SHA-256 `efa69ca0ff7f9c9baea386b750de044dfa8d8b449d41983022b412d622905a96`. See Notes and definitions for suppression and rounding, Data measures (additional) for last valid employment status within referral.

[What does linked payroll evidence add?](PAYROLL.md)
