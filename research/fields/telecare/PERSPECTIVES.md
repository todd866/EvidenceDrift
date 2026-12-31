# When does counting work change the funding decision?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Ftelecare%2FPERSPECTIVES.md). Please use public evidence only.

The same patient can benefit while a family absorbs more care, an employer recovers paid hours, and a health service pays higher costs. A change of accounting boundary can legitimately change a decision. To isolate that effect one must hold the outcome, estimator, currency and decision rule fixed.

## All 92 estimates

[The systematic review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7510122/#Tab2) reports 53 papers, 92 estimates, 22 quadrant changes and nine threshold changes. [Our reconstruction](perspectives.py) reads the [pinned XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC7510122.1/PMC7510122.1.xml). Nine unqualified YES entries come from seven papers. They include five favourable changes across three papers and four unfavourable changes across four papers. Fees, family costs, absence and reduced productivity can all enter these comparisons. They do not isolate productivity alone.

23 estimates lack a threshold, two more lack incremental health signs, leaving 67 from 41 papers for a signed check. Of these 63 estimates from 39 papers show positive health changes under both perspectives. Row 73 has a single NO for two possible flag fields in XML. It is classifiable from its numbers. Multiple comparisons within papers are dependent. Nine divided by 92 is a count of recorded flags, not the estimated probability of an adoption change in a health system.

At positive incremental health, comparing the original-currency ratios with the bare threshold numbers reproduces all nine flags. Holding the same threshold numbers against the 2018 euro columns instead gives three favourable and four unfavourable crossings. This second calculation is a unit sensitivity diagnostic, not a universal currency correction. Neither exercise demonstrates an actual funding decision. For negative health changes the sign of the threshold comparison reverses. Row 25, explicitly excluded by the review, crosses towards positive net benefit at 80,000 under either reading because savings can exceed the value of lost health. The ethical acceptability of that exchange is a separate question.

## Four of the five favourable flags need extra information

**Rows 69–70, one Japanese model.** Table 1 gives 2005 yen. The healthcare ratios of 342,638 and 913,700 yen become 2,887 and 7,700 in 2018 euros. The threshold column says 30,000 with no currency in the header. If that is euros, both already pass before societal savings enter. If yen, both cross. The [original study abstract](https://doi.org/10.1080/00048670902873664) reports positive gains of 0.08 and 0.04 QALYs, compared with 0.08 and 0.03 in the review. The review's prose also lists this reference among negative QALY studies, inconsistent with both positive entries. Confirm the threshold source and price year before treating these as switches.

**Rows 89–90, one three-arm trial.** The [primary report, Tables 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3057305/#T4) prints mean 12-week QALYs of 0.16 for each therapy and 0.15 for the shared wait list. The review's healthcare ratios equal €455/0.01 and €405/0.01. Its societal ratios of €22,609 and €11,523 match the trial's medians of 5,000 bootstrap ratios. Applying the same division to the printed societal costs gives €25,600 and €14,700. Both still cross at the displayed midpoint. Mixing estimators is therefore insufficient to explain away the switches.

[Lean witnesses](Rounding.lean) show the printed means alone cannot settle the decision. At €30,000 per QALY, compatible arm means of 0.156 versus 0.153 give €90 of incremental value, below all four costs. At 0.160 versus 0.150 both switch. At 0.163 versus 0.147 both pass under either perspective. Even imposing an independently rounded incremental gain of 0.01 leaves each switch individually avoidable. These examples concern mean net benefit under the printed costs. They do not reconstruct the bootstrap distribution or claim to satisfy every statistic in the primary trial.

Row 85 crosses under both unit readings. That agreement is an internal check only. The four unfavourable flags (16, 36, 38, 39) also remain under both readings. Full reconstruction needs price-year matched thresholds and joint costs and outcomes from the source analyses. Counting the four questioned rows as failures would be as unwarranted as assuming all four established.

[Follow-up on the remaining five comparisons and the cost-sign discrepancy](SOURCES.md)
