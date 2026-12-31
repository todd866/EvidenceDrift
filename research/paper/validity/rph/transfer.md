# The effect of sending a patient elsewhere

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Ftransfer.md). Please use public evidence only.

The training trial argues that rapid identification and transfer reduce mortality by 10–25% and improve longer-term outcomes. What does that citation cluster establish for an older patient already at a nontrauma hospital? [Publisher metadata](https://api.crossref.org/works/10.1001/jama.2026.4079) identifies the five sources by reference key. Array position would shift the attribution because the deposited sequence starts at 2.

| Reference | Comparison | What can travel to this decision? |
|---|---|---|
| [10](https://doi.org/10.1056/NEJMsa052049) | Trauma centre care versus other hospital care | Adjusted one-year mortality risk ratio 0.75 overall. The older subgroup estimates were imprecise. Centre care combines several differences. |
| [11](https://pubmed.ncbi.nlm.nih.gov/18171963/) | Function after major lower-limb injury at 18 trauma and 51 other hospitals | Benefit concentrated in high-energy injuries. Low-energy injuries showed little difference. Same hospital configuration as 10. Do not count this as independent mortality replication. |
| [12](https://doi.org/10.1111/j.1553-2712.2010.00918.x) | Oklahoma transfer within 24 hours versus retention, 6,229 patients | Closest comparison. Adjusted 30-day mortality hazard ratio 0.38 (0.30–0.50). Observational, excluding deaths in the first hour. Ability to survive until transfer and clinical selection warrant scrutiny. A hazard ratio cannot simply replace a risk ratio. |
| [13](https://pmc.ncbi.nlm.nih.gov/articles/PMC4767566/) | California readmissions among survivors | Table 3 distinguishes direct transport from secondary transfer. See below. |
| [14](https://pubmed.ncbi.nlm.nih.gov/27389129/) | Literature review and Delphi panel | Recommendations for shock and severe brain injury. No independent patient comparison of transfer versus retention. |

The claim combines several outcomes. The five citations serve different purposes. Only 12 directly compares transfer with retention for mortality here. The effect among people whose transfer decision actually changes after training remains unknown. A [separate Medicare analysis](https://pubmed.ncbi.nlm.nih.gov/36829289/) found higher 30-day mortality at level I centres overall, with no statistically clear difference after prehospital adjustment in the ambulance subgroup. That too compares destinations and cannot settle whether transferring would help an individual.

## Reference 13 has a broken patient count

The [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/26713975/) reports 211,504 people and 79,123 readmitted. In the [archived manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC4767566/), Table 1 gives 141,494 without readmission. Those groups exceed the cohort by **9,113**. Five separate blocks in the body (age, sex, race, injury severity and mechanism) instead sum to **209,363 = 139,040 + 70,323**. The caption restricts the sample to index survivors, yet an outcome row includes 5,094 index deaths, 21 in the readmitted column.

Subtracting 14,086 one-year deaths from 79,123 readmitted leaves 65,037. Table 2 analyses 55,638 surviving readmitted people. Its own caption flags the mismatch. Even substituting 70,323 leaves 56,237, still 599 above Table 2. The Results describe 70% versus 63% female. Table 1 reports 56.23% versus 45.20% female. The quoted percentages match the White row after rounding. The manuscript and journal tables may differ. These observations do not identify the correct underlying data or invalidate a fitted model by themselves.

The bigger problem for reuse is choosing the wrong row. In Table 3 the adjusted odds ratio for 30-day readmission is **0.89 (0.87–0.92)** after direct transport and **0.95 (0.89–1.02)** after secondary transfer, each versus no trauma centre care. The latter interval includes one. This is no test of the difference between the two coefficients. Selection on survival also changes the clinical question. A summary of direct transport among survivors cannot stand in for the effect of secondary transfer on death or readmission.

## When the clinician and the policy change together

A [three-tier trauma study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3673816/) compared emergency physicians under a new system with trauma surgeons under the previous one. Provider, era and escalation arrangements changed together. The authors report a 3.6-fold discharge probability. There are two separate checks.

1. Table 1 gives 113 surgeon and 130 emergency cases. The disposition cells account for 112 and 129. One discharge and one admission are unallocated. Assigning them either way gives crude discharge risk ratios **2.32–2.44**. The association survives this discrepancy.
2. Table 4 specifies a complementary log-log link. If 3.641 is the exponentiated provider coefficient, it multiplies −log(1−p). The transformed probability is **1−(1−p)^3.641**. Its ratio to baseline is 3.41 at 5%, 2.78 at 20% and 2.11 at 40%. The log-scale interval reproduces the reported Wald statistic within rounding (26.88 vs 26.865). A separately standardised risk ratio would require predictions and a reference population. None is supplied with the table. The crude ratio is a different calculation.

The adjusted model used 232 cases. No individual probabilities were recovered. Distinct clinical cultures, changing policy, case mix and secular trends can all produce these observations. Even perfect accounting would leave that ambiguity.

[Broader screen](readmit.md) · [Source checks](transfer_check.py) · [Lean count bounds](Transfer.lean) · [Model checks](test_readmit.py)
