# How many patients improved, and how many were still being measured?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FKHAN_CHECK.md). Please use public evidence only.

In [57 matched comparisons](NICE_BRIDGE.md), Khan 2007 was the only one where switching review datasets moved our unadjusted response interval across 1. That comparison changed several things at once. The [Japanese regulatory dossier](https://www.pmda.go.jp/drugs/2011/P201100076/79000500_22300AMX00517_K136_1.pdf#page=45) lets us hold the symptom scale and the people counted as responders fixed. **The denominator alone can move the interval across 1.**

## One trial, three questions

[Khan et al.](https://pubmed.ncbi.nlm.nih.gov/17563128/) randomised 278 outpatients. The [registry](https://clinicaltrials.gov/study/NCT00108979) lists MADRS as primary and Hamilton as secondary. The paper's primary outcome was mean change in MADRS. The adjusted difference was −2.42 points (95% CI −4.73 to −0.11) carrying the last observation forward, versus −0.32 (−2.71 to 2.07) among observed cases. The binary response analysis below is separate.

| Week 8 MADRS response | Escitalopram | Duloxetine | Difference in percentage points | Risk ratio (95% CI) |
|---|---:|---:|---:|---:|
| Among those assessed | 82/110 | 62/91 | +6.41 | 1.094 (0.916–1.307) |
| Observed response among everyone randomised | 82/140 | 62/138 | +13.64 | 1.304 (1.034–1.643) |
| Last observation carried forward in the analysis set | 93/136 | 66/126 | +16.00 | 1.305 (1.067–1.598) |

Rows one and three use table 2.7.6.8.21-7. Row two is our sensitivity analysis, counting every missing assessment as failure. All intervals are our unadjusted log-Wald calculations. The dossier gives logistic regression p values of .380 and .011 for rows one and three.

For each arm let p be response among assessed patients and q the fraction assessed. Row two compares products pq. Its difference equals the difference in p times average q (4.63 points) plus the difference in q times average p (9.01 points). **Two thirds of the 13.64 points come from unequal observation rates under this symmetric accounting.** This is arithmetic. It cannot tell us why assessments were missing or what would have happened to those patients. Allowing every missing binary outcome to vary gives bounds of −20.41 to +35.07 points before sampling uncertainty.

Tolerability matters clinically. A measure of staying under observation and improving can be useful in its own right. Interpreting it as symptom relief alone loses that distinction. Restricting to observed patients also selects groups after randomisation.

## Where the reviews diverge

* Dossier pages 42 and 44 record 137 and 133 treated, 18 and 41 acute discontinuations, and 110 and 91 week-eight observed MADRS changes. Subtracting treatment completers from randomised totals gives 21 and 46. Subtracting assessed patients gives 30 and 47. These match the respective dropout columns in GRISELDA and NICE. The two subtractions answer different questions.
* [NICE B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871), Primary endpoint outcomes row 333, gives 83 and 62 MADRS responses, 54 and 46 remissions. Dossier observed counts are 82 and 62, 54 and 45 (tables -7 and -8). Both versions give the same threshold crossing when switching denominators.
* [GRISELDA V2](https://doi.org/10.17632/83rthbp8ys.2), DATA rows 339–340, gives 61 and 52 Hamilton responders. Dossier page 47 table -13 gives 73/110 and 58/91 observed or 83/136 and 63/125 carried forward on HAM-D24. Neither reproduces the workbook counts. The workbook specifies a strict greater-than-50% threshold. The original extraction record and matching threshold, visit and population are needed before assigning a cause.

The [calculation](khancheck.py) checks workbook cells and source hashes. The scanned dossier counts are hand transcribed. The screen selected this trial for its sensitivity, so it cannot establish prevalence. We found no basis here to infer intentional manipulation, attribute our test to NICE or conclude a recommendation changed.
