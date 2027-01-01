# A quality filter can select the trial where staying in treatment matters most

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRISKGATE.md). Please use public evidence only.

An automated review drops trials rated high risk for selective reporting. Does it find an eight-week response advantage for escitalopram over duloxetine? **Only one of four combinations of review ratings and outcome sources gives a 95% interval excluding equal response.** The combination that does so keeps just one trial, Khan 2007.

This is a retrospective stress test. We selected this comparison because [Khan's response counts already differed](KHAN_CHECK.md). Neither NICE nor Cochrane is being credited with running this filter. No prescribing change follows from the calculation.

## Two decisions an evidence system has to make

First, which trials pass? In the [escitalopram review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164382/) the answer to whether Khan is free of selective reporting is Yes, with no supporting explanation in that cell. Nierenberg gets No, citing graphs and unclear reporting including sexual functioning. Wade gets No for missing standard deviations. The [duloxetine review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4169791/) rates all three unclear, citing thresholds for reporting adverse events and, for Nierenberg, the available analysis. The filter admits unclear ratings. Requiring a positive low-risk rating would leave the duloxetine review with no eligible trial.

Second, which response counts enter? We matched Khan and Nierenberg at eight weeks, held randomised denominators fixed and used only the two active arms. The two sources use different scales and counts. Within each row below **only the source of the reporting judgement changes**.

| Response source | Escitalopram ratings, Khan only (278 people) | Duloxetine ratings, Khan and Nierenberg (825 people) |
|---|---:|---:|
| [NICE B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871), rows 333 and 466 | **1.320 (1.048–1.661)** | 1.161 (0.986–1.368) |
| [Lancet workbook v2](https://doi.org/10.17632/83rthbp8ys.2), rows 339–340 and 271–272 | 1.156 (0.869–1.539) | 1.000 (0.857–1.167) |

Entries are response risk ratios with 95% intervals, escitalopram first. NICE records 83/140 against 62/138 in Khan and 94/274 against 92/273 in Nierenberg. The Lancet workbook records 61 against 52 and 121 against 128 respectively. The NICE scale order is MADRS then Hamilton. The Lancet response labels put Hamilton first and MADRS second. This tests the consequences of adopting a source wholesale. It cannot separate scale choice from extraction and missing-data decisions.

## What is the apparent benefit measuring?

In Khan, NICE lists 110/140 and 91/138 completers. Dividing the response counts by those totals instead gives 75.5% versus 68.1%, RR 1.108 (0.928–1.321). Under the assumption that the responses came from those completers, the recorded response fraction equals completion probability times response among completers.

Split the product difference symmetrically by multiplying each difference by the average of the other factor. Of **14.36 percentage points**, 9.07 come from the completion difference and 5.29 from conditional response. This is arithmetic, not causal mediation. Completion can reflect tolerability and is itself important. Restricting to completers loses the protection of randomisation. The [regulatory reconstruction](KHAN_CHECK.md) reports 82 observed escitalopram responses, one fewer than the NICE workbook. We kept 83 throughout this check.

## Checks against overinterpretation

- The two NICE trial log risk ratios differ with a two-sided interaction p of .121. Crossing a conventional threshold does not establish different treatment effects.
- NICE row 643 records Wade at 24 weeks. Including Wade only in the Lancet eight-week analysis gives 1.081 (0.959–1.219) across all three trials. The response conclusion stays unchanged there.
- For remission, all four matched intervals include one. For all-cause and adverse-event withdrawals all four common-effect intervals per outcome favour escitalopram. The two-trial intervals include one under the wider random-effects sensitivity analysis for both withdrawal outcomes.
- The main calculation uses inverse-variance common-effect log risk ratios with normal intervals. The sensitivity analysis uses DerSimonian–Laird variance and a modified Hartung–Knapp interval with variance multiplier at least one. With only two studies its one degree of freedom gives very wide intervals. A single trial retains its own log-Wald interval.

The [calculation](riskgate.py) imports [the matched review assessments](riskpair.py), verifies both workbook hashes and prints all four outcomes. The [NICE methods](https://www.nice.org.uk/guidance/ng222/evidence/supplement-1-methods-pdf-11131003117#page=16) consider bias in relation to an outcome. That distinction matters here. A concern about how sexual functioning was reported can remove an entire trial from an automated symptom comparison if the system stores one eligibility flag per trial.
