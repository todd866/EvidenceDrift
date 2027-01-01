# Can the three-year and five-year changes share the original baseline?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMRJOINT.md). Please use public evidence only.

**Each visit fits separately. Together they exceed what the original baseline permits in both treatment arms.** This calculation ignores every individual baseline and follow-up level in the [MRLN workbook](https://doi.org/10.17632/vvnswtgdz8.1). It uses the global health change columns and who responded at which visit. A mislabeled baseline column alone would leave this discrepancy unexplained.

## One measurement per person

Take the year-five change for everyone with that field. Then take the year-three change only for people without a year-five value. This gives 130 + 50 distinct respondents in the sparing arm and 126 + 61 in the standard arm. We never need to pair two change values for one person.

A 40-point improvement on a 0–100 scale requires a starting score of at most 60. If B is baseline and G the positive part of the change, then G² ≤ (100 − B)². Sum this inequality across the selected respondents. Even the entire original group can supply at most n × ((100 − mean)² + SD²) in squared distance from 100. This upper bound permits either sample or population SD.

| Arm | Original baseline, mean (SD) | Required by changes, points² | Maximum available, points² | Excess |
|---|---:|---:|---:|---:|
| Sparing | 74.0 (19.1), n=221 | 255,069 | 231,017 | 10.4% |
| Standard | 76.5 (19.0), n=230 | 215,833 | 211,026 | 2.3% |

We used the most favourable rounding limits in [Table S13, page 23](https://pmc-oa-opendata.s3.amazonaws.com/PMC9900470.1/maoy072133.ww2.pdf#page=23), subtracting 0.05 from each mean and adding 0.05 to each SD. Page 8 specifies the score range. These are deterministic bounds on the reported sample. No missing-at-random assumption or comparison of treatment efficacy enters the calculation.

## Where compatibility breaks

The checker constructs hypothetical baseline scores that respect the scale at each required visit and reproduce the original rounded mean and sample SD. It verifies the full assignments internally without publishing individual rows.

| Information required to fit at once | Sparing | Standard |
|---|---|---|
| Six months, one year and three years | Feasible | Feasible |
| Five years alone | Feasible | Feasible |
| Years three and five as released | Impossible | Impossible |
| Years three and five after reassigning three-year changes within arm | Feasible | Feasible |

For the last row we sorted three-year changes against five-year changes among three-year respondents, using zero as a sorting key for missing five-year values. Each arm retains exactly the same visit distributions and the same attendance pattern for each person. This changes which three-year values belong to people absent at five years. Merely shuffling among people who attended both visits leaves the contradiction intact. The construction illustrates what the summaries lose. It is neither a correction nor evidence that anyone shuffled records.

## Assumptions and scope

The [original trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC9900470/) and [follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC13036590/) must use the same pretreatment reference population within each arm. The fields GG and GN must represent follow-up minus that common individual baseline on the stated scale, and attendance and arm assignments must be correct. The workbook dictionary labels both as changes relative to baseline. The [five-year arithmetic](MRBASE.md) confirms the sign convention at five years. Different scoring, reference visits, cohort definitions or data-release transformations could break those assumptions. The result does not locate the source of the discrepancy or establish intent.

[The checker](mrjoint.py) uses [the integer score search](scoregrid.py) for constructive examples. [Lean](MrJoint.lean) checks the inequality for disjoint lists and the final numerical comparisons in sixtieths of a point. Data extraction, disjointness, the variance identity and the synthetic assignments are outside Lean. Source credit to Ma and Mao, MRLN-sparing Radiotherapy Trial v1, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Analysis and aggregate results only.
