# Two questions, different people

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fpaired.md). Please use public evidence only.

[Malawi, Tables 2–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9727708/) ask 749 women about a previous two-year spell trying unsuccessfully to conceive, perceived pregnancy likelihood over the next year without contraception, and current contraception. Neither question diagnoses current infertility. This is a separate analysis from the [regional review](fertility_frame.md).

| Expected pregnancy | Prior difficulty | No prior difficulty | Total | Currently not using contraception |
|---|---:|---:|---:|---:|
| Unlikely or no chance | 17 | 23 | 40 | 21 |
| Likely | 13 | 112 | 125 | 30 |
| Certain | 91 | 493 | 584 | 118 |
| Total | 121 | 628 | 749 | 169 |

Of the 121 with prior difficulty, 91 expected pregnancy with certainty. Just 17 of the 40 who considered pregnancy unlikely or impossible reported prior difficulty. Using one flag in place of the other changes classification for 127 of 749 (17.0%). Their intersection covers 17/144 of the union. A past episode can resolve, so disagreement can be entirely reasonable.

## Everything reported in pairs still leaves two free counts

Nonuse was 39/121 versus 130/628, a difference of +11.53 percentage points comparing history positive with history negative. Can we recover that comparison among those certain they would conceive?

Let a, b and c count history-positive nonusers in the three rows. Every other count follows by subtraction. The feasible set has 0 ≤ a ≤ 17, 0 ≤ b ≤ 13 and c = 39 − a − b. These **252 integer tables** have identical reconstructed two-way margins. They carry no probability weights.

| Hypothetical (a, b, c) | Among the 91 | Among the 493 | Nonuse difference |
|---|---:|---:|---:|
| (10, 10, 19) | 19/91 | 99/493 | +0.80 pp |
| (11, 10, 18) | 18/91 | 100/493 | −0.50 pp |

The swap exchanges nonuse status across four cells. Either sign is possible separately in each of the three strata. The results concern the selected margins alone. Table 5 reports adjusted logistic models with other covariates. We do not assert that every completion reproduces those models, that stratification is causally appropriate or that nonuse is undesirable.

Two additional independent counts, such as a and b, would identify this table. Releasing the full aggregate cross-tab with suitable disclosure review would allow direct verification. Neither step would identify the effect of changing beliefs.

## Extraction and controls

Assume unweighted integer counts, common denominators, and nearest-tenth percentages. Table 3 implies 42.5% of 40, fixing 17. In the opposite direction Table 2 gives 14.1%. The fraction 17/121 is 14.0496%, which rounds directly to 14.0% and via 14.05% to 14.1% under half-up rounding. Thus literal single rounding fails. We retain Table 3 and flag this one exception. All other selected conditional cells agree.

* [Ghana Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7539950/) reports a weighted 130 of 540 citing unsuccessful attempts for at least a year as a reason for expecting difficulty. People can have a history without naming it as a reason. These data cannot be inverted into the Malawi table.
* [US survey Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7784821/) gives four cells summing to 4,711, but its footer prints 4,471. Column counts sum vertically to 2,350 and 2,361 versus 2,359 and 1,261 printed. The Results describe the 42% cell as neither while the displayed headings imply both. The off-diagonal sum survives reversing both axes. We leave the labels unresolved and exclude this table from the Malawi analysis.

[Extraction](paired.py) checks the three pinned XML sources. [Lean](Paired.lean) proves necessity and sufficiency of the rectangle and verifies the sign swap. Enumeration stores aggregate possibilities with exact differences in proportions. [Tests](test_paired.py) verify rounding, nonnegative cells, coverage and sign changes.

[Same model, different evidence about interaction](paired_logit.md) tests what an additive prediction model can recover from these margins.
