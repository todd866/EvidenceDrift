# What does a collection of trials identify?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fdesign.md). Please use public evidence only.

The [four retention comparisons in Figure 8](https://doi.org/10.1371/journal.pmed.1003959.g008) support comparisons of service packages. Can their combined design separate the effects of refill timing, consultation frequency and delivery method?

**Annual clinical assessment and moving care to community groups remain inseparable in this design.** The problem persists after adding two omitted comparisons from the same trials. A new arm scheduling six-month clinical assessments in the same community groups that already receive three-month supplies would directly address it.

## What the checker does

For arm differences y and component effects b, write y = A b. The user supplies the component definitions and rows of A. For a requested contrast t, [the solver](design.py) returns one of two witnesses, using exact fractions.

* Recovery weights w satisfy Aᵀw = t. For any model satisfying the equations, wᵀy gives tᵀb.
* A free direction d satisfies Ad = 0 and tᵀd = 1. Replacing b by b + kd shifts the requested answer by k with no change to the model's predicted arm differences.

A separate check multiplies the witness back through the original matrix. [Lean](Components.lean) proves the specific ambiguity, recovery and additional-arm result on integer scales. The generic Python solver is tested separately. All results concern structural identification within a specified additive model. Risk bounds may restrict the size of a shift. Interactions and further unmeasured differences can remove apparent identification.

## Applied design

[Plan](design_plan.md) b212570 followed inspection of the trial outcomes. Here are the rows in readable form. Each omits the trial baseline by differencing against its own comparator. See the [schedule check](schedule.md) and [comparison ledger](contrast.md) for source tables.

| Row | Comparison with reference arm | Model terms |
|---|---|---|
| Z6 | Zimbabwe, six-month community vs quarterly facility | annual + community + refill |
| L6 | Lesotho, six-month distribution point vs quarterly facility | annual + community + refill + point |
| I6 | Malawi and Zambia, six-month facility vs quarterly facility | six + refill |
| S6 | South Africa, six-month vs shorter club refills | refill + residual |
| Z3 | Zimbabwe, quarterly community vs quarterly facility | annual + community |
| L3 | Lesotho, quarterly community vs quarterly facility | annual + community |

Annual and six are clinical assessment effects relative to quarterly assessments. Refill changes quarterly supplies to six-month supplies. Point allows a different community distribution method. The residual absorbs South Africa's different baseline supply schedule, collection arrangements and other changes. Both South African arms schedule annual assessments. The two extra rows reuse trial participants. Independent design directions are distinct from independent samples.

| Model | Rank / columns | What can be recovered |
|---|---:|---|
| First four rows, shared components | 4/6 | None of the three timing terms individually |
| All six rows, shared components | 5/6 | Refill = Z6 − Z3. Six = I6 − Z6 + Z3 |
| Allow a Zimbabwe-specific refill shift | 5/7 | Local Zimbabwe contrast only among timing targets |
| Allow separate refill effects in all four settings | 5/9 | Zimbabwe refill only, using Zimbabwe as reference |

The Zimbabwe result assumes the community comparison holds other influences fixed. Under a local refill model the INTERVAL package can trade its consultation effect against its own refill effect. Annual increases of k offset by community decreases of k leave all rows unchanged. In the expanded design a six-month consultation arm with quarterly supplies in the same groups contributes six + community relative to quarterly facility care. Subtracting that row from Z3 isolates annual minus six. A direct within-setting randomisation would avoid borrowing effects across countries. This is a design proposal, without a power calculation.

## A check on pooling assumptions

With shared terms the model predicts equal Z3 and L3 contrasts. Crude retention differences are +1.79 and −0.52 percentage points. A common prediction misses at least one observed contrast by at least 1.15 points. Substituting L3 for Z3 in the same algebra shifts the implied refill contribution from +0.78 to +3.09 points and the six-month clinical contribution from +5.93 to +3.62 points. These are sensitivity calculations using the review's assigned denominators. Substituting L3 constructs a cross-country difference with no randomised pairing.

The underlying means may agree despite sampling error. The two exact sample equations are inconsistent, so no single coefficient vector fits all six sample contrasts exactly. More fundamentally, [Zimbabwe](https://pmc.ncbi.nlm.nih.gov/articles/PMC7172979/) defined loss using a missed collection window of over 90 days. [INTERVAL](https://pubmed.ncbi.nlm.nih.gov/33865471/) used a threshold of 60 consecutive days without ART. South African follow-up was 24 months rather than 12. Those differences need substantive resolution before a pooled component effect could guide practice. The review did not fit this component model.

[Depression CBT](cbt.md) applies the contrast checks to a 76-study network.
