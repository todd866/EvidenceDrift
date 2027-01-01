# What happened to six-month benefit in Pathways to Wellness?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPATHWAYS.md). Please use public evidence only.

Both six-week programs reduced average depression scores relative to a waitlist immediately after treatment. Only mindfulness had a six-month confidence interval excluding zero. The six-month question had been demoted from co-primary to secondary during the trial. The authors reported the result. A reader working from the registry alone could reconstruct a different primary analysis.

## Three records of one trial

* [ClinicalTrials.gov NCT03025139](https://clinicaltrials.gov/study/NCT03025139) records a February 2017 start. The record with last update posted 21 July 2022 lists one primary CES-D change measure spanning two weeks after treatment to six months and describes Hochberg adjustment for two p-values per intervention.
* [Revised protocol dated 22 June 2020, pages 28–29](https://cdn.clinicaltrials.gov/large-docs/39/NCT03025139/Prot_SAP_000.pdf#page=28) explicitly dates the change in six-month status to 6 May 2019. It groups the two immediate comparisons against the common waitlist under Dunnett adjustment. It describes blinded early data for sample size calculations. The registry lists the file upload in July 2022, after publication. These records do not establish which outcomes anyone knew when changing the endpoint or the original rule for declaring overall success.
* [Primary report, 2021](https://doi.org/10.1200/JCO.21.00279) randomized 247 younger breast cancer survivors and used the revised immediate endpoint with a .027 threshold per comparison. The authors also describe relaxing the PHQ-8 entry cutoff from 5 to 3 for recruitment. The trial measured depressive symptoms in this screened population. A mean score change cannot tell us who recovered from a diagnosed depressive disorder.

## Would switching the adjustment rescue either result?

Adjusted differences in CES-D change versus waitlist from the published abstract, with 95% intervals. Negative favors intervention.

| Program | Immediate | Six months |
|---|---:|---:|
| Mindfulness | −4.7 [−7.5, −1.9] | −3.7 [−6.6, −0.8] |
| Survivorship education | −4.0 [−6.9, −1.1] | −2.8 [−5.9, 0.2] |

As a sensitivity analysis, pair immediate and six-month tests within each program. This interpretation of the registry is provisional. Reconstruct a standard error as interval width divided by 3.92 and allow each displayed value half a tenth of rounding. Under symmetric normal intervals, both immediate two-sided p-values stay below .009. They clear .027 and even the stricter .025 step of two-test Hochberg. At six months the approximate ranges are .0099–.0154 and .0626–.0821 respectively. Neither conclusion flips. This reconstruction holds the published model fixed and does not recover exact model tests or establish simultaneous error control across both programs.

Requiring evidence at both times would leave one program instead of two. That is a different decision criterion from testing two endpoints. The education interval still allows a substantial benefit. The point estimates differ by just 0.9 points at six months in favor of mindfulness. The two intervals do not supply the covariance needed for a direct test. The authors explicitly say the trial was not powered to distinguish the programs.

For an evidence system, preserve endpoint priority by version, comparison group, timing and multiplicity family. A summary stating that both programs worked discards durability. A rule preferring mindfulness solely because its interval excluded zero invents a head-to-head result.

[Source and sensitivity check](pathways.py) uses Python with PyMuPDF and public documents. [Lean 4.36 check](Pathways.lean) verifies the conditional threshold implications in integer millionths and the direction of covariance sensitivity. The abstract transcription, model assumptions and clinical interpretation remain outside those proofs.
