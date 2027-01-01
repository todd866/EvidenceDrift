# Can all 36 published response odds ratios be true at once?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FODDSCLOSURE.md). Please use public evidence only.

No single set of treatment scores reproduces [Chai et al., Table 2](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/pdf#page=10) under the stated consistency model, even after allowing for rounding. At least three point estimates must change. The only three-cell solution involves the highest-ranked treatment, transcutaneous auricular vagus nerve stimulation (taVNS).

This test grants the disputed [network connection](CONTRASTCUT.md). It asks whether the reported estimates agree with one another, independently of which trials supplied them.

## A check using the results paragraph alone

Section 3.6.1 reports odds ratios of 3.26 for taVNS versus transcranial alternating current stimulation (tACS) and 2.12 for tACS versus sham. Under a common set of fitted treatment effects, the implied taVNS versus sham ratio is **3.26 × 2.12 = 6.9112**. The paper reports **4.12**.

Even taking the lowest possible values rounded to the first two numbers gives 3.255 × 2.115 = 6.884325. The highest value rounding to the third is at most 4.125. These are bounds on printed point estimates, not confidence limits.

The [Cochrane network meta-analysis chapter](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-11) describes indirect comparisons on the difference scale. For log odds ratios, addition becomes multiplication on the odds-ratio scale. This identity applies to contrasts from one consistency fit. Separate direct estimates can legitimately disagree. The triples below are comparisons of fitted table entries, not independent closed loops of randomised trials.

## Check every entry, including the other outcomes

| Table | Scale | Point estimates | Incompatible triples | Fewest cells to remove for compatibility |
|---|---|---:|---:|---:|
| 2, clinical response | Odds ratio | 36 | 18 of 84 | 3 |
| 3, Hamilton symptoms | Standardised mean difference | 45 | 0 of 120 | 0 |
| 4, safety | Odds ratio | 15 | 0 of 20 | 0 |

Under ordinary two-decimal rounding, the only minimum removal set comprises taVNS versus tACS (3.26), implanted VNS (2.12) and sham (4.12). Removing them permits one set of scores matching all 33 remaining cells. That is a mathematical compatibility result. It does not identify which cells were transcribed incorrectly. A larger set of errors elsewhere could yield the same pattern.

For example, the tDCS versus taVNS entry is 0.01 and tDCS versus sham is 1.59. Retaining both requires taVNS versus sham to be at least 1.585 / 0.015, or about 105.7. This extreme constraint is a reason to check the input data and scale before attempting a repair. It is not an efficacy estimate.

## How to verify the minimum

The [checker](oddsclosure.py) reads the [publisher XML](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/xml/nlm) or a local copy. It allows ±0.005 per cell, including both endpoints. It propagates upper and reciprocal lower bounds along paths using exact fractions, or adds bounds for differences. It verifies feasible assignments against each retained cell. The same three cells are selected at tolerances 0.0049 and 0.0099.

An independent integer calculation identifies three failed triples sharing no cells. Each includes taVNS, paired respectively with BT ECT and sham, HUL ECT and tACS, and BF ECT and VNS. At least one cell must change in each triple. Of all 7,140 three-cell subsets, only one intersects all 18 failed triples. The script checks a concrete assignment strictly inside the rounding bounds for all remaining entries.

A coherent table can still rest on poor trials. Conversely these discrepancies do not tell us whether the ranking calculation used the printed numbers. The underlying model output would distinguish a reporting error from an analysis error. The [trial-level reconstruction](BRIDGEAUDIT.md) gives separate reasons to question the ranking.
