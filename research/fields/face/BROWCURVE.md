# Can we recover the forehead fracture curves?

> **Working analysis · open for review.** AI-assisted reconstruction from published tables and graph coordinates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Forehead%20curve%20reconstruction). The original analysis file or a table of exclusions could resolve the remaining ambiguity.

**Both published step curves line up with all 22 fracture-force entries.** That changes how I read the [earlier audit](BROWPEAK.md). The chapter mentions 19 subjects with fractures. Deleting three entries to match that number would lose three jumps visible in each graph. The count of subjects remains unresolved.

A separate problem matters for anyone calibrating a model of facial protection. At the right edge of the combined graph, the smooth curve shows 72.6% fracture risk. Applying the printed equation with the printed coefficients gives about 80.7%. A reconstruction using the graph's steps and the reported non-fracture observations comes within **0.24 percentage points** of the smooth curve across 40 sampled positions.

These are checks of [Cormier's 2009 dissertation, chapter 5](https://vtechworks.lib.vt.edu/bitstream/handle/10919/26280/JMC_ETD.pdf#page=102). They concern a particular experiment with a rigid impactor. No result here estimates the risk from a fist or how much protection a brow ridge supplied in human evolution.

## What the two graphs retain

I read the vector lines in [Figures 67 and 68, printed pp. 101–102](https://vtechworks.lib.vt.edu/bitstream/handle/10919/26280/JMC_ETD.pdf#page=114). Both horizontal axes run from 0 to 4,000 N and the vertical axes from 0 to 100%. I compared the force at each vertical jump in order with the sorted fracture-force column in [Table 8](https://vtechworks.lib.vt.edu/bitstream/handle/10919/26280/JMC_ETD.pdf#page=108). Maximum discrepancies were 3.3 N and 4.7 N respectively. This identifies the pattern of forces to plotting precision. It cannot establish who contributed each measurement or whether all observations were independent.

For the fracture-only graph, each jump accounts for one of 22 entries. The eleventh reaches 50% at 1,831 N. For the combined graph, the first 14 jumps are consistent with an initial group of 28. The fourteenth reaches 50% at 1,946 N. The dissertation reports 1,830 N and 1,950 N. I used the first step to reach half in each case.

## The missing observation

A non-fracture test tells us only that the specimen withstood the recorded load under the experiment's criteria. In the Kaplan–Meier calculation it leaves the group at risk without producing an upward step. Four such forces named on p. 101 exceed the last fracture force. With 28 observations and 22 jumps, that leaves two exits to locate.

I tried all 276 placements of two exits among the 23 intervals before, between and after jumps, allowing both in one interval. The smallest maximum vertical discrepancy was 0.551 percentage points for exits after jumps 14 and 18. The runner-up, after 15 and 18, gave 0.611. That small difference alone gives little reason to choose between them.

The vector drawing gives another clue. Two flat stretches split into adjoining line segments near **2,264 and 2,924 N**, after jumps 14 and 18. The first is close to a non-fracture candidate at 2,266 N in Table 8. The second has no matching blank-fracture row. A line break can arise during plotting. **2,924 N is an inferred input**, with no demonstrated link to a particular test. Moving it anywhere strictly between 2,726 and 3,118 N preserves the steps. Under this reconstruction the surviving fraction after the last jump is (14/28)(9/13)(4/8) = 9/52, leaving 82.69% cumulative risk.

## A second check using the smooth lines

I fit a Weibull distribution by maximum likelihood with fracture entries as events and the proposed exits as right-censored observations. Equation 1 uses risk = 1 − exp(−(λF)^γ), with F in newtons. For each shape γ, the fitted λ is the event count divided by the sum of all forces raised individually to γ, with that ratio raised to 1/γ. I solved the remaining shape equation by bisection and checked against SciPy's independent censored fit.

| Curve and coefficient source | Shape γ | λ per N | Largest difference from smooth line, percentage points |
|---|---:|---:|---:|
| Fracture only, refit | 2.82946 | 0.000436515 | 0.205 |
| Fracture only, Table 9 | 2.83 | 0.00044 | 0.987 |
| Combined, refit with six exits | 1.51672 | 0.000297027 | 0.240 |
| Combined, Table 9 | 1.79 | 0.00033 | 8.047 |

The refitted fracture-only parameters round to the printed values. The combined parameters do not. At 4,000 N even the lowest risk from varying both printed combined parameters by half a unit in the last displayed digit is 79.76%. Both parameters increase risk throughout that small rectangle at this force. Ordinary rounding cannot explain 72.63% on the graph.

The smooth curve also cannot recover the missing force exactly. Substituting 2,727 or 3,117 N gives maximum differences of 0.315 and 0.192 percentage points. The latter fits even closer than the line break. Fitting the plotted curves uses information from the same document. It offers internal consistency evidence, with no external validation. A different analysis subset or document version could explain the discrepancy.

For the [brow simulation](HALLEFIXED.md), the practical consequence is to keep measured onset, non-fracture observations and maximum contact force separate. Before using a historical curve to judge whether a simulated skull resists fracture, record exactly which graph or equation supplies the target. Neither curve measures the effect of changing brow geometry at fixed anatomy elsewhere.

## Reproduce

Run `sh research/fields/face/replay_browcurve.sh` from the public root. [Replay](replay_browcurve.sh) pins dependencies and downloads the PDF temporarily. The [existing reader](browpeak.py) checks the source hash. The [reconstruction](browcurve.py) uses path widths and axes specific to this edition. [Results](browcurve.txt) include alternative censoring assumptions and rounding bounds. [Tests](test_browcurve.py) check the graphical correspondence, independent fit and exact step fractions. [Lean](BrowCurve.lean) checks only the arithmetic of the final fraction.
