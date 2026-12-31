# What would a suicide screening service gain from a better ranking?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FALERT_CUT.md). Please use public evidence only.

A [2026 review](https://doi.org/10.3389/fpsyt.2026.2006747) brings together two questions a hospital needs answered. Which visits should trigger a review? What happens when the alert appears? Two of its source studies show why a hospital needs the original tables before it can use the answers.

## Who did the predicting?

The review describes a nurses’ advantage at Vanderbilt. Nurses administered the questionnaire. The 30-day attempt score of 0.823 attributed to that screen came from a logistic regression fitted to the answers using five-fold cross-validation. The [original study](https://doi.org/10.1001/jamanetworkopen.2022.12095) also evaluated the clinical colour rule separately. The comparison tells us how much information the questions carried under a particular scoring procedure. It cannot establish how well nurses would rank those patients themselves.

Adding historical records raised AUROC from 0.823 to 0.874–0.887. The record model alone scored 0.729. AUROC measures ranking across thresholds. A service has to pick one.

## How many visits would trigger a response?

Of 120,398 index visits by 83,394 adults, 205 had a documented attempt within 30 days. These are visit counts. We reconstructed the following ranges from [Table 3](https://www.suicideinfo.ca/wp-content/uploads/2022/07/20220569-Integration-of-Face-to-Face-Screening-With-Real-time-Machine-Learning.pdf#page=9).

| Published cutoff | Questionnaire regression, event visits flagged | Combined models, event visits flagged | Questionnaire flags overall | Combined flags overall |
|---|---:|---:|---:|---:|
| >90 | 157 | 159–163 | 28,944–29,063 | 11,999–12,122 |
| >95 | 150 | 144–155 | 5,980–6,099 | 5,974–6,224 |
| >99 | 50 | 43–50 | 1,205–1,234 | 1,185–1,312 |

At >90 the combination looks useful. It flags at least 16,822 fewer visits while capturing at least two more event visits. The percentile labels conceal a substantial difference in workload. The questionnaire regression has only 76.0% specificity there. The table alone cannot explain why.

At >95 the combined range crosses the questionnaire result. At >99 the authors explicitly acknowledge the best combination ties the questionnaire regression. Compared with records alone (24 event visits), even the lowest combined count gains 19. A hospital starting with records alone faces a different decision from one already scoring the questionnaire.

The [calculation](alert_cut.py) assumes pooled visit counts, nearest-tenth percentage rounding and a common denominator. It intersects the sensitivity, specificity and positive predictive value constraints. Combined ranges are conservative outer bounds because the table does not pair model-specific extrema. These are neither confidence intervals nor equal-capacity comparisons.

[Lean](AlertCut.lean) verifies the strict cutoff count bound and a limit on inference. Two models each catching 50 of 205 could share anywhere from zero to all 50 detections on those margins alone. To compare actual allocation, request the paired discordant counts at the same number of available assessments, accounting for repeat visits. The observed outcomes also reflect care already delivered.

## What happened after the alert?

In its clinical utility results the review says clinicians conducted assessments in 42% versus 4% of encounters. Its study table identifies the decision endpoint. [Walsh et al., Figure 3](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2828654) lets us check both stages in a separate randomized trial.

| Endpoint | Interruptive alert | Passive alert | Crude difference per 100 encounters |
|---|---:|---:|---:|
| Decision to screen | 121/289 | 12/307 | +37.96 |
| Documented assessment | 63/289 | 11/307 | +18.22 |

The review's wording more than doubles the apparent absolute gain if a reader takes the outcome to be documented assessment. Undocumented conversations remain unknown. Both arms had model support. This trial establishes that changing the interface changed recorded decisions. It cannot tell us how many attempts the Vanderbilt ensemble would prevent.

For the next audit, link the score used in practice to the alert, assessment, subsequent care and patient outcome within the same service. Keep the [alert trial](ALERT_PATH.md) and [veterans’ outreach programme](REACH_FLOW.md) separate until there is evidence connecting those steps.
