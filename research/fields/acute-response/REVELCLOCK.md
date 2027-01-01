# How can symptom deterioration take 22 months when median survival is 10 months?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FREVELCLOCK.md). Please use public evidence only.

In REVEL, follow-up for symptoms ended about a month after stopping study medication. Survival follow-up continued. The median time to recorded symptom deterioration on ramucirumab plus docetaxel was **22.34 months**. Median overall survival was **10.51 months**. The first figure cannot describe how long half the patients remained alive without deterioration.

## What reached the assessors?

The [registry's fifth outcome](https://clinicaltrials.gov/study/NCT01168973?tab=results) reports [maximum symptom improvements](LCSSGAP.md). The [quality-of-life paper](https://pubmed.ncbi.nlm.nih.gov/26898621/) instead leads with time to deterioration, defined by a 15 mm increase. It reports roughly 70% censoring and suggests that adding ramucirumab did not impair quality of life. The six-symptom hazard ratio was 0.93 (95% CI 0.75–1.15). That interval leaves room for faster as well as slower deterioration.

[IQWiG A16-11](https://www.iqwig.de/download/a16-11_ramucirumab_extract-of-dossier-assessment.pdf#page=32), tables 8, 14 and 15, carries the same hazard ratio and interval into its assessment. It judged the symptom result at high risk of bias and found no demonstrated additional symptom benefit. It treated the six items as symptoms and rejected the broader interpretation of the scale as a validated health-related quality-of-life measure. The study separately showed an overall survival advantage (HR 0.86, 95% CI 0.75–0.98).

| REVEL, both arms on docetaxel | Ramucirumab | Placebo |
|---|---:|---:|
| Randomised | 628 | 625 |
| Deaths recorded | 428 | 456 |
| Symptom deterioration events | 180 | 178 |
| Median overall survival, months | 10.51 | 9.13 |
| Median time to symptom deterioration, months | 22.34 | 9.17 |
| Minimum censored by the symptom median | 268 | 269 |
| Minimum recorded deaths without a recorded symptom event | 248 | 278 |

The last row assumes common participant sets within arms across the two analyses. Even if every recorded deterioration occurred in someone who died, subtraction leaves at least 526 deaths across arms without a recorded deterioration. This cannot tell us how those people felt, why follow-up ended, or how many died before a given month. The two lower-bound rows can overlap.

## What can be proved without individual event times?

[RevelClock.lean](RevelClock.lean) encodes an ordinary unweighted Kaplan–Meier curve. Everyone starts at risk, events at tied times precede censorings, and nobody re-enters. After d events and c censorings, r people remain. The survival estimate S satisfies S ≥ r/(r+d) when the denominator is positive. Putting all censorings first makes the remaining events have the greatest possible effect.

At S ≤ ½, r ≤ d. Thus c ≥ N − 2d ≥ N − 2D, where D is the final event count. The two arm examples use only N and D from table 15. This assumes a conventional Kaplan–Meier median with the reported analysis population entering at time zero, counting any baseline exclusions as time-zero censoring. The proof checks this conditional bound and the separate overlap inequality. It does not verify trial records or independent censoring. Checked with Lean 4.37.1 and Std.

For the patient question one could count the first of deterioration or death. For every fully observed trajectory this time is at most survival, so its population median cannot exceed the survival median. The two marginal medians cannot recover that composite. Individual follow-up and a rule for unobserved symptoms after stopping therapy are needed.

## Did the endpoint change the decision?

[NICE TA403](https://www.nice.org.uk/guidance/ta403/resources/ramucirumab-for-previously-treated-locally-advanced-or-metastatic-nonsmallcell-lung-cancer-pdf-82604541080005#page=18), sections 3.32–3.34, challenged pooling on-treatment EQ-5D utilities across arms given baseline differences. Using arm-specific changes increased the incremental cost per quality-adjusted life year in that comparison. Other modelling changes moved it down. The committee's preferred full-population estimate was about £177,000 per QALY, well above its usual £20,000–£30,000 range. NICE did not recommend the combination for this indication in that appraisal.

We found no evidence in those assessments that aggregating separate symptom peaks drove the recommendation. The concrete issue is how a trial with different observation periods for survival and symptoms supports claims about lived time. The assessments expose that gap more clearly than the paper's abstract.
