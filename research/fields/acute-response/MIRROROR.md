# Does it matter which antidepressant gets the review?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMIRROROR.md). Please use public evidence only.

If one review compares A with B and another compares B with A, how often do readers get a different answer? Across nine drug pairs we could check 41 outcomes both ways. **Only one changed whether the printed 95% interval excluded equal odds.** It was the [100-person denominator error](HMCR100.md) that prompted this search. We found no second case in the remaining 40, and no pair of intervals excluding equality in opposite directions.

That agreement hides a different problem. In **19 of 41** comparisons the reported number of studies or participants changed. Among the 22 with both counts equal, five had an odds ratio or interval limit that rounding alone could not reconcile. Even an exact match can hide different event counts. A review is a poor substitute for the underlying trial record.

| Pair | Outcomes checked both ways | Both counts equal | Equal counts but estimates or limits differ beyond rounding |
|---|---:|---:|---:|
| Citalopram / escitalopram | 5 | 0 | 0 |
| Citalopram / fluvoxamine | 4 | 4 | 0 |
| Citalopram / sertraline | 4 | 0 | 0 |
| Duloxetine / escitalopram | 5 | 4 | 2 |
| Escitalopram / sertraline | 5 | 3 | 0 |
| Fluvoxamine / milnacipran | 5 | 2 | 0 |
| Fluvoxamine / mirtazapine | 4 | 4 | 0 |
| Fluvoxamine / sertraline | 5 | 1 | 0 |
| Mirtazapine / sertraline | 4 | 4 | 3 |

## What explains a difference?

**A table heading can mislead.** For withdrawals, the [fluvoxamine review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4171125/) lists three studies and the [milnacipran review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164845/) lists two. Both count 240 participants. The fluvoxamine authors describe two trials yielding three comparisons, with Ansseau split into two entries. Counting the entries as independent replications would manufacture a third trial. This alone does not show that the pooled analysis counted anyone twice.

**Different numbers can support the same conclusion.** For withdrawals due to adverse effects, [mirtazapine](https://pmc.ncbi.nlm.nih.gov/articles/PMC4158430/) gives 2.88 (1.43–5.77) against sertraline. [Sertraline](https://pmc.ncbi.nlm.nih.gov/articles/PMC4163971/) gives 0.35 (0.17–0.74) in reverse. The points agree within rounding. The reciprocal of 0.74 is about 1.35, too far from 1.43 to explain by rounding. Both reviews report two studies and 596 participants. Both find higher odds of these withdrawals on mirtazapine. The cause of the numerical difference remains open.

**Similar numbers can hide different inputs.** For remission, [duloxetine](https://pmc.ncbi.nlm.nih.gov/articles/PMC4169791/) and [escitalopram](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164382/) give 1.11 and 0.90 for failure to remit. The point estimates look reciprocal. The [forest plots](HMCR100.md) disagree on all six arm event counts. The lower limit 0.76 and opposite upper limit 1.29 also fail the rounding check.

## What was tested

The [extractor](mirroror.py) pins seven public PMC XML versions by SHA-256, including [citalopram](https://pmc.ncbi.nlm.nih.gov/articles/PMC4204633/). We selected accessible Cochrane tables from a Europe PMC title search for “versus other antidepressive agents” and its hyphenated variant. This convenience sample contains overlapping trials and review teams. It cannot estimate an error rate for psychiatry.

For each of 21 possible pairs we looked for acute response, acute remission and withdrawals for any reason, inefficacy or adverse effects. Of 105 slots, 56 had no usable estimate in either direction and eight had only one. The script emits both table locators, counts and original values for each matched slot. A missing match says nothing about whether a trial exists.

Reversing the drugs or complementing the event inverts an odds ratio and swaps the interval ends. Doing both cancels. The code orients signs to failure or withdrawal on the alphabetically first drug relative to the second. It compares identical orientations directly and checks whether reciprocal values within half a hundredth of each printed number could multiply to one. Of 41 pairs, 35 intervals included one on both sides and five excluded it in the same direction on both sides.

This tests published tables. Definitions, observation windows, imputation, search dates and multi-arm handling can legitimately differ. A change in statistical significance is neither a test of the difference between estimates nor evidence that a prescribing decision changed.
