# Did the receiving team understand?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fhandover.md). Please use public evidence only.

The [first bowtie](bowtie.md) made confirmed receipt equivalent to recognition. That assumption is too strong for an audit of communication. Separate transmission, receipt, interpretation, ability to act, later recall and availability for interview. In [Lean](Handover.lean), two people can report the same message accurately and take different actions. Two others may understand it equally well but have different access to a reviewer. A correct action can precede a failed recall test.

## Three different observations

* A [25-case trauma study](https://pubmed.ncbi.nlm.nih.gov/19735917/) compared spoken information with written records. Of 228 prehospital items, 171 appeared in the documentation. The remaining 57 need not be 57 misunderstandings.
* A [second trauma study](https://pubmed.ncbi.nlm.nih.gov/19499462/) explicitly operationalised receipt through chart documentation.
* [COPTER](https://pmc.ncbi.nlm.nih.gov/articles/PMC11852710/) observed 651 adult emergency handovers. The primary efficiency score used word count, duration and information conveyed. The secondary assessment asked physicians and nurses what they remembered 15 minutes later. The paper acknowledges it did not directly evaluate effects on care. The population is broader than trauma.

These are different samples and units. Do not multiply the percentages into a single probability of successful communication.

## Follow the denominator

[Supplementary Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC11852710.1/mmc1.docx) repeats the number of handovers in each phase for both roles. Neither role's six recall intervals fits the width of a conventional two-sided 95% Student t interval at those printed counts, even allowing rounding of the SD and both limits. The interval method and actual response counts need clarification. Correlated observations, a different method or reporting errors are alternatives to missing interviews.

| Role and phase | Handovers | Mean (SD) | Printed interval | Compatible interview counts under the t model |
|---|---:|---:|---:|---:|
| Nurse, baseline | 105 | 6.54 (1.70) | 6.17–6.92 | 81 |
| Nurse, final | 108 | 7.79 (1.83) | 7.31–8.28 | 58 |
| Physician, baseline | 105 | 6.84 (2.08) | 6.37–7.30 | 79 or 80 |
| Physician, final | 108 | 8.10 (1.60) | 7.69–8.50 | 62 or 63 |

The [reconstruction](handover.py) searches integer totals and sums of squares, rounding to the printed precision. [Tests](test_handover.py) find integer score histograms for each endpoint candidate and check sample moments, extrema and medians. The supplementary regression residual degrees of freedom (441 and 444 with seven predictors) also suggest smaller analysis sets under ordinary least squares. Regression and recall samples may differ. No reconstructed count is a verified attendance record.

Assume one potential nurse score per handover. The conditional reconstruction gives 530 points in 81 baseline observations and 452 in 58 final observations. Give the remaining 24 and 50 cases a common hypothetical mean m. The all-handover change becomes

    (452 + 50m)/108 − (530 + 24m)/105.

At m = 3 the change is −0.159 items. At m = 4 it is +0.075. The comparison among interviewed nurses is +1.25. These are sensitivity scenarios. Availability can depend on workload and severity, and the same mean need not apply to both periods. This calculation neither establishes missingness nor shows the policy worsened communication.

## Which part was random?

The [registry](https://drks.de/search/en/trial/DRKS00031223) describes randomisation and lists 23 February 2023 as registration. The article says 23 February 2022. Both dates precede the reported April 2023 start. Figure 1 and the methods describe six consecutive phases. The supplement describes random allocation of daily observation blocks. Random observation hours do not randomise protocol exposure. The baseline-to-final change includes time, practice and changes to reminders. The paper also reports a smaller pooled contrast for nurses, 7.81 versus 7.27.

The reported 29% fall in questions also deserves a separate check. The baseline and final means of 3.10 and 2.37 imply a 23.55% fall relative to baseline. Allowing rounding gives 23.26–23.83%. No ordinary baseline-relative reduction from these means rounds to 29%. An alternative calculation was not recovered.

## What to collect next

Use one record per preselected critical fact per handover, nested in episode and shift. Capture the original concern, the recipient's interpretation and intended action before prompting, the responsible role, acknowledgement time, action time, barriers and subsequent clinical review. Log ordinary recall separately. Mark absent, busy, interrupted, declined and unobserved interviews explicitly for each role. Keep denominators even when staff cannot respond.

Include a timestamp for the probe itself. Asking for a read-back can change what happens next. A corrected misunderstanding after a prompt is a recovery event. Compare pre-prompt interpretation with post-prompt action and track omissions by workload. An independent reviewer should adjudicate whether the intended action addressed the concern. This tests an extra link in the bowtie without assuming that a fluent retelling proves understanding.
