# Can an adjusted estimate tell us whether two drugs work better together?

Suppose a report gives the overall odds ratio for a drug, an estimate adjusted for a second drug, and every two-way table relating the drugs to the outcome. Can we at least tell which way the interaction goes?

**No.** Here are two synthetic populations of 152 people each. Even the numbers taking each combination are identical. Each cell gives cases divided by people in the group.

| Population | Neither | Metformin alone | Statin alone | Both |
|---|---:|---:|---:|---:|
| A | 34/51 | 9/25 | 4/25 | 17/51 |
| B | 28/51 | 15/25 | 10/25 | 11/51 |

Both populations have 26 cases among 76 metformin users and 38 among 76 nonusers. Both have 21 among 76 statin users and 43 among 76 nonusers. Every pairwise comparison is preserved.

| Odds ratio for metformin use | A | B |
|---|---:|---:|
| Overall | 0.52 | 0.52 |
| Adjusted for statin use by Mantel–Haenszel | 0.75 | 0.75 |
| Among statin users | 2.625 | 0.4125 |
| Among statin nonusers | 0.28125 | 1.2321 |

For A the association with metformin looks worse among statin users. For B it looks better. This is a reversal on the multiplicative odds scale. These tables describe associations. A causal claim would also require a suitable design and assumptions about confounding.

## The missing number

Fix all three pairwise tables. Increase the cases taking both drugs by one. To preserve the margins, cases taking each drug alone must fall by one, cases taking neither must rise by one, and the noncase counts must change in the opposite directions. One number determines the whole table. The [exact enumeration](interaction.py) finds 19 tables with strictly positive cells and these pairwise margins. Exactly two also match the adjusted estimate. They are A and B.

Lean checks [`sameReports`](../lean/Interaction.lean#L38), [`opposite`](../lean/Interaction.lean#L42) and [`noDecoder`](../lean/Interaction.lean#L46). The last theorem rules out any function of the pairwise counts that always identifies the interaction direction, even restricted to tables with those two fixed summary odds ratios. It does not claim that the available measurements in every study are inadequate.

## Why these two numbers?

A [liver cancer meta-analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC5428628/) reported 0.52 overall and 0.75 among studies adjusting for statin use. The discussion raises synergy as a possibility. The latter estimate describes a subset of studies selected by their adjustment variables. It is not an estimate restricted to patients taking both drugs.

The example deliberately uses the same numerical values. It gives the reader more structured information than two pooled estimates, using a single population and a specified adjustment method. It does not reconstruct the studies or their pooling method. A useful audit would ask for a within-study interaction contrast and its uncertainty, on a stated scale, before treating the subgroup estimate as evidence of synergy.
