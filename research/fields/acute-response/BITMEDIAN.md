# Where did the same 1.94-month disadvantage for 88 patients come from?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBITMEDIAN.md). Please use public evidence only.

In the [BITES breast cancer example](https://pmc.ncbi.nlm.nih.gov/articles/PMC9235492/), 114 of 686 model scores favour withholding hormone therapy. **For 88 of those 114, neither predicted recurrence-free survival curve falls to 50% by month 84.** The calculation nonetheless assigns each of the 88 a hormone therapy disadvantage of 1.9384 months. That is exactly the gap between the last recorded event times in the two training arms.

We froze [checkpoint 307, the original inputs and full-batch scaling](BITREPLAY.md). This isolates what happens after the model produces two curves per person.

## How a training calendar becomes an individual prediction

The paper compares inverse survival times at probability 0.5. The [implementation](https://github.com/sschrod/BITES/blob/2e176a4e651931bedf8bb96e6d99c16adc2729c2/bites/analyse/analyse_utils.py#L105-L133) takes the first sampled time closest to 0.5 in each arm. When a decreasing step curve stays above half, this picks the start of its final minimum plateau. In this replay the baseline hazard makes its last jump at 81.11704 months with therapy and 83.05544 without. Subtracting gives the same negative score however far above half the two curves finish.

Under the [usual survival quantile convention](https://www.stat.ethz.ch/R-manual/R-devel/library/survival/html/quantile.survfit.html), an unreached median is undefined. No sampled curve hits half exactly here. We compared the first time at or below half, ordering an unreached curve after a reached one and leaving two unreached curves undecided.

| Reaches half by 84 months | People | Nearest rule favours therapy | First crossing favours therapy |
|---|---:|---:|---:|
| Both | 427 | 408 | 408 |
| Without therapy only | 169 | 164 | 169 |
| With therapy only | 2 | 0 | 0 |
| Neither | 88 | 0 | Undetermined |

The rules agree person by person when both cross. In five cases the untreated curve crosses and the treated curve stays above half, yet nearest time favours no therapy. That leaves **21 of 114** negative scores supported by the order of crossings.

For all 88 unresolved cases and all five reversals, the treated curve ends higher and has more area through month 84. Among the 88 the median area difference is +5.06 months (range +3.20 to +8.83), integrating right-continuous steps on the union of the grids. Area answers a different question. It establishes neither pointwise dominance nor clinical benefit.

## What remains unknowable even with both complete plotted curves?

Hold each unresolved curve flat past month 84 and drop it to zero at month 85 or 86. Swap the drop times. Every plotted value stays identical while the median ordering reverses. With independent monotone continuations and no further tail restrictions, 577 to 665 of 686 can favour therapy. These are mathematical possibilities, not extrapolation forecasts. [Lean](BitMedian.lean) proves the endpoint rule above half and the prefix-preserving crossing construction for discrete integer-scaled curves. It does not verify the network or the clinical interpretation.

## Does the published comparison depend on the choice?

| Diagnostic | People | Favour therapy | Match recorded treatment | Two-sided log-rank P |
|---|---:|---:|---:|---:|
| Original replay | 686 | 572 | 302 | 0.00001596 |
| Reverse just the 88 unresolved assignments | 686 | 660 | 250 | 0.01066 |
| Assign everyone therapy | 686 | 686 | 246 | 0.00343 |
| Original rule on orderable cases | 598 | 572 | 232 | 0.000833 |
| First crossing on orderable cases | 598 | 577 | 231 | 0.000994 |

Of the 88, 70 received no therapy and 18 received therapy. Reversing their labels moves them between comparison groups. The separation persists at the nominal 5% threshold, even after excluding all 88. [Agreement versus disagreement](GBAGREE.md) cannot tell us whether following a policy improves outcomes. This audit identifies a failure in extracting a median contrast from a specific example. It supplies no patient treatment advice or evidence of intent.

The [aggregate checker](bitmedian.py) imports the [pinned replay](bitreplay.py) in the same environment. Crossing status and both direction checks survive switching network evaluation to float32 with the same baseline hazards. Verified with Lean 4.37.1 for the two discrete lemmas.
