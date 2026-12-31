# How much extra self-harm would make a shorter therapy unacceptable?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFASTER.md). Please use public evidence only.

The [Canadian FASTER trial](https://doi.org/10.1159/000525102) randomised 240 people with borderline personality disorder to six or twelve months of dialectical behaviour therapy. The shorter course cleared the planned noninferiority threshold for total self-harm. **One of five clinicians supplied a threshold at which the two published analyses disagree.** We can establish this from aggregate data even though individual responses are unavailable.

## Reconstructing the decision

The [protocol](https://doi.org/10.1186/s12888-018-1802-z) based its 1.53-episode margin on historical four-month estimates of 2.26 and 0.73. The [registry](https://clinicaltrials.gov/study/NCT02387736) specifies three-month interview windows. Table 1 footnote a places the result labelled month 12 at the month 15 assessment, covering the three months after month 12. The historical and trial observation windows differ. Even a purely illustrative proportional rescaling to 1.1475 would leave the primary conclusion intact.

The researchers also elicited clinical margins after data collection and report doing so before analysis. The [supplement, pp. 19–21](https://doi.org/10.6084/m9.figshare.20132258) shows the prompt. Clinicians saw the standard arm's mean of 0.30 for the month 12 question and judged how much worse the shorter course could be before they would recommend a year. These are judgments conditional on a supplied reference value. No patient preference distribution follows from them.

Table 1 subtracts the short arm from the long arm. Below, signs are reversed to show excess episodes in the short arm. The upper 95% confidence limit must be **below** the allowable loss.

|Month 12 analysis|Short minus long|Upper limit|Protocol 1.53|Clinical mean 1.47|Strictest 0.20|
|---|---:|---:|---|---|---|
|Per protocol, 168 completers|−0.04|0.17|Pass|Pass|Pass|
|Intention to treat, 240 randomised|+0.08|0.28|Pass|Pass|Inconclusive|

The comparison uses published model intervals. Membership in the intention-to-treat analysis does not imply complete outcome data. Failure to clear a margin does not establish inferiority.

## Why exactly one threshold changes the answer

Sort the five allowable losses from smallest to largest. The supplement reports minimum 0.20, median 1.70, maximum 2.27 and arithmetic mean 1.47. Even allowing half a hundredth of rounding in either direction, the second smallest must be at least

    5 × 1.465 − 0.205 − 1.705 − 2 × 2.275 = 0.865.

That is above both adverse limits. The smallest lies strictly between them, even allowing rounding in the limits. [Lean verifies both inequalities](FASTER.lean). This is a sensitivity analysis using the panel's own tolerances. It is not a vote by the clinicians on the actual trial or a population estimate.

## Where the conclusion stops

* At month 24 both analyses clear the average margin for total episode count. For the probability of a reported suicide attempt the permitted excess was 2 percentage points. The upper limits for excess were 6 points per protocol and 4 points in the intention-to-treat analysis. Neither clears that threshold. This uncertainty is acknowledged in the paper and does not prove increased risk.
* Table 5 combines full recovery (no self-harm in the window) and partial recovery (still present with reduced severity). At respective treatment ends it gives 62/72 (86.1%) for twelve months and 62/78 (79.5%) for six. The results text reports 75% for both. The table uses completers providing data and compares different calendar windows, months 12–15 versus 6–9. At common month 24 the counts are 52/64 and 53/62. The reported 75% could not be recovered from these denominators.
* The dropout paragraph reports 30/120 versus 42/120 and χ²(1) = 2.00 with p = 0.100. That statistic implies p = 0.157. Pearson gives 2.857 (p = 0.091), or 2.401 (p = 0.121) with continuity correction. None crosses 0.05. These are course completion comparisons with unequal time at risk.

The two reporting discrepancies warrant clarification. Neither enters the arithmetic comparing Table 1 confidence limits to margins. A summary for a clinician should carry the outcome, time window, analysis population and tolerable loss along with the conclusion. Selecting duration by a person's [defence profile](DBT_LINEAGE.md) makes a further claim this comparison cannot answer.

[Recalculation from published aggregates](faster.py) · [Supplement PDF](https://ndownloader.figshare.com/files/36009248)
