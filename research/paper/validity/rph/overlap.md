# Would she have become pregnant under either strategy?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Foverlap.md). Please use public evidence only.

[Neha et al., Table 4 and Figures 8–9](https://obsgyn.sjpublisher.org/index.php/OBGYN/article/download/197/186/514#page=13) report less miscarriage with natural-cycle preparation. [Replaying](overlap.py) their six rows with REML and modified Hartung–Knapp gives RR 0.789 (0.641–0.972) per assigned woman and 0.761 (0.599–0.966) per clinical pregnancy. Both reproduce. The review explicitly warns about conditioning on pregnancy.

The assigned comparison counts the joint outcome of reaching clinical pregnancy and subsequently losing it. The second comparison divides by different groups of women. A third question concerns women who would reach clinical pregnancy under either assignment. This is a principal stratum. [Prior fertility research](https://pmc.ncbi.nlm.nih.gov/articles/PMC7755108/) discusses treatment effects when an earlier event determines whether a later one is possible. See also the [review of IVF denominators](https://doi.org/10.1093/humrep/dew227).

## Measured inputs

| Trial and arm | Assigned | Clinical pregnancies | Clinical losses |
|---|---:|---:|---:|
| [COMPETE](https://pmc.ncbi.nlm.nih.gov/articles/PMC12193059/), natural | 448 | 285 | 37 |
| COMPETE, hormone replacement | 454 | 257 | 55 |
| [PnROVE](https://pmc.ncbi.nlm.nih.gov/articles/PMC12821156/), natural | 2185 | 1302 | 181 |
| PnROVE, programmed | 2191 | 1326 | 224 |

The checker counts nested outcomes in all 902 COMPETE records and reads PnROVE Table 3. The other four review rows are manual transcriptions. COMPETE includes six and seven ectopic pregnancies in the respective clinical pregnancy flags. PnROVE tabulates ectopics separately among biochemical pregnancies. Interpret each trial using its own definitions. The causal bounds below are trial-specific.

## Two different populations can produce exactly the same evidence

Let a and b be probabilities of clinical pregnancy under natural and programmed assignment, and x and y the corresponding probabilities of a loss per woman assigned. Assume the reported arm distributions equal the population margins under random assignment, consistent treatment definitions and complete ascertainment. This plug-in exercise isolates identification uncertainty. Sampling error remains.

Let w be the fraction who would become clinically pregnant under both strategies. It ranges from max(0,a+b−1) to min(a,b). For positive w the mass of natural-arm losses within that group can be anywhere from max(0,x−a+w) to min(x,w). Apply the same rule to b and y. Subtract opposite endpoints and divide by w to bound the loss risk difference, natural minus programmed.

| Assumption | COMPETE, percentage points | PnROVE, percentage points |
|---|---:|---:|
| Exactly half would reach clinical pregnancy either way | −24.23 to +5.50 | −20.45 to +16.57 |
| Greatest possible overlap | −19.19 to −6.81 | −3.26 to −1.69 |

Half is illustrative. Greatest overlap assumes every woman pregnant under the lower-rate strategy would also become pregnant under the other. Neither assumption is observed. The function `witness` constructs two complete three-by-three joint tables with the same margins and overlap, attaining the lower and upper endpoints. Rows and columns distinguish no clinical pregnancy, pregnancy without loss and pregnancy with loss. Integer masses represent probabilities on a common scale. They are never matches across actual participants.

## How strong would selection need to be?

When x ≤ y, a tie or reversal in the common group is possible exactly when b−w ≥ y−x. The excess programmed losses must fit among women who would reach pregnancy only with programmed treatment. The least possible fraction pregnant under only one strategy in either direction is then a+b−2w at the largest compatible w.

| Maximum loss risk assumed among programmed-only pregnancies | COMPETE minimum pregnant under just one strategy | PnROVE minimum |
|---|---:|---:|
| 100% | 14.72% | 2.95% |
| 50% | 22.43% | 6.83% |
| 25% | 37.85% | 14.59% |

The first row permits extreme concentration of losses. The other ceilings illustrate how conclusions depend on that assumption. They are not clinical estimates. [Lean](PregnancyOverlap.lean) checks the stratum bounds, reversal criterion and necessary ceiling inequality. Tests independently enumerate small feasible margins and check the joint tables.

A strategy can prevent losses per assigned woman even if its effect within the common group remains uncertain. The analysis does not overturn the assigned comparison. It limits the stronger claim about preventing miscarriage in the same women. Better linked records can clarify definitions and follow-up. A parallel randomised trial still observes only one assignment per person. Narrower bounds require additional assumptions or evidence about response under both strategies.

[Baseline characteristics and apparent treatment differences](resolution.md) tests whether refining groups improves the bounds in practice.
