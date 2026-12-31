# How many adolescents could screening actually reach?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FPHQ_REACH.md). Please use public evidence only.

[Simon et al. (2025)](https://doi.org/10.1176/appi.ps.20240427) compared PHQ-9 item 9 with risk scores computed from health records. Their [abstract](https://pubmed.ncbi.nlm.nih.gov/40103367/) suggests screening could have identified over 80% of adolescents experiencing self-harm. The study shows many opportunities for contact. Its records establish substantially fewer positive screens.

## Start with the event

In the [paper's Table 5](https://psychiatryonline.org/doi/pdf/10.1176/appi.ps.20240427?download=true#page=6), the 180-day retrospective sample has 1,045 eligible events. Count backwards from those events.

|Recorded in the preceding 180 days|Count|Fraction of 1,045|
|---|---:|---:|
|Any visit, as printed in the total row|985|94.3%|
|PHQ-9 recorded|499|47.8%|
|Item 9 at least 1|400|38.3%|
|Item 9 at least 2|292|27.9%|
|Item 9 at 3|174|16.7%|

At the threshold of 2, 207 had a recorded questionnaire without a qualifying response and 546 lacked a recorded questionnaire in this table. The fraction 292/499 (58.5%) answers a question conditional on measurement. The responses that would have been given under universal screening are unknown. The event counts alone cannot establish how many events intervention would prevent. The authors distinguish screening opportunities from recorded responses in the body. The published total for any visit is used directly because visits to different services may overlap.

## Start with the questionnaire

The prospective cohort contains 43,548 questionnaires from 8,929 adolescents. The abstract counts **1,045** questionnaires followed by self-harm within 180 days. Table 1 counts **1,740**, consistent both with the body (1,729 nonfatal plus 11 fatal) and the item 9 rows (16 + 607 + 477 + 334 + 306). The abstract number matches the retrospective denominator exactly. A transposition is plausible. A questionnaire followed by an event and a distinct event are different counting units.

Across settings, excluding 394 missing responses, the threshold of 2 flagged 6,970 questionnaires. Of those, 640 preceded a recorded event within 180 days. Sensitivity was 640/1,724 (37.1%) and positive predictive value was 640/6,970 (9.2%). The other 1,084 event-associated questionnaires fell below threshold. One event may follow several questionnaires. These figures do not describe 1,084 distinct patients.

## Does the records model add information?

In specialty mental health visits, Table 2 gives 90-day sensitivity of 39% at item 9 ≥2. Table 4 gives 59% for that rule **or** a records score at or above the 90th percentile, with positive predictive value rounding to 6% for both. On a shared denominator that would add about 20 detections per 100 event-associated questionnaires. That denominator assumption needs checking elsewhere.

* **Adding a route to a positive screen.** On fixed observations an OR rule cannot lose true positives. Across three settings, three questionnaire cutoffs, three score cutoffs and two windows, 6 of 54 combined sensitivities fell below the questionnaire alone. Five differences exceed what overlapping half-point rounding intervals permit. All six involve item 9 ≥1 in primary care.
* **Extending the event window.** With a fixed set of alerts and cumulative outcomes, a 90-day event is also a 180-day event. In 3 of 27 Table 4 comparisons positive predictive value fell. Two differences have disjoint rounding intervals. For example, in primary care without a recorded psychiatric diagnosis, item 9 at 3 or the 80th percentile score gave 13% at 90 days and 11% at 180 days.

There is a concrete alternative to a calculation error. In primary care without a recorded psychiatric diagnosis, sensitivity at item 9 ≥1 falls from 54% to 48% when adding the 90th percentile rule. Keeping 13 detections and expanding the denominator from 24 to all 27 event-associated questionnaires reproduces both percentages. At 180 days, 17/32 and 17/35 similarly give 53% and 49%. These are possible reconciliations, not observed missingness assignments. They do not explain the predictive-value declines. The paper describes excluding missing item responses in primary analyses. The needed check is the eligible count, alert count and true positives for each rule and window on the same visits.

## What would change in practice?

Clinicians could see responses, and specialty clinicians were prompted to assess risk at scores of at least 2. The observed outcomes therefore include whatever action followed a flag. A model trained to predict those outcomes may learn which risks persist under existing care. Testing a change in outreach requires measuring what happens when the response changes. The [adult SPOT trial](SPOT_UPTAKE.md) used the same item cutoff plus other criteria in a different population. Its intervention effect cannot be transferred to these adolescents from the shared cutoff.

[Recalculation of all 81 comparisons](phq_reach.py) · [Lean proofs for the two fixed-denominator checks](PhqReach.lean). The comparisons reuse cells and are not independent estimates of a field-wide error rate.
