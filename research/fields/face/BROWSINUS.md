# What lies behind the point of contact?

> **Working analysis · open for review.** AI-assisted comparison of three published curves. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sinus%20overlap%20and%20fracture). The force variable used to fit Figure 81 would help most.

Two impacts at the same height on a forehead can encounter different structures. A cavity may sit behind one contact patch and solid bone behind the other, even on opposite sides of the same skull. That distinction matters when reconstructing the potential value of a projecting brow. An external profile alone leaves the tissue behind it uncertain.

In [Cormier's dissertation, printed pp. 114–116](https://vtechworks.lib.vt.edu/bitstream/handle/10919/26280/JMC_ETD.pdf#page=127), CT imaging located a frontal sinus under the contact region in 11 of 22 scanned cases. The other 11 had no overlap at that site. The study reports an association with fracture risk (p = 0.0422). The [journal abstract](https://pubmed.ncbi.nlm.nih.gov/21280876/) reports the same direction. I treat those reports as related evidence. I cannot reproduce the significance test from fitted lines.

**The two fitted lines cross 50% risk around 1,580 N with overlap and 2,530 N without it.** Those are readings from Figure 81, rounded to tens of newtons. They describe the model fitted to a small sample. The study did not experimentally move a sinus or add a brow ridge while holding the rest of the skull fixed.

## Can one simulation use all three curves as exact targets?

Only under extra assumptions could we combine Figure 81 with the [overall smooth curve in Figure 67](https://vtechworks.lib.vt.edu/bitstream/handle/10919/26280/JMC_ETD.pdf#page=114). Suppose all 28 cases face the same force, the group weights stay fixed at 11, 11 and 6, and the curves give exact probabilities of the same event. Even if all six cases without CT had zero risk, the scanned groups would set a lower bound.

| Force | Overlap | No overlap | Lowest possible overall | Overall graph |
|---:|---:|---:|---:|---:|
| 1,000 N | 24.1% | 10.1% | 13.4% | 14.6% |
| 2,000 N | 67.5% | 35.0% | 40.3% | 36.5% |
| 2,500 N | 83.0% | 49.3% | 52.0% | 46.9% |
| 3,000 N | 92.3% | 62.6% | 60.9% | 56.8% |
| 4,000 N | 98.9% | 82.8% | 71.4% | 72.6% |

The overall line falls below that bound at 25 of 40 grid points. The largest shortfall is **5.03 percentage points at 2,500 N**. Substituting the [printed Table 9 equation](BROWCURVE.md) for the overall graph reduces the largest shortfall to 2.50 points at 1,900 N. It leaves 20 points below the bound.

There are several reasons to expect disagreement. Fitting one Weibull curve to a pooled sample need not reproduce a weighted mixture of subgroup curves, even with perfectly recorded data. These are small samples. The mix of cases observed at any particular force can vary. And Figure 81 labels its axis *Peak Force*, while Figure 67 says *Force* and its steps align with estimated fracture onset. The [paired measurements](BROWPEAK.md) show how far apart those quantities can be. The labels leave open whether the same predictor was used. This calculation tests a proposed joint use of the curves. It cannot diagnose a data error.

## How large a change would reconcile them?

Let A and B be the subgroup probabilities, C the overall probability and U the probability for cases without CT. A common model would require

    28 C = 11 A + 11 B + 6 U.

If each of A, B and C can move by at most d, the excess 11 A + 11 B − 28 C can shrink by at most 50 d. Since U cannot be negative, the largest positive excess divided by 50 gives a necessary lower bound. [Lean](BrowSinus.lean) checks that inequality in scaled integer units.

I also solved a linear programme allowing all four probability curves to vary between zero and one and requiring each to rise or stay level across the grid. The smallest maximum change to the three plotted lines is **2.82 percentage points**. The numerical solution attains the algebraic lower bound to solver precision. Using the printed equation instead gives 1.40 points. The adjusted lines can take any monotone shape. These distances are neither sampling errors nor confidence intervals.

## What to preserve in the brow comparison

For each simulated contact, record how much of the patch overlies a cavity, the thickness of the outer wall, the projection above the orbit and the load history. Compare the same external shape with different interiors and the same interior with different external shapes. Track [deeper deformation](SINUSLOAD.md) separately from the first local failure. The original experiment associated sinus overlap with a different fracture pattern as well as a shift in the fitted risk curve. Those outcomes could have different consequences for vision, recovery and participation in later conflicts. The curves supply no direct measurements of those consequences.

## Reproduce

Run `sh research/fields/face/replay_browsinus.sh` from the public root. [Replay](replay_browsinus.sh) pins versions and fetches the dissertation temporarily. The [reader](browpeak.py) checks the source hash. The [analysis](browsinus.py) matches Figure 81 line colours to the legend in top-to-bottom order, reads the [Figure 67 path](browcurve.py), and interpolates each line at 100 N intervals through 4,000 N. [Output](browsinus.txt) includes the implied remainder, which can go negative when assumptions fail. [Tests](test_browsinus.py) check the fitted constraints, an exact synthetic mixture and a case where monotonicity alone requires adjustment.
