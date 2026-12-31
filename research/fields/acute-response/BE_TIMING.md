# Did an acute remission count enter a long-term depression estimate?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBE_TIMING.md). Please use public evidence only.

A nursing-home trial reported remission in 19 of 42 residents receiving behavioural activation and 6 of 40 controls immediately after treatment. The [review appendix, D.1](https://osf.io/download/gtezd/) prints the same counts in its 36-week row. The trial's six-month graph shows a much smaller difference. Substituting values close to the graph moves one network interval across the null in our reconstruction.

## Which visit?

[BE-ACTIV](https://pmc.ncbi.nlm.nih.gov/articles/PMC4342721/) randomized 23 nursing homes with 82 residents. A two-week baseline preceded ten weeks of treatment. The paper distinguishes immediate diagnostic outcomes (Table 1) from three- and six-month follow-up (Figure 2). Follow-up here means time since treatment ended.

| Source | Behavioural activation | Usual care |
|---|---:|---:|
| Immediate remission, Table 1 | 19/42 (45.2%) | 6/40 (15.0%) |
| [Six months, Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b803/4342721/66a15619018a/geronb_gbu026_f0002.jpg), white bars | about 29% | about 20% |
| Review D.1, total duration 36 weeks | 19/42 | 6/40 |

The review's completion counts of 29 and 28 correspond to [six-month retention](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b803/4342721/aaa1cdfb698f/geronb_gbu026_f0001.jpg). They are not the denominators for the intent-to-treat graph. Missing diagnostic observations carried forward prior status. The graph gives no exact counts. The authors report no statistically significant diagnostic difference at six months.

The [review](https://doi.org/10.1002/wps.20906) sought acute responders without subsequent relapse and also accepted follow-up response closest to 12 months. D.1 labels this row as follow-up response. Neither that label nor the target of sustained response explains the immediate counts. Confirmation would require the extraction record, including any unpublished data and the input actually used in the model.

## Does the discrepancy matter?

Appendix J.7, page 104, separates behavioural activation added to usual care followed by discretionary treatment from other psychotherapies. The comparison below is against standard care. It is a subtype sensitivity analysis, separate from the review's broad primary comparison.

| Analysis | Odds ratio (95% interval) |
|---|---:|
| Published subtype network | 2.24 (1.12–4.49) |
| Reconstruction with appendix counts | 2.24 (1.09–4.59) |
| Illustrative six-month counts of 12/42 and 8/40 | 1.67 (0.82–3.40) |
| Omit this trial entirely | 1.70 (0.73–3.93) |

The illustrative substitution reduces the trial's remission gap from 30.2 to 8.6 percentage points. It does not identify exact follow-up counts or who stayed well. Across 180 scenarios all point estimates still favour added treatment, and all intervals include one. The grid crosses 11–13 versus 7–9 events, five fixed heterogeneity variances (0, 0.1, 0.196, 0.3, 0.4) and four illustrative within-home correlations (0, 0.05, 0.10, 0.20). This is a sensitivity range, not a probability distribution.

As a separate check, the three direct trials report 6/13 vs 1/7, 19/42 vs 6/40 and 45/78 vs 46/83. Direct-only pooling gives 2.10 (0.94–4.67) before substitution and 1.46 (0.66–3.22) afterwards. Neither direct interval excludes one. The fourth behavioural activation arm compares against another active treatment.

## How close is the reconstruction?

[Python](be_timing.py) reads the pinned appendix PDF with Poppler and NumPy. It groups repeated arms within studies and fits 34 treatment categories using inverse-variance log odds, study intercepts and a 0.5 correction within studies containing a zero cell. Each arm receives half the specified between-study variance. At the main review's variance of 0.196, the other 32 subtype odds ratios differ from print by a median 1.65% and maximum 10.86%. We did not recover the authors' exact fit.

The baseline and direct models treat aggregate counts as independent within arms. The grid inflates the sampling variance for this trial only by 1 + (82/23 − 1) times the correlation, using average home size. This cannot reproduce an individual-level clustered analysis or determine which adjustments the review used. Two AI readers checked the source counts and direct calculations. No human review is claimed.

This finding concerns one estimate. It does not establish that the [Dutch recommendation](DUTCH_COURSE.md) depends on this row or that behavioural activation lacks benefit.
