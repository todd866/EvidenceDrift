# Did the depression review miss funding reversals?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDEPRESSION_NEGATIVES.md). Please use public evidence only.

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7510122/) contains 82 NO decisions, nine [counted switches](DEPRESSION_SOURCES.md) and one footnoted exclusion. Screening all 82 gives **71 internally supported NO labels** and 11 needing more information. No definite missed switch emerged. This tests the table, without assuming independent trials, accurate transcription or clinical certainty.

[Python](depression_negatives.py) computes net benefit as threshold × incremental QALYs minus incremental cost. With a numerical threshold it allows half the last printed unit on each input, assumes domestic currency alignment and requires both ranges to lie strictly on the same side of zero. This conservative screen allows independent rounding even where gains are shared. Display precision may differ from original precision. The intervals are arithmetic bounds, not sampling intervals.

| Rows | Result |
|---:|---|
| 53 | Same decision throughout the rounding bounds at the listed threshold |
| 18 | No threshold given, but both perspectives dominate or both are dominated at printed values for any nonnegative threshold |
| 5 | Missing threshold matters (13, 24, 28, 51, 52) |
| 4 | Recheck precision (15, 21, 26, 37) |
| 2 | Only ratios supplied (74, 75) |

## Which benchmark was missing?

* **13.** [Bosmans](https://pubmed.ncbi.nlm.nih.gov/18342952/) reports €751 lower societal cost without antidepressants, CI −3601 to 1522. At the review's .00045 QALY loss, this saving offsets the loss for values below about €1.67 million per QALY. The reported €181 healthcare premium cannot. This is a conditional decision, with a very small uncertain denominator.
* **24.** [Gensichen](https://pubmed.ncbi.nlm.nih.gov/23580379/) gives €38,429 per QALY for direct costs and societal dominance. Valuations below that ratio change the point decision. €989 divided by the review's rounded .02 gives €49,450, illustrating the danger of using rounded gains.
* **28.** [Goorden](https://pubmed.ncbi.nlm.nih.gov/24085535/) reports lower costs and lower effectiveness. The review's €709 and €2226 savings with .05 QALY lost give opposite decisions between €14,180 and €44,520 per QALY. Neither endpoint is a verified policy threshold.
* **51.** The [Goa trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC5236064/) supplies a benchmark omitted from the review row. At Intl$16,060 per QALY both three-month ratios ($9333 and $957) favour treatment. The next section links its follow-up.
* **52.** [Ramsberg](https://pmc.ncbi.nlm.nih.gov/articles/PMC3410906/) reports €3732 per QALY versus venlafaxine for direct costs and lower societal costs for escitalopram. Only a value below that ratio yields a strict reversal on these point estimates.

## Precision and missing signs

At the printed component values, only row 21 among the NO rows with stated thresholds and complete inputs switches. With 0.02 QALY lost at €80,000 the societal saving exceeds the loss by €31. The printed €70,180 saved per QALY lost implies the opposite decision. A .024 loss still rounds to .02 and removes the switch. [Lean](DepressionNegatives.lean) checks both cases. Rows 15, 26 and 37 also have rounding ranges touching or crossing the decision boundary. Their printed ratios agree with NO. [Row 25](DEPRESSION_PERSPECTIVE.md) remains separately excluded and sensitive to rounding.

For row 74, [Simpson](https://pubmed.ncbi.nlm.nih.gov/19330495/) confirms $34,999 and $6667 per QALY against a $50,000 threshold. Row 75 prints two negative ratios. Signs of individual increments are needed to distinguish a cheaper, more effective option from a dearer, less effective one.

## One randomisation, two clocks

The [three-month Goa report](https://pmc.ncbi.nlm.nih.gov/articles/PMC5236064/) and [12-month follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC5595303/) are rows 51 and 91. Both use the local GDP benchmark, recorded only at month 12 in the review. At three months the programme cost the health system more. At 12 months mean service-use savings of $84.12 offset $65.66 of programme costs. The point decision stayed favourable as the economic rationale changed.

[Table S8](https://pmc-oa-opendata.s3.amazonaws.com/PMC5595303.1/pmed.1002385.s012.docx) shows how distinct burdens move. Using rounded arm means, health system costs fall $18.46, time costs to participants and families rise $9.81 and productivity losses fall $146.27. Together these give −$154.92 versus the reported −$154.93. The time-cost interval (−$25.83 to $45.46) spans zero. The aggregate saving does not establish a saving for relatives.

Both the Results and S8 give a QALY gain of .011 with a 95% interval printed as (.006, −.002), p=.092. The limits are reversed and neither ordering contains the point, even allowing rounding. The arm means .848 and .837 support the point difference. Do not invent a repaired interval or count the supplement as independent confirmation. The script checks the archived supplement and both primary XML reports by hash. Other source checks are manual and do not reconstruct individual trajectories.

[Does the Goa recovery label identify the same patients across analyses?](HAP_FLOW.md)
