# Did randomization show that antidepressants saved lives after acute coronary syndrome?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDEPACS.md). Please use public evidence only.

The [2023 US chronic coronary disease guideline](https://www.jacc.org/guidelines/doi/10.1016/j.jacc.2023.04.003), section 4.2.2, supporting text for recommendation 1, says “Patients randomized to antidepressants had significantly lower all-cause death than those not receiving treatment.” The word *randomized* describes how patients entered one arm. It does not describe how the investigators formed the comparison that produced the significant mortality result.

## Follow reference 2

The [DEPACS cohort report](https://pubmed.ncbi.nlm.nih.gov/31907104/) follows 1,152 people. Of these, 651 screened negative and 55 screened positive without a depressive disorder diagnosis. The remaining 446 had a depressive disorder.

* Investigators randomized 149 to escitalopram and 151 to placebo.
* Another 146 were ineligible for the trial or declined. They received conventional cardiac treatment only.

In the [post-hoc comparisons following Table 3](https://www.cambridge.org/core/journals/psychological-medicine/article/longterm-cardiac-outcomes-of-depression-screening-diagnosis-and-treatment-in-patients-with-acute-coronary-syndrome-the-depacs-study/CBCBE0D2B6D073099D554E95CBE9A9E7), **both the escitalopram and placebo arms had significantly lower all-cause mortality than the medical-treatment-only group**. Trial eligibility, willingness to participate, contact with staff and other differences could matter. The comparisons cannot separate those explanations. They do not establish a protective placebo effect either.

## Keep the comparator fixed

The [randomized report](https://pubmed.ncbi.nlm.nih.gov/30043065/) describes the same 300 trial participants. Counting both papers as independent drug trials would duplicate the evidence.

| Endpoint | Escitalopram | Placebo | Hazard ratio (95% CI) | Published P |
|---|---:|---:|---:|---:|
| Death, myocardial infarction or percutaneous coronary intervention | 61/149 | 81/151 | 0.69 (0.49–0.96) | .03 |
| Death from any cause | 31/149 | 37/151 | 0.82 (0.51–1.33) | .43 |

The primary composite favoured escitalopram. Mortality alone remains uncertain. [Integer reconstruction](depacs.py) gives unique counts from the one-decimal percentages. Two-sided Fisher tests on the crude tables give .0288 and .4915 respectively. These checks ignore event times and do not reproduce the survival analysis.

[Lean](Depacs.lean) checks the logical join across the two endpoints and two comparators. Only the composite against placebo has both randomized allocation and a nominally significant advantage for escitalopram. The proof takes the published comparisons as inputs. It cannot validate their ascertainment or statistical assumptions.

## What should a service take away?

The guideline calls targeted assessment and referral reasonable. It also explicitly acknowledges the negative systematic screening trial. The mortality sentence can be read literally as a cohort comparison, but leaves the nonrandom selection of the comparator invisible. A teaching summary should name the external group and give the placebo comparison alongside it. Removing that sentence alone would not overturn the recommendation.

A separate [US trial of systematic screening](https://pubmed.ncbi.nlm.nih.gov/31633746/) randomized 1,500 people after acute coronary syndrome without a prior depression history. In the enhanced arm, 494 of 499 were screened, 38 screened positive and 28 agreed to stepped care. That is 73.7% of positives and 5.6% of those assigned. Agreement does not tell us who completed treatment. Mean depression-free days were 343.1 with enhanced care, 351.3 with notification alone and 339.0 with usual care (P = .63). The trial found no clear group difference in quality-adjusted life-year change either (P = .98).

A service deciding whether to screen everyone needs this policy comparison. A patient already diagnosed with depression faces a different decision. Neither result establishes what clinicians actually did after reading the guideline. To measure uptake, look for dated changes in referral protocols and completed care, with comparison services and downstream patient outcomes.
