# Who survived without recurrence and could swallow after radiotherapy?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMRLN.md). Please use public evidence only.

The [five-year BMJ report](https://doi.org/10.1136/bmj-2025-086050) found less dysphagia after sparing the medial retropharyngeal nodal region in nasopharyngeal cancer. We reproduced the five-year local relapse-free survival estimates and the swallowing counts. We then asked how many of **all 568 randomised people** were alive without recorded recurrence anywhere through 60 months and had a favourable late swallowing grade.

## The choice of acceptable impairment matters

| Maximum dysphagia grade allowed | Sparing, of 285 | Standard, of 283 | Possible difference in percentage points |
|---|---:|---:|---:|
| 0 | 161–174 | 146–159 | +0.31 to +9.46 |
| 1 | 196–209 | 186–199 | −1.55 to +7.61 |
| 2 | 205–218 | 213–226 | −7.93 to +1.23 |

At grade zero, even assigning every unresolved outcome against sparing leaves a small observed advantage. Allow mild symptoms and either ranking fits. The ranges assign the 13 unresolved people per arm every possible success status. They cover missing information in this sample only. Sampling variation could easily exceed the narrowest difference.

We counted death or first failure by 60 months in 66 versus 54 participants. Another 11 versus 10 were censored earlier. Among those followed without failure through 60 months, two versus three lacked grades. All 206 versus 216 graded participants met the time criterion. Grade ≥1 affected 45 versus 70. Late grades need not reflect function exactly at month 60 or across the entire period.

## Which failures count?

The authors explicitly censor a local analysis at an earlier regional or distant failure. That rule answers a narrower question than staying alive without **any** recurrence. We took the earliest of the three site-specific survival times and overall survival, counting an event on any tied clock. The resulting full-follow-up event indicator agreed with the union of the three raw relapse flags and death in all 568 records.

| Kaplan–Meier estimate from the updated workbook | Sparing | Standard | Difference in points (approximate 95% interval) |
|---|---:|---:|---:|
| Local, 36 months | 94.62% | 95.53% | −0.91 (−4.60 to +2.79) |
| Any site or death, 36 months | 83.97% | 86.52% | −2.55 (−8.41 to +3.31) |
| Local, 60 months | 89.16% | 90.64% | −1.48 (−6.75 to +3.79) |
| Any site or death, 60 months | 76.36% | 80.70% | −4.34 (−11.15 to +2.46) |

The [original analysis](https://doi.org/10.1136/bmj-2022-072133) reported 95.3% versus 95.5% at three years. Our later data cut gives a different first estimate. We cannot attribute the difference without both freezes. The original eight-point non-inferiority margin belongs to the three-year **local** endpoint. The wider endpoint's interval crosses −8. Transferring that margin would require a separate clinical justification. Our exploratory intervals use independent-arm Greenwood variances and a normal approximation, assuming non-informative censoring for each analysis.

**One coding question remains.** Of 41 deaths without a local endpoint event, 40 had an earlier competing failure at the local censoring time. One had no recorded recurrence and was censored at death despite the stated all-cause death rule. Counting it lowers the sparing estimate at five years from 89.16% to 88.77%. It leaves three years unchanged. A source-date or adjudication check could resolve this.

## Three views of swallowing

Eight of 26 participants with aspiration on videofluoroscopy had grade zero dysphagia. Among 284 questionnaire respondents, 100 reported a nonzero swallowing score despite grade zero. A positive score need not indicate clinically important impairment. The measures cover different phenomena and may have been taken at different times.

Among the same 57 versus 50 people with all three measures, grade ≥1 occurred in 9 versus 24, aspiration in 7 versus 14 and mean symptom scores were 9.94 versus 23.50. All favour sparing in this selected subset. Selection after treatment limits causal interpretation.

A distribution check found a five-year score of 16⅔ in 2/147 versus 49/137 respondents. At baseline the counts were 7 versus 9. The released five-year scores reconcile with baseline plus change for every respondent. Without item responses we cannot distinguish an effect on symptom patterns from differences in scoring. The frequency alone does not establish a data error.

[Aggregate checker](mrln.py) for [Ma and Mao, MRLN-sparing Radiotherapy Trial v1](https://doi.org/10.17632/vvnswtgdz8.1), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Our analysis verifies the workbook digest, uses months and status 1 for events, maps arms by published sizes and checks the linked outcomes. Only code and aggregate results are shared.
