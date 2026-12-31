# What if the best embryo fails the test?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fstrategy.md). Please use public evidence only.

The upper panel of [Figure 3 in the 2023 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10504192/#Fig3) asks about births per transfer. A patient considering testing faces an earlier decision. How often did the first transfer produce a birth among everyone assigned, including those who never reached transfer or used a fallback?

## A branch of the trial disappears

The [Turkish trial, Figure 1 and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6505013/) assigned 109 couples to testing. Eighty received the tested euploid embryo, with 45 live births. Another 23 received a different, untested embryo, with 11 live births. Six requested double transfer and were excluded from this analysis. The comparator recorded 65/111.

| Question | Tested arm | Risk ratio (95% CI) |
|---|---:|---:|
| Tested euploid transfer only, as in Figure 3 | 45/80 | 0.961 (0.749–1.232) |
| All reported single transfers after assignment | 56/103 | 0.928 (0.733–1.176) |
| [2022 conference synthesis, P-535](https://academic.oup.com/humrep/article/37/Supplement_1/deac107.493/6620308) | 45/109 | 0.705 (0.536–0.926) |
| All assigned, none of the six had a birth | 56/109 | 0.877 (0.690–1.116) |
| All assigned, all six had a birth | 62/109 | 0.971 (0.775–1.218) |

The conference row can describe birth via the tested embryo alone. It cannot count all births after assignment. Even the lowest compatible count is 11 higher. The upper and lower scenarios count couples with at least one live birth, not infants. The five-study conference synthesis remains inconclusive under all seven replacements (random-effects RR 1.046–1.064 versus 1.012 printed-row replay). The [Canadian guideline](https://www.rbmojournal.com/article/S1472-6483%2820%2930585-X/fulltext) excluded this trial from its review because only the best embryo was tested. Trial eligibility itself depends on what policy is being evaluated.

## Holding the four studies and pooling method fixed

Paired entries below give testing versus control. We count a live birth from the first transfer as zero if no transfer occurred. We preserve the reported first-transfer events and restore the Turkish fallback branch. This is an aggregate sensitivity analysis. It cannot recover complete intention-to-treat outcomes for all routes to parenthood.

| Source | Figure 3 | First-transfer births per assigned patient |
|---|---|---|
| [STAR](https://pubmed.ncbi.nlm.nih.gov/31551155/) | 137/274 vs 143/313 | 137/330 vs 143/331 |
| [Turkish trial](https://pubmed.ncbi.nlm.nih.gov/30617927/) | 45/80 vs 65/111 | 56–62/109 vs 65/111 |
| [Fresh transfer trial](https://pubmed.ncbi.nlm.nih.gov/23731996/) | 61/72 vs 56/83 | unchanged |
| [Chinese trial](https://pubmed.ncbi.nlm.nih.gov/34818479/) | 382/576 vs 369/594 | 382/606 vs 369/606 |

The fixed-effect Mantel–Haenszel result moves from RR 1.080 (1.008–1.157, p=.029) to 1.020 (0.950–1.096) through 1.030 (0.960–1.106). Every interval includes one. Substituting STAR's two additional intention-to-treat events changes neither endpoint ratio to three decimals. The [Chinese cumulative result](horizon_pool.md) is deliberately excluded to keep follow-up comparable. This comparison starts at randomisation, often after selection for adequate blastocysts. It says little about starting IVF.

Averaging the change in pooled RR over all six orders of substitution gives roughly −0.030 from STAR, −0.019 from the Chinese trial and −0.010 to −0.0004 from the Turkish trial. The most conspicuous missing branch is not the largest driver. These are accounting contributions in RR units, not clinical effects.

[Code](strategy.py) checks the published panel, the [Swedish appendix](https://www.sbu.se/contentassets/b661eb53b9c94d2d83d7ca052af7287d/appendix-5-characteristics-of-included-studies.pdf) on pp. 1, 3, 6 and 9, and conference totals. Page 3 lists 220 control participants, inconsistent with 220 total randomised. We use 111 controls from the trial. Turkish event counts and conference rows are manual transcriptions. [Lean](Strategy.lean) proves the feasible count interval conditional on the disjoint paths. [Tests](test_strategy.py) exercise all seven totals and verify the contributions sum to the pooled movement. Confidence intervals are conventional log-scale intervals per scenario, not simultaneous uncertainty bounds.

[External comparison in seven trials](sbu_pairs.md) checks both denominators against the Swedish assessment.
