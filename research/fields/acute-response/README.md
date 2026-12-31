# How much independent evidence supports a faster antidepressant response?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FREADME.md). Please use public evidence only.
**Unit correction** — [One review row combines two randomised trials](STRATA.md). All counts and omissions here use the twelve printed rows.


The [Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4158430/) compares depression-scale response to mirtazapine versus SSRIs. A patient asking about earlier relief, sustained mood, or functioning is asking three different questions. The response margin at one visit cannot tell us whether the same people stayed well.

## Reconstructed results

[check.py](check.py) transcribes the 12 rows from analyses 2.1 and 2.2 in forest order. It reconstructs the printed pooled odds ratios, intervals and Q using a Mantel–Haenszel centre for heterogeneity and random inverse-variance pooling. It re-estimates heterogeneity after each change. OR above one favours mirtazapine. The two times reuse participants.

| Time | Responses, mirtazapine versus SSRI | OR (95% CI) | Range omitting one study | Omissions with p ≥ .05 |
|---|---|---|---|---|
| Two weeks | 386/1314 vs 277/1312 | 1.568 (1.304–1.884) | 1.501–1.623 | 0/12 |
| Acute end, 6–12 weeks | 810/1314 vs 757/1312 | 1.186 (1.008–1.395) | 1.149–1.221 | 7/12 |

The review explicitly identified imputation of response in trial 6 (9 vs 13). The [original abstract](https://pubmed.ncbi.nlm.nih.gov/14658972/) discusses 8 vs 11, also the review's continuous outcome denominators. Do not call the imputed 8/9 vs 6/13 observed responders. Omitting that trial reproduces analyses 2.29 and 2.30. At acute end p moves from .04002 to .05372 and OR from 1.186 to 1.174. The printed sensitivity interval starts at 1.00 after rounding 0.99744. The trial is one of seven omissions crossing the threshold.

We also enumerated adverse reclassifications with fixed arm sizes, decrementing mirtazapine events or incrementing comparator events, excluding zero cells. At acute end the maximum p after two changes is .04906. Three changes put 2,280 of 2,600 arm allocations above .05. At two weeks none of 2,576 eligible three-change allocations does. These allocations have no probability weights. This stress test identifies no erroneous label. A significance threshold is fragile even while the numerical direction holds.

## Who supplied the evidence?

[sponsor.py](sponsor.py) links the review's own trial-level sponsorship assessments to forest denominators. Eleven trials covering 2,590/2,626 participants (98.6%) were rated high risk because the manufacturer funded them. One trial (36 participants) was unclear. Zero were rated low risk. This is participant coverage, not statistical weight. [Response.lean](Response.lean) verifies the denominator arithmetic and shows why observing only two risk strata leaves the third unrestricted without bridging assumptions. No comparison here identifies how much sponsorship affected the result.

The [symptom audit](../mood-items/README.md) asks a different question using fitted continuous item scores. Neither those coefficients nor this review identify which people regained function. No participant data used. Independent verification pending.

[How many early responders also responded at acute end?](PAIRED.md)

[Do remission and response counts agree within each trial?](NESTING.md)

[How did the 2018 network dataset code the same studies?](GRISELDA.md)

[Can earlier trials pick the winner in a later trial?](TRANSFER.md)
