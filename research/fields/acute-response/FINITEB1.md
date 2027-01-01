# Can the wrong severity label fit most people in a trial?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFINITEB1.md). Please use public evidence only.

In **16 of 234** study records, the normal model puts at least 70% of participants on the labelled side of a depression severity cutoff, yet fewer than half could be on that side with exactly the same arm sizes, score totals and sums of squares as a population clearing 70%. In **53 of 234 (22.6%)**, two such populations give opposite answers at 70%. The 16 are included in the 53.

These are lower bounds on ambiguity under the score model below. The actual fraction of people above the cutoff remains unknown from these summaries. Neither number estimates the frequency of erroneous clinical decisions.

## What changes when we insist on whole people?

The [earlier analysis](SEVERITYSHAPE.md) allowed fractional counts. Of 261 numeric HAM-D17 or MADRS records in [NICE workbook B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871), 234 cleared 70% under a normal model. We revisited all 65 of those where the earlier bounds permitted a crossing.

| Result | Records |
|---|---:|
| Verified integer populations on opposite sides of 70% | 53 |
| Minimum entry score alone settles membership if enforced at baseline | 7 |
| Selected integer moments missed the rounding window | 3 |
| Candidate pair found but both clear 70% | 2 |

For example, row 30 (Andreescu 2011) permits **26 or 53 of 53** at or above 16 despite a minimum of 14. In contrast, a minimum of 16 on the same scale at the same assessment would force everyone above or at the cutoff. The workbook supplies information beyond the means that sometimes resolves the question.

## What the check assumes

* [Review B, p. 230](https://www.nice.org.uk/guidance/ng222/evidence/b-treatment-of-a-new-episode-of-depression-pdf-11131004415#page=230) proposes exploring the proportion above a cutoff. We apply 70% symmetrically to the assigned side, using scores ≥16 for HAM-D17 or ≥22 for MADRS for more severe depression and the complement for less severe. We have no evidence NICE used this as an exclusion rule.
* We imposed selected explicit same-scale limits from the workbook's study characteristics in 34 records, including 25 of the 53 crossings. Applying them assumes the same instrument, timing and enforcement. Other restrictions, symptom profiles and histories are outside the model. The constructed distributions can be extreme.
* For each arm, both synthetic histograms have identical integer counts in total, identical sums and identical sums of squared scores. Their means and sample SDs match workbook values within a strict 0.05 for integers or tenths and 0.005 otherwise. This precision convention is an assumption. The search tried one nearby sum and a sum of squares of matching parity. The five unresolved records do not establish impossibility or reporting errors.
* The [checker and synthetic counts](finiteb1.py) use [the original source hashes and selection code](severityshape.py). The default path verifies fixed witnesses with integer and rational arithmetic after the numerical screen. Optional search uses a time-limited integer solver and may return different examples. No participant records are included.

The practical question for a review is whether the recommendation depends on the mix of participants. Reporting the actual baseline count on either side by arm would settle this particular ambiguity. Establishing different treatment effects by severity would additionally require outcomes linked to baseline severity.
