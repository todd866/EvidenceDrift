# Does the ECT discontinuation result survive competing counts?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FECT_POOL.md). Please use public evidence only.

Yes for the direct comparison examined. [Mutz et al., supplementary Table 6, pp. 93–94](https://pmc-oa-opendata.s3.amazonaws.com/PMC6435996.1/mutj047236.ww1.pdf#page=93) pool three trials of bifrontal versus high-dose right unilateral ECT. The outcome is discontinuation for any reason. Using the diagram in Kellner, the reported two versus three exits in Ranjkesh, and the allocation on supplement p. 20 in Sienaert reproduces the reported summary. The [allocation conflict](ECT_RETURN.md) and a second discrepancy in Kellner have limited influence here.

| Kellner source | Sienaert source | Reconstructed pooled odds ratio (95% CI) |
|---|---|---:|
| Diagram | p. 20 |0.95 (0.54–1.67)|
| Diagram | p. 81 |0.89 (0.51–1.56)|
| Results text | p. 20 |0.87 (0.50–1.52)|
| Results text | p. 81 |0.82 (0.47–1.43)|

[Python](ect_pool.py) combines log odds ratios by inverse variance with between-study variance held at the printed zero. Mantel–Haenszel point estimates agree within .001. These sensitivity estimates concern one direct comparison. They neither recompute the network nor establish equivalence.

## Two accounts of the same exits

[Kellner et al.](https://www.cambridge.org/core/journals/the-british-journal-of-psychiatry/article/bifrontal-bitemporal-and-right-unilateral-electrode-placement-in-ect-randomised-trial/223FB4CD4A4C1D64312528A390AAC3B5) randomised 237 and analysed 230 with post-baseline assessments. The results give 63 exits and percentages implying 24 right unilateral, 22 bifrontal and 17 bitemporal. [Figure 1](https://static.cambridge.org/binary/version/id/urn:cambridge.org:id:binary-alt:20180613110801-75528-optimisedImage-S0007125000251908_fig1g.jpg) gives 59. The three review contrasts independently recover the diagram counts with the stated denominators. No record-level explanation is established.

| Figure 1 reason | Right unilateral (77) | Bifrontal (81) | Bitemporal (72) |
|---|---:|---:|---:|
| Confusion or cognitive impairment |3|5|3|
| Ineffective |3|3|4|
| Other side effects |1|3|0|
| Improvement |1|1|1|
| Other or unknown |13|9|9|
| Total |21|21|17|

The four reason percentages in the text (19.3, 17.5, 7.0 and 5.3) fit 57 as their only shared positive integer denominator up to 63 under ordinary rounding. Their numerators would be 11, 10, 4 and 3, matching the diagram's named categories. Why 57 remains unclear.

Bifrontal had a slightly lower all-cause fraction (21/81 versus 21/77), yet a higher fraction of participants exiting explicitly for cognitive or other side effects (8/81 versus 4/77, OR 2.00, approximate 95% CI 0.58–6.93). This exploratory grouping measures recorded reasons for leaving, not all adverse events. [Lean](EctPool.lean) checks the reversal and the tipping point. Reclassifying four of the 13 other or unknown right unilateral exits alone would reverse it again. The evidence cannot support choosing an electrode placement on this contrast.

## Wider screen

Table 6 entries involving ECT with numerical discontinuation estimates were transcribed across 18 contrasts in 12 trials, retaining repeated arms. For each pair the script enumerates event counts at listed arm sizes, adds .5 to all cells if any cell is zero and matches the odds ratio and both log-Wald limits at two decimals. Sixteen contrasts admit a match. Multiple solutions can exist. Rosa's five versus two exits give upper limit 19.593 versus printed 19.60, a small discrepancy. Brandon requires checking stage-specific denominators and study withdrawals. Failure under this convention is a lead only.

The distinction lost by the all-cause endpoint is clinically concrete. Stopping after improvement contributes exactly as much as stopping because of confusion. The review defines its endpoint transparently. A downstream claim about preference or tolerability requires the reason and the decision maker.

[How a stopping decision appears in two efficacy columns](LEICESTER.md)
