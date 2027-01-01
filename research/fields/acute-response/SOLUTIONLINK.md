# How hard is it to reverse the SOLUTION comparison?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSOLUTIONLINK.md). Please use public evidence only.

The [published response combinations](https://pubmed.ncbi.nlm.nih.gov/31990207/) leave room for either drug to lead on symptom response, functional remission and no new adverse event together. **A reversal requires the relationship between functioning and reported events to differ across arms.** We can put a lower bound on that difference without assigning probabilities to hypothetical patients.

## A question the original data could settle

Among symptom responders in each arm, subtract the functional remission rate of people reporting a new event from the rate of those reporting none. Call the difference D. A positive D means responders without reported events more often achieved functional remission. No causal interpretation is implied. Both events and response occur after randomization.

Use the [treated-set reconstruction and its assumptions](SOLUTIONJOINT.md). Among 139 vortioxetine responders, 61 were event-free and 59 met functional remission. Among 132 venlafaxine responders the counts were 45 and 53. Let i and j count those meeting both conditions in each group.

* Vortioxetine D = i/61 − (59 − i)/78.
* Venlafaxine D = j/45 − (53 − j)/87.
* The joint success advantage for vortioxetine among all treated patients is i/211 − j/226.

The lowest possible value of venlafaxine D minus vortioxetine D that permits each result is shown below. All differences are percentage points.

| Required result | Minimum difference in D | First attainable counts (i, j) | Venlafaxine advantage at those counts |
|---|---:|---:|---:|
| Any strict venlafaxine lead | 18.09 | 0, 1 | 0.44 |
| Any strict lead if both D are nonnegative | 33.17 | 26, 28 | 0.07 |
| At least a five-point lead if both D are nonnegative | 73.63 | 26, 40 | 5.38 |

The first row requires functional remission to be far more common among responders who reported adverse events in both groups. The second row permits about 0.32 points of association in one arm and 33.49 in the other. Five points is an illustrative target, not a validated clinical threshold.

If the two D values differ by at most ten points, **every compatible table favours vortioxetine by 0.95 to 8.49 points**, even allowing negative associations. With nonnegative associations the range narrows to 3.03–8.49. Neither restriction is established by the report. These are bounds for integer counts in this sample, not confidence intervals. The exact cutoffs depend on the reconstruction, including how missing symptom assessments were treated.

## Check against a trial with a known answer

In a [six-week lurasidone study](https://doi.org/10.1017/S1092852917000025), the report gives combined symptom and functional remission. We can hide that result, retain [the reconstructed marginal counts](LUR_JOINT.md), then compare predictions with the published overlap. Here the relationship is between symptom and functional remission in all classified participants. This is a check of the method using a different pair of outcomes. It cannot calibrate SOLUTION's event association.

| Assumption | Lurasidone minus placebo joint remission, percentage points |
|---|---:|
| Margins only | −18.37 to +38.68 |
| Nonnegative association in each arm | +1.44 to +33.58 |
| Multiply marginal rates as if independent | +15.03 |
| Observed, 33/106 versus 12/98 | +18.89 |

The observed associations were +47.17 and +44.17 points. Strong dependence within each arm coexisted with a small difference between arms. The example uses the published agreement count to reconstruct the margins, so this is a retrospective consistency check, not independent validation.

[Lean proofs](SolutionLink.lean) establish the three lower bounds by integer arithmetic after clearing positive denominators. [Exact enumeration](solutionlink.py) verifies attainability, checks all 2,760 SOLUTION count pairs and compares 798 lurasidone count pairs with the reported result. The linked input audits document denominator assumptions. Neither computation decides which restrictions describe actual patients.
