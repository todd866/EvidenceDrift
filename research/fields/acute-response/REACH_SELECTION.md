# Would retraining REACH VET reach five more patients each month?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FREACH_SELECTION.md). Please use public evidence only.

A [2025 VA modelling study](https://doi.org/10.1038/s44184-025-00143-9) reports a small gain in identifying veterans with a subsequent recorded suicide attempt or suicide death. Its conclusion translates this into about five additional patients receiving care each month. The comparison held the number flagged fixed. It measured neither additional care delivered nor events prevented.

## Reconstruct the five

The researchers refitted models in five selected months of 2021. One used the full population and one used veterans identified through Veterans Justice Programs contact. Both targeted a combined outcome. The full model was itself refitted, so this comparison does not directly measure improvement over the deployed suicide mortality model.

For veterans with justice programme contact, the authors matched the number of flags each month, averaging 672. The reported pooled positive predictive values were 11.7% and 12.4%. Multiplying the difference by 672 gives **4.704**. This is approximate because separately pooled proportions times average capacity need not recover the mean difference in monthly counts.

At equal capacity a net gain of five recorded cases among those flagged would mean five fewer flags for people without a recorded event. At least five people would enter the list and as many would leave. The actual turnover could be larger. A person without a recorded event may have benefited from existing care. The authors acknowledge that prevention was already operating. They report no improvement in identifying deaths and describe the predictive difference as statistically non-significant. Overlap of separate intervals is no substitute for a paired comparison.

## Why fitting both models the same way does not cancel optimism

The authors acknowledge using the training data for evaluation and expect performance to decline on unseen observations. They argue that using the same training methods protects the comparison. A small counterexample shows why the *difference* can also decline.

Consider 1,344 synthetic candidates near the selection threshold. Flag half. Divide them into equal groups using an irrelevant categorical predictor. Everyone has an independent 11.7% chance of a recorded event. Fit each group's event fraction and take the highest-scoring half of the groups. Resolve ties independently of outcomes.

* The local fit uses the candidates themselves.
* The pooled fit uses those candidates plus nine independent blocks of the same size and risk. It selects the same number from the original candidates.
* Evaluate both on the original candidates, then on an independent block with the same group structure.

|Number of groups|Local training hits|Pooled training hits in target block|Apparent gain|Expected gain on new data|
|---:|---:|---:|---:|---:|
|2|83.32|80.11|3.21|0|
|4|86.43|81.09|5.33|0|
|8|90.68|82.45|8.23|0|
|16|96.45|84.29|12.16|0|

These are expected counts from binomial probabilities, without a lucky simulation seed. Each rule expects 78.624 hits on new data. With four groups and risks from 5% to 20%, the training advantage ranges from 3.61 to 6.64. The block sizes, grouping and equal-risk assumption are illustrative. The published 11.7% sets a scale. This is not an estimate of bias in the VA models or a reconstruction of their logistic regressions.

[Python calculation](reach_selection.py) sums expected counts above each possible event threshold, capped at the number of groups selected. By exchangeability the target block contributes one tenth of the pooled selected count in expectation. [Lean checks](ReachSelection.lean) prove the fixed-capacity identity and the two-group training versus independent-test distinction. The numerical table is separate.

## What would establish a benefit?

Freeze both fits before the evaluation month. Keep capacity fixed. Record who enters and leaves each list, subsequent attempts and deaths separately, and uncertainty in paired differences allowing for repeated people. This would test prediction under existing care. To compare care policies, prospectively assign which ranking guides outreach under the same staffing budget, preserve ordinary care, and measure actual contact and outcomes across everyone eligible, including those displaced.

There is already a [separate programme evaluation](ALERT_PATH.md) of changes in documented attempts. A [later mortality analysis](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2836124) found a 24-month suicide mortality hazard ratio of 0.92 (95% CI 0.68–1.24) after accounting for period and cohort differences. That interval allows benefit or harm. Neither study evaluated the proposed change in ranking.
