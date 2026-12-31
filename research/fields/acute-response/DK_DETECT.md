# Can a depression severity score identify who has depression?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDK_DETECT.md). Please use public evidence only.

**At least 29 of 46 referrals classified as having no depression at interview must have scored 21 or higher on the referral questionnaire.** That is the lower boundary for mild depression on a widely used interpretation of the Major Depression Inventory (MDI). This bound follows from published group summaries alone.

## What the original validation established

The [Danish cluster trial, reference 26](https://pmc.ncbi.nlm.nih.gov/articles/PMC8105936/) points to [Bech and colleagues](https://pubmed.ncbi.nlm.nih.gov/26242577/). Their two studies enrolled patients whose major depression had already been verified by interview. They calibrated severity against clinical ratings. Following severity in that population cannot by itself validate a rule for deciding who has depression among new referrals.

The distinction matters for software. An MDI total discards which symptoms occurred together. The inventory's diagnostic algorithm separately requires specific core and accompanying symptoms. A system that uses the first severity threshold as a diagnostic switch has silently changed the clinical question.

## What the trial compared

GP practices were randomised to systematic MDI use on suspicion or usual assessment. Doctors supplied scores for 89% and 84% of included cases respectively. Table 2 reports interview confirmation for 203/244 systematic referrals (83%) and 237/256 usual referrals (93%). Few suspected cases subsequently judged negative by GPs were referred, preventing reliable estimation of sensitivity. The two selected referral pools cannot establish which strategy found more of all affected patients. This comparison supplies no estimate of benefit from treatment.

## How much disagreement is unavoidable?

Table 3 presents 427 paired observations, combining arms. Consider an automated rule that assigns four ordered categories from the total alone. Compare it with the study's MINI interview plus ICD-10 assessment, usually within a week of referral.

| Interview category | n | Mean ± SD | Score band tested | Minimum outside band |
|---|---:|---:|---:|---:|
| No depression, including other diagnoses | 46 | 30.2 ± 7.9 | 0–20 | 29 |
| Mild | 58 | 26.4 ± 7.3 | 21–25 | 5 |
| Moderate | 164 | 31.5 ± 6.9 | 26–30 | 12 |
| Severe | 159 | 36.0 ± 5.7 | 31–50 | 0 |

At least **46/427 (10.8%)** must disagree using these bands. Even allowing all 24,804 ordered triples of thresholds from 0 through 51, including empty bands, **every rule disagrees on at least 19/427 (4.4%)**. These are conservative floors. The actual best rule and error rate remain unknown. The bounds using means alone are 32 and 10 respectively.

These are disagreements between measurements at different times in a selected referral sample. A person could have substantial distress from another condition. Symptoms could change. The interview can err. Neither the GPs nor the validation authors are assumed to have used this hypothetical shortcut. No population false-positive rate follows.

## Checking the bounds

Assume standard integer MDI totals from 0 to 50 and ordinary unweighted means and SDs rounded to the nearest tenth. For the first row, a score at or below 20 contributes at least 256 squared units of distance from 36. The sum of squared distances is at most 46 × (7.95² + 5.85²), strictly less than 18 × 256. At most 17 scores can be below 21. [Lean](DkDetect.lean) proves the count given that distance ceiling. The translation from the printed moments to the ceiling uses the variance identity and allows either sample or population SD.

[Python](dk_detect.py) checks Tables 2 and 3 against the optional PMC8105936 JATS XML and searches every threshold triple using integer arithmetic. For each proposed band [l,h] it takes the strongest of three lower bounds.

* A mean beyond an edge requires enough observations beyond it even if each reaches the extreme score.
* For distance d of the mean outside the band, the one-sided Chebyshev inequality forces at least a fraction d²/(variance + d²) outside.
* The quadratic (score − l)(score − h) is nonpositive inside and bounded above by its larger endpoint value on 0–50. Its sum equals n times the empirical variance plus n times the quadratic at the mean. A positive lower bound on that sum therefore forces some scores outside.

All bounds allow the full rounding interval. The script uses the smaller sample-based variance contribution for the third bound and the larger population-based ceiling for the second. The marginal minima need not be jointly attainable.

For clinical teaching, retain the original purpose of a validated scale whenever its cutoffs are quoted. See also [what happened after discordant assessments in Hong Kong](HK_ROUTE.md).
