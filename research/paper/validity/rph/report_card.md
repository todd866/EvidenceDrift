# Did patients respond to the number they could see?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Freport_card.md). Please use public evidence only.

The CDC began highlighting singleton births in its fertility report cards. A [2014 working paper by Bingxiao Wu](https://www.econstor.eu/bitstream/10419/123820/1/790810964.pdf) uses the December 2003 redesign to study how clinic demand changed. The new display made a safety outcome more prominent even though a reader could already derive it from existing information.

**The association with multiple births shifted almost identically for the reporting period and for a more recent period absent from that report.** The working paper uses the recent measure to adjust for clinic changes. Comparing the two shifts tests whether the change was detectably larger for the reported vintage, one possible signature of attention to the report.

## Three questions from one regression

Table 4.1 column 2 covers 1,882 clinic-year observations from 2001–06. The model estimates mean utility from market shares. Values below are coefficients in that model, not percentages of patients. Parentheses give clustered standard errors.

| Multiple-birth measure | Before redesign | Change after redesign | Implied later slope |
|---|---:|---:|---:|
| Three years earlier, reported | 0.112 (0.069) | −0.202 (0.093) | −0.090 |
| One year earlier, adjustment | 0.227 (0.097) | −0.200 (0.101) | +0.027 |

1. **Did the slope change?** Both interaction estimates are negative. Their individual absolute Wald statistics are 2.17 and 1.98 using the printed numbers. This supports a change in association.
2. **Was the reported measure's later slope below zero?** The point estimate is negative. Adding the baseline and change requires their covariance for a standard error. The printed margins allow standard errors from 0.023 to 0.163 including rounding. The table alone leaves the 95% interval's relation to zero unresolved.
3. **Was the shift different for the reported measure?** The difference of changes is −0.002. Even in the most favourable rounding and covariance scenario, the absolute Wald statistic cannot exceed 3/7. A two-sided normal test at 5% cannot distinguish these shifts. This does not establish equivalence.

The same analysis of the initial introduction of report cards (Table 3.1, column 2) gives a success-rate shift difference of −0.099 with maximum absolute statistic 1.352, rounded up. The success-rate comparison for the redesign itself remains unresolved. Full results include all 12 implied later slopes and four within-model differences of changes.

## Exactly what is identified

For standard errors s and t the contrast standard error lies between |s−t| and s+t. Perfect positive or negative correlation gives the endpoints, with the order depending on addition or subtraction. Each printed number has rounding allowance 0.0005. The shift difference thus has magnitude at most 0.003 and standard error at least 0.007. [Lean](ReportCard.lean) verifies the covariance inequality and the strict half-unit bound using integer half-thousandths. [Exact rational arithmetic](report_card.py) computes the tighter ratio from the transcribed tables. Bounds are marginal over possible covariance matrices, not joint confidence regions. The test threshold is 1.96. A missing covariance never defaults to zero.

## How far can the result travel?

The two measures may track persistent quality, local knowledge or a common change in clinical practice. Their scales match but their reliability and information channels may differ. The later measure could itself respond to the redesign. Equal shifts are not required under a no-effect model. This additional contrast cannot overturn the paper's other specifications or establish that reporting had no effect. Distinguishing mechanisms would benefit from patient-level timing of report exposure, referrals, treatment starts and repeat cycles, together with provider responses.

The [2019 journal article](https://doi.org/10.1002/hec.3900) reports a preference shift in its abstract. The numerical audit applies only to the 2014 working paper. A [separate study of clinic behaviour](https://www.sciencedirect.com/science/article/pii/S016517652030389X) reports fewer embryos transferred after the format change, especially where clinics faced local competition. This is a distinct potential supply response. The [UK regulator's 2024 survey](https://www.hfea.gov.uk/about-us/publications/research-and-data/national-patient-survey-2024/) found 51% named success rates as an important factor in choosing a clinic and 62% named location. That is self-report in another healthcare system. None of these studies tests exposure to the [specific online advice](clinic_advice.md) audited here.

[What later authors use the report-card study to support](citation_scope.md)
