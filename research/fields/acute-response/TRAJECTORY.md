# How many citations actually compare admission with discharge?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTRAJECTORY.md). Please use public evidence only.

The [2025 scoping review](https://www.mdpi.com/2227-9032/13/15/1868) juxtaposes decreases at discharge with null findings and partial persistence. Here is every citation in that passage before its separate outpatient sentence. Count the time of measurement and the experience being rated separately. This is a citation audit of one passage, with no numerical pooling by the reviewers.

| Reference | Review grouping | Evidence located |
|---|---|---|
| [94 Del Vecchio](https://www.cambridge.org/core/journals/european-psychiatry/article/p596-influence-of-clinical-and-sociodemographic-features-among-patients-in-psychiatric-wards-on-level-of-perceived-coercion/08FD2EFE05552B457C59A2B66DFE45C0) | Decrease | Conference abstract selects high initial coercion and reports reduction at three months, 1,997 reassessed of 2,815. Discharge timing unspecified. Regression to the mean is possible. |
| [116 Gowda](https://pubmed.ncbi.nlm.nih.gov/27520892/) | Decrease | Pilot abstract reports 3.72 to 1.77 around admission and discharge, 83 assessed then 75 reassessed. |
| [124 Gowda](https://pubmed.ncbi.nlm.nih.gov/29857265/) | Decrease | Admission and discharge windows match. 200 then 182. See test audit below. |
| [41 Lidz](https://doi.org/10.1176/ajp.155.9.1254) | No significant change | Interviews within 48 hours and an analysis of predictors of admission experience. No repeated patient coercion contrast located in the full text. |
| [43 Gardner](ADMISSION_FLOWS.md) | No significant change | Paired test supports a nonsignificant mean difference when recalling admission weeks after discharge. Individual movement survives. |
| [60 Bonsack](https://pubmed.ncbi.nlm.nih.gov/15936078/) | No significant change | Swiss cross-sectional inpatient survey. Its abstract gives no paired test. |
| [65 McKenna](https://pubmed.ncbi.nlm.nih.gov/16412508/) | No significant change | Matched outpatient comparison indexed as cross-sectional. No inpatient trajectory in the abstract. |
| [89 Katsakou](https://pubmed.ncbi.nlm.nih.gov/21272940/) | Half persist | Selected voluntary patients who felt coerced at admission then rated coercion during treatment at one month. The referent changed. |

Two sources directly support the discharge timing. Of the four null citations, one documented a longitudinal null contrast, at a later time. Cross-sectional reports may discuss earlier experiences. That does not supply a prospective change test. Full texts for 60 and 65 would strengthen exclusion. These findings weaken the apparent balance of evidence without establishing a universal decline.

## Can the paired tests in reference 124 be right?

The [accepted manuscript, Table 3](https://www.academia.edu/90920458/Restraint_prevalence_and_perceived_coercion_among_psychiatric_inpatients_from_South_India_A_prospective_study) and [journal text, p. 14](https://www.scribd.com/document/511057240/Restraint-Prevalence-and-Perceived-Coercion-Among-Psychiatric-Inpatientsfrom-South-India) agree on the six paired rows. The instrument has five binary items. For n paired changes in [−5,5] with mean m, their mean square cannot exceed 25. Thus ordinary paired t obeys t²(25−m²) ≥ (n−1)m². [Lean](Trajectory.lean) verifies the six violations given that bound, lowering each mean gap by .01 and raising each absolute t by .005.

| Exposure | Printed n | Before → after | Printed absolute t | Minimum absolute t | Two-sided p if printed t and n were correct |
|---|---:|---:|---:|---:|---:|
| Physical restraint |40|4.77 → 2.27|2.50|3.586|.0167|
| Chemical restraint |116|4.19 → 2.14|2.04|4.792|.0436|
| ECT |29|3.06 → 1.48|1.58|1.750|.1253|
| Isolation |36|4.41 → 2.02|2.38|3.202|.0229|
| Involuntary medication |63|4.47 → 2.15|2.32|4.102|.0236|
| Any restraint |138|4.03 → 2.04|1.97|5.048|.0509|

All six show p < .001. None of the printed t magnitudes could produce that even with infinite degrees of freedom. Their magnitudes resemble raw differences, especially ECT. A misplaced column is plausible. [Python](trajectory.py) also checks smaller paired counts assuming unweighted integer totals and direct rounding. Only chemical restraint admits a candidate (21) passing these necessary checks. The overlapping rows are not independent replications. The last column diagnoses a conflict and cannot replace the reported p values.

## Does the direction survive?

Assume the separate cross-sectional physical-restraint splits cover each wave and that the 182 are drawn from the original 200. At entry 40 exposed and 160 unexposed have means 4.80 and 3.26. Let all 18 losses score five. At discharge even the higher subgroup mean is only 2.27. With rounding, the retained participants' mean decline must exceed 1.14 points. This bound uses neither paired t values nor discharge exposure counts. It depends on the split summaries being accurate. No causal effect of restraint, ECT, medication or hospitalisation follows. The paired counts, actual test statistics and instrument wording at each wave need source verification.

[How a ranking of exposure groups reached advice about clinical choice](ECT_RANKING.md)
