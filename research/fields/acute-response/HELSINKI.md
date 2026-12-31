# Which Helsinki patients support the return-to-work review?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHELSINKI.md). Please use public evidence only.

The [review's sample statement](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=19) restricts mixed cohorts to employed participants with depression. Its [Knekt table](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=92) lists 161 people with depressive disorder among 326 randomized. The [forest plots](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=169) cannot all describe that subgroup if their totals count people in their assigned arms.

| Follow-up | Outcome | Short psychodynamic | Long psychodynamic | Solution per comparison | Minimum excess over 161 ignoring solution |
|---|---|---:|---:|---:|---:|
| 12 months | Symptoms and work, each |91|115|45|45|
| 5 years | Symptoms and work, each |79|106|39|24|
| 12 months | Absence |34|38|13|0|
| 5 years | Absence |23|29|13|0|

[Lean](Helsinki.lean) bounds the number outside a capped subgroup in disjoint arms. It cannot establish whether the cap, sample description or denominators are wrong. Do not sum visits, outcomes or repeated comparator entries. If split equally, absence totals of 98 and 78 fit the cap. That alone cannot establish eligibility. The [earlier same-trial flow diagram](https://www.vvpt.be/files/publicaties/knekt-et-al-2008.pdf#page=6) records 91, 115 and 89 in the full cohort at 12 months, consistent with rounding half the comparator up to 45.

## Does the apparent separation survive a change of scale?

[Table 3](https://www.vvpt.be/files/publicaties/knekt-et-al-2008.pdf#page=8) gives 12-month Beck scores as means (standard errors) of 9.6 (.97), 12.5 (.87), 10.6 (1.02) in the arm order above. Analysis 9.4 gives means (standard deviations) 9.5 (1), 12.6 (.9), 10.7 (1). All three dispersions match the earlier standard errors to one decimal. The means differ slightly. The review cites the [2013 report](https://pubmed.ncbi.nlm.nih.gov/22563790/), whose full table remains unverified.

| Against solution, lower favours psychodynamic | Earlier report, BDI points (95% CI) | Review, standardized (95% CI) | Hypothetical standardized (95% CI) |
|---|---|---|---|
| Short | −0.7 (−3.2, 1.9) | −1.19 (−1.58, −0.81) | −0.13 (−0.48, 0.23) |
| Long, earlier contrast reversed | 2.0 (−0.5, 4.4) | 2.04 (1.62, 2.45) | 0.20 (−0.15, 0.54) |

[Python](helsinki.py) reproduces both review intervals, then multiplies each reported dispersion by the square root of its full arm count at follow-up while retaining review weights within each comparison via the published sample sizes. This assumes ordinary independent means for illustration. Model-based standard errors do not generally recover raw SDs this way. Compare zero inclusion across columns. No corrected effect or treatment recommendation follows. Check the five-year report and extraction correspondence before attributing a unit error.

## What was delivered?

The review assigns a transference-based account of conflict resolution to solution-focused therapy. The [trial methods](https://www.vvpt.be/files/publicaties/knekt-et-al-2008.pdf#page=2) give that description to short psychodynamic therapy and describe solution-focused work through goals and resources. This affects interpretation of the comparator. It does not establish that numerical arm labels were exchanged.

## How many patients could have remitted?

[Analysis 9.4.2](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=170) lists a 12-month long-term psychodynamic arm with n = 115, mean BDI 12.6 and SD 0.9. Under a raw-score interpretation, **at most six** integer totals could be below 10. [Figure 2 of the earlier trial report](https://www.vvpt.be/files/publicaties/knekt-et-al-2008.pdf#page=10) shows roughly 37% below 10 on the dotted curve at month 12 among those initially scoring at least 10. The LPP row lists 94 there. Even assigning all six to those 94 gives only 6.4%.

This comparison would rule out a common raw dataset if the 94 are nested in the 115 and the plotted percentage is a raw fraction. The [statistical methods](https://www.vvpt.be/files/publicaties/knekt-et-al-2008.pdf#page=4) describe model-adjusted prevalences and means. We cannot read a count off the graph or establish a literal contradiction between adjusted estimates. The magnitude of the gap calls for checking what the SD column actually contains. If the six-person bound fails on individual data, at least one raw-input assumption fails. That would still leave several possible explanations.

[Lean](HelsinkiBound.lean) checks the upper bound for all lists of 115 integer totals in 0–63. Allow both rounding boundaries, 12.55 to 12.65 and sample SD at most 0.95. The sum must be 1444–1454. Each integer x contributes a nonnegative (x−12)(x−13), at least 12 for x below 10. Seven would require at least 84, beyond the second-moment budget at every possible sum.

[Python](bound.py) independently constructs six scores of 9, 17 of 12 and 92 of 13, yielding mean 12.6435 and sample SD 0.9290. Seven require SD at least 0.9840. Even allowing fractional scores, each value below 10 consumes over 2.55² of at most 114 × 0.95² total squared deviation, giving a conservative upper limit of 15 (16.0% of 94). The construction is synthetic. No individual records were recovered.

## What changed between editions?

[2014 text](https://dianacuervophd.com/wp-content/uploads/2019/08/Reviews-et-al.-2014-Interventios-to-improve-return-to-work-un-depressed-people-Review-1.pdf#page=24) and [plots](https://dianacuervophd.com/wp-content/uploads/2019/08/Reviews-et-al.-2014-Interventios-to-improve-return-to-work-un-depressed-people-Review-1.pdf#page=118), compared with [2020 text](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=28) and [plots](https://pure.rug.nl/ws/files/190919029/Nieuwenhuijsen_et_al_2020_Cochrane_Database_of_Systematic_Reviews.pdf#page=169). [Numeric check](history.py) matches 12 of 12 Knekt contrasts after accounting for reordered outcomes. All six arm inputs and three output numbers per contrast agree at printed precision. The editions are dependent evidence.

* **One-year sick leave.** The 2014 authors kept therapies separate, reporting an advantage for solution-focused over long psychodynamic therapy (SMD 1.16, 95% CI 0.49 to 1.83) and an inconclusive short comparison. Their paragraph gives 97% inconsistency. Recalculating from the absence rows gives 72.9%, as in 2020. The update combines the two comparisons and reports 0.70 (−0.19 to 1.59). That broader question no longer tells a reader which individual comparison excluded zero. The split comparator calculation reproduces the review, without resolving dependence or SD provenance.
* **Five-year sick leave.** The 2014 prose assigns −4.61 to short therapy and −0.91 to long. Plot 8.1 assigns them the other way round. The prose gives 99% inconsistency against 96% in the plot. In 2020 the labels and 96.2% agree with the rows.
* **Five-year symptoms.** The 2014 plot 8.2 pools the two estimates (−1.85, −2.99 to −0.72). The 2020 authors decline pooling at 92.4% inconsistency. Their text gives the two sickness-absence effects and intervals in place of the symptom results. Both symptom intervals still exclude zero under the submitted inputs. The magnitude and outcome attribution change here, not the sign.

## A guideline that used another route

The [New York workers' compensation guideline, effective May 2022](https://www.wcb.ny.gov/content/main/hcpp/MedicalTreatmentGuidelines/DepressionMTG2021.pdf#page=28) permits short psychodynamic therapy as first line. Its [psychodynamic table](https://www.wcb.ny.gov/content/main/hcpp/MedicalTreatmentGuidelines/DepressionMTG2021.pdf#page=344) and [problem-solving table](https://www.wcb.ny.gov/content/main/hcpp/MedicalTreatmentGuidelines/DepressionMTG2021.pdf#page=359) both include Knekt 2004. The tables put 367 participants under an RCT label. The [investigators](https://pubmed.ncbi.nlm.nih.gov/21871667/) distinguish 326 randomized across three therapies from 41 self-selected for psychoanalysis. Only three of six possible arm pairs inherit randomization. The two brief therapies were randomized, so the distinction does not invalidate their comparison.

The guideline reports 48% and 42% BDI reductions with p = 0.65, a different summary from Cochrane's standardized endpoint contrast. The two appearances index one trial under different therapies. No evidence here establishes numerical double counting, adoption of Cochrane's suspect figures or a changed clinical recommendation. Guideline PDF SHA-256 d2bf58d374514e89a8ad91abb443f5b88d6f02f061b69539483a77438824302f.

[How does additional care change ten-year remission?](TEN_YEAR.md)
