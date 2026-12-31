# Does picking more winners improve the expected response?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNETWORK.md). Please use public evidence only.

Across the same [124 later active comparisons](TRANSFER.md), adding the rest of the treatment network to a direct comparison model increased correct rankings from 67 to 73. The estimated change in the response rate of the chosen arm was −0.001 percentage points. That is effectively a tie.

| How the network changed the direct model's choice | Comparisons | Average observed response gap |
|---|---:|---:|
| Switched to the higher rate | 14 | +7.50 percentage points |
| Switched to the lower rate | 8 | −13.14 percentage points |
| Kept the choice | 102 | 0 |

A correct ranking earns one hit however small the difference. Choosing a treatment earns the rate in that arm. [Lean](Network.lean) verifies an illustrative counterexample and why identical picks imply identical rewards. [Python](network.py) performs the empirical calculation on [GRISELDA V2](https://doi.org/10.17632/83rthbp8ys.2). This comparison uses trial averages and observed outcomes, with sampling error on both arms.

## Baselines and sensitivity

* In 212 placebo comparisons both models and the earlier simple rule always chose the drug. All got 201 right. This test gives no evidence of added skill over always choosing active treatment.
* Against active comparators the original mean-difference rule got 64 right. Direct log-odds weighting gave 67. The network gave 73, or 74 without the extra variance allowance.
* Removing every earlier trial containing both target drugs left 122 connected tests. Indirect evidence alone got 55 right against 72 for the full network on those same tests. In this selected set each pair already had previous direct evidence. This is no estimate for previously unstudied pairs.
* For the network minus weighted direct model the descriptive 95% whole-pair bootstrap range was −1.10 to +0.89 percentage points for response and −1.23 to +0.68 for remission (estimate −0.15). Omitting each evaluation pair in turn gave mean response differences from −0.18 to +0.33. Weighting by randomised target-arm sample size instead gave +0.14. Neither harm nor a reliable gain follows.

## Model and scope

The [original publication](https://pubmed.ncbi.nlm.nih.gov/29477251/) used network meta-analysis. This is a separate retrospective benchmark. Each test uses only earlier numeric publication years. We exclude undated studies and interpret dates as a proxy for availability. Trials with numeric response can train the log-odds models even if remission is missing. Both test endpoints are required. The original rule also required both for training. Compare the two log-odds models to hold that distinction fixed.

Within each training study we pool dose counts by drug, add 0.5 to both event and nonevent cells of all included arms if any cell is zero, and regress log odds on drug indicators with a study intercept. Inverse-variance weights include an illustrative 0.25²/2 per arm on top of reciprocal event and nonevent counts. We eliminate the intercept by weighted centring. Direct fits use only target arms, full fits use every eligible arm. A contrast must be estimable in the connected graph. Evaluation averages dose contrasts as in the earlier benchmark. Differences between doses, trial populations and comparators may violate this model's common effect assumption.

We resample whole drug pairs 20,000 times with predictions fixed. This captures variation in the tested mix of pairs, leaving shared trials, drugs, historical estimates, publication selection and extraction uncertainty unresolved. The sheet-order and first-appearance diagnostics use no evidence about who sponsored or designed a trial. They cannot identify sponsor effects. Exploratory audit, independent review pending.

[How does the observed response gap differ by publication status?](PUBLICATION.md)
