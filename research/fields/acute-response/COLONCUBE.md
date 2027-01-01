# How much can every two-factor subgroup table miss?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOLONCUBE.md). Please use public evidence only.

In a historical randomised colon cancer trial, 78 of 304 people assigned levamisole plus 5-FU died by day 1,095. In the observation arm, 109 of 315 had recorded deaths by then and one outcome was unknown. We kept the arm totals, the size of every three-factor group within each arm and **every two-factor death count**. The remaining freedom allowed opposite mortality contrasts in seven of eight groups containing 487 of 619 people.

This is an experiment on what a summary retains. The original records distinguish the alternatives. We have no evidence that the investigators altered them. The counts describe groups and cannot determine individual treatment effects.

## The trial and the projection

We used the [survival colon data](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/colon.html), which approximate the [final report](https://pubmed.ncbi.nlm.nih.gov/7847642/). We took one death record per person in the two specified arms and used age at least 65, recorded sex and the supplied node4 flag. These are our exploratory choices. In the two arms, 12 numerical node counts are missing and eight recorded counts disagree with the flag under its documented definition. We retained the flag and separately replaced it with obstruction.

We varied which death counts a reader could see. At every level the reader knows all eight denominators per arm. A cell is ambiguous if the combination-minus-observation death proportion can be strictly positive or strictly negative. Widths average the feasible intervals in percentage points, weighted by pooled cell size.

| Death counts retained per arm | Ambiguous cells | People in those cells | Mean width |
|---|---:|---:|---:|
| Total only | 8 | 619 | 200.0 |
| All single factors | 8 | 619 | 140.6 |
| All factor pairs | 7 | 487 | 45.0 |
| Full joint counts | 0 | 0 | 0 |

We assigned the unknown outcome to survival through the horizon in this table. Assigning it to death instead left the ambiguity counts and pairwise mean width unchanged. Zero width means the sample proportion is known. Sampling uncertainty remains.

## A concrete example

Among women aged 65 or older with node4 equal to zero, the recorded contrast was 12/52 versus 7/33, about **+1.9 points**. The two-factor tables permit contrasts from **−25.9 to +18.9 points**. For men under 65 with node4 equal to zero the contrast stayed negative throughout. The projection preserves some distinctions.

There were seven feasible arm tables for combination therapy and twelve for observation. Across the 84 combinations, a single alternative can reverse the recorded sign in groups containing at most 349 people. Limiting each count to a change of at most one death per cell per arm lowers that maximum to 107. Two alternatives compared with each other can differ in sign across groups containing 487 people. These are simultaneous maxima. Moving one count requires compensating changes in other cells.

## How much depends on extreme tables?

As a sensitivity test we assumed independent binomial counts with arm-specific log odds including all main effects and all pair interactions, omitting the three-way term. Conditional on the pair margins the odds factors cancel. We weighted each compatible table by the product of binomial coefficients across cells, holding the one imputed outcome fixed and excluding it from the random counts.

The mean number of people in cells with opposite sign to the observed contrast was 111.9 under these weights. Replacing node4 with obstruction gave 8.7, even though six cells containing 366 people allowed both signs. Conditional probability-ordering tails for the observed joint tables were 0.083 and 1.000 respectively. These exploratory diagnostics neither establish an interaction nor estimate the number harmed. The weighting itself assumes away the highest-order log-odds term.

## What information would settle it?

The [Lean proof](ColonCube.lean) shows that any two integer tables on three binary factors with identical pair totals differ by one alternating shift. Adding one unit to even-parity cells while subtracting one from odd-parity cells cancels on every pair margin. Fixing any one three-factor cell per arm therefore recovers all remaining counts. Feasibility depends on denominators.

The [checker](coloncube.py) reads the [hash-pinned CSV](https://vincentarelbundock.github.io/Rdatasets/csv/survival/colon.csv) and compares integer optimisation with exhaustive shift enumeration at the pair level. Lean 4.37.1 verifies the algebra. It does not validate the source coding, statistical model or clinical interpretation.
