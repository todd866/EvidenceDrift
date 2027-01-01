# The same response label, different counts

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNICE_BRIDGE.md). Please use public evidence only.

[The NICE clinical evidence workbook B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871) resolves one question about [Laakmann 1988](NICE_FULL.md). Row 355 of Primary endpoint outcomes records CGI-I scores 1–2. The [Lancet workbook](https://doi.org/10.17632/83rthbp8ys.2) describes the same broad improvement category. The two extractions still differ by **24 fluoxetine and 20 amitriptyline responses**. We cannot attribute the discrepancy to choosing different scales.

| At five weeks | Fluoxetine | Amitriptyline |
|---|---:|---:|
| Randomised in both sources | 63 | 65 |
| NICE completers | 36 | 43 |
| NICE responses | 31 | 37 |
| Lancet workbook responses | 55 | 57 |

The latter counts exceed the NICE completer totals. That rules out a simple count of responders among those completers alone. Earlier observations, different populations or extraction errors remain possible. The Lancet response denominator field for completers plus imputation is missing. Its continuous Hamilton endpoint counts match the NICE completer totals exactly. NICE explicitly credits Cipriani for the continuous scores. This is evidence of shared sourcing for that outcome, without establishing where either binary count came from. The [publisher extract](https://www.cambridge.org/core/journals/the-british-journal-of-psychiatry/article/abs/fluoxetine-vs-amitriptyline-in-the-treatment-of-depressed-outpatients/9C2323F9B22A23877E0DE5ED2AA728C1) did not resolve the counts.

## Which change moves the pooled estimate?

Hold the other 24 secondary-care comparisons in [Figure 58](https://www.nice.org.uk/guidance/ng222/evidence/a-service-delivery-pdf-11131004414#page=236) fixed. Substitute the trial log risk ratio and its inverse-variance weight separately. These hybrids isolate the arithmetic and would not serve as independent clinical estimates.

| Laakmann estimate | NICE weight | Recomputed weight |
|---|---:|---:|
| NICE | 0.9324 | 0.9183 |
| Lancet workbook | 0.9388 | 0.9500 |

The new weight amplifies whichever result it multiplies. With the original estimate it moves the pooled result away from equal response. With the new estimate it moves it towards equality. Averaging the two substitution orders on the log scale allocates +0.02040 to the estimate and −0.00172 to the weight. This attribution depends on convention.

## Wider check across two-arm studies

The [script](nicebridge.py) compares B1 with GRISELDA V2. It requires a unique two-arm match in both directions using the leading author and year, duration, normalised drug names and randomised arm sizes. It ignores citation suffixes and uses no response information for linkage. It aligns by drug, retains numeric counts and rounds the Lancet counts to whole people. The spelling Laakman versus Laakmann excludes the motivating example from the automatic screen.

Of 72 candidate matches, 15 lacked numeric response counts in at least one source. Among the remaining 57:

* 24 differed in at least one arm. Fifteen differed by at least five responders in an arm.
* 13 of 43 with the same recognised scale family differed. Threshold inclusivity, visit, version and missing-data handling may still differ.
* 14 changed the between-arm response-rate difference by at least five percentage points. Six reversed its direction. None of those six crossed the two-sided 95% log risk ratio threshold.
* The sole threshold crossing was Khan 2007 (B1 row 333, GRISELDA rows 339–340). NICE uses MADRS and the workbook uses HAMD. Escitalopram versus duloxetine gives 83/140 versus 62/138 in NICE and 61/140 versus 52/138 in the workbook.

These are exploratory, unadjusted single-trial comparisons. No claim is made that NICE ran those individual tests. The matching rule selects a narrow subset of the literature and can miss aliases or confuse reports. The counts measure extraction differences in that subset. They do not estimate an error rate. The script prints linked row numbers for review and uses the adjacent [NICE plot transcription](nicepairs.py).
