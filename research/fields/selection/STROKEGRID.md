# Which patients would benefit from CBT?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FSTROKEGRID.md). Please use public evidence only.

[Lin and Yu](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2025.1722447/full) define response as a reduction of at least half in PHQ-9. Their prediction exercise includes only the 120 CBT recipients. The reported stratified 70/30 split leaves 36 test cases. The paper acknowledges the retrospective design and need for validation. The following checks are independent of the [bibliographic findings](BIB25.md).

## What the figures show

* [Figure 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12815784.1/fpsyt-16-1722447-g001.jpg). A shows PHQ-9 change by group. The caption describes baseline cognition. B shows a lower median baseline PHQ-9 among responders, despite the prose describing higher severity as favourable. The boxplot extends below the stated diagnostic cutoff of 10. Screening and baseline might be different visits. C shows an ROC curve and D feature importance. Neither displays the time-to-response comparison described in the caption and Results. The claimed earlier response cannot be read off this figure.
* [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12815784.1/fpsyt-16-1722447-g002.jpg). The prose calls self-efficacy significant. The plot gives 1.01 (0.90–1.12) and marks it nonsignificant. PHQ-9 is 0.55 (0.42–0.67). If response is coded 1, higher scores predict lower odds. Reverse coding could change this interpretation. The plot's significance status for self-efficacy survives either coding.

## Does the plotted ROC match a reported model?

[Pixel check](strokegrid.py) uses the original PMC JPEG, hashed before extraction. The staircase descends even though the horizontal axis says 1 − specificity. Interpreting it as specificity, consistent with the descending diagonal, gives the printed area. Under the assumption of an ordinary unweighted empirical curve from the 36 test patients, only an 18/18 split aligns both axes of all seven horizontal runs within two pixels of the tick calibration.

The widths in units of 1/18 are 2, 4, 4, 4, 2, 1, 1. The corresponding sensitivities in the same units are 18, 17, 14, 13, 11, 8, 3. The area is 245/324 = .75617. At each threshold correct classifications equal true negatives plus true positives. The maximum lies at the right end of a plateau, reaching 27/36. Vertical edges cannot increase that bound.

| Model in Table 2 | AUC | Correct out of 36 implied by accuracy |
|---|---:|---:|
| Logistic regression | .889 | 29 |
| Random forest | .897 | 31 |
| Gradient boosting | .846 | 29 |

The three table AUCs individually fit the rank grid on a balanced sample allowing ties. The curve matches none of them. A separate run, omitted model or figure mix-up could explain it. The graph has no model identifier. No conclusion about intent or the accuracy of unseen predictions follows. An audit needs the figure's provenance and the paired held-out scores, labels and thresholds.

## Why resolving the figure still leaves a treatment question

Suppose 10 people in each of two strata have 7 and 2 successes under CBT. Nine recover without treatment across both strata. If the untreated successes split 0 and 9, treating the higher-scoring stratum yields 16 successes versus 2 for treating the other. If they split 9 and 0, the totals become 7 versus 11. Identical treated response rates and aggregate untreated recovery allow opposite allocation decisions. These are constructed counts, separate from the paper. [Lean](Real.lean) checks the general integer construction in StrokeResponse.policyReversal.

A practical evaluation would compare the two treatment options within each predicted stratum under credible allocation assumptions and track outcomes important to patients beyond the binary symptom threshold. The retrospective control arm supplies no automatic guarantee of exchangeability.
