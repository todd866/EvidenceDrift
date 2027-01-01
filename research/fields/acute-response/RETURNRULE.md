# Does learning a severity cutoff improve decisions for held-out participants?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRETURNRULE.md). Please use public evidence only.

The rule earned an estimated 8.9 percentage points more documented patient responses than assigning everyone to the pooled active arm. Its advantage fell to 2.4 points when we scored the same decisions by whether symptoms halved. Missing outcomes could erase either gain.

We revisited the [severity split](SEVSEARCH.md) in the same [masked trial extract](https://rdrr.io/cran/rbmi/man/antidepressant_data.html). The previous audit asked how unusual a subgroup difference looked across 222 comparisons. Here we ask what changing treatment assignment would buy compared with two uniform policies. The earlier exploration informed our choice of week, outcome and candidate rules. Holding out participants during fitting cannot undo that choice.

## What counted as success?

A documented response requires a week-six measurement meeting the stated cutoff. All 172 participants remain in the denominator. A missing rating contributes no documented success. Whether the person actually improved remains unknown. The extract removes post-discontinuation observations, omits week eight and samples from three active arms. Placebo denotes the trial comparison, which can involve care in its own right.

| Week-six measure | Learned rule, held out | All active | All placebo | Gain over all active | Range for gain allowing any missing responses |
|---|---:|---:|---:|---:|---:|
| Patient global improvement ≤2 | 43.41% | 34.52% | 30.68% | +8.89 pp | −1.29 to +19.32 pp |
| Hamilton score at least halved | 36.92% | 34.52% | 22.73% | +2.39 pp | −7.78 to +12.82 pp |
| Patient global improvement ≤3 | 68.82% | 64.29% | 55.68% | +4.54 pp | −5.64 to +14.97 pp |

The 34.52% active rates both count 29 of 84. They need not count the same people. The [earlier analysis](MEDRETURN.md) used 64 observed active ratings as its patient-response denominator.

## What did training select?

The [calculation](returnrule.py) repeats four-fold cross-validation 2,000 times, holding out 21 active and 22 placebo participants per fold. Each training set chooses the highest documented patient response at cutoff 2 among 22 policies. These are all active, all placebo or either orientation of each baseline Hamilton split from 14 through 23. Ties follow that order, ascending split and active above first. Each held-out person contributes only under the policy fitted without their fold. Alternative outcomes score those same decisions.

All 8,000 fits chose active treatment on the higher side. Only 3,918 chose 19, the full-sample winner. The mean training estimate was 48.00%. Held-out gain over all active ranged from 5.09 to 10.82 points across the middle 95% of repeated partitions. Those partitions reuse the same people. Their spread measures sensitivity to the split and supplies no population confidence interval.

For each arm we divide the number of documented responders whose assignment agrees with the rule by the total number in that arm, then sum the two terms. This assumes exchangeability within the released comparison and uses the arm fractions as assignment probabilities. It estimates an average under a policy without observing both outcomes for any person. Dividing by the corresponding weighted mass of all matches each repeat gives 41.20%, 35.03% and 65.31% respectively. Under this alternative normalization the Hamilton advantage is only 0.51 points.

## How many missing outcomes would change the answer?

There were 20 missing active and 23 missing placebo ratings. Freeze the learned decisions. A missing active participant affects the contrast against all active only when the rule would choose placebo for them. Their response then counts against the rule. A missing placebo response can only help it. Assigning the two extremes gives the table's bounds, which exclude sampling error.

Starting with all missing outcomes as failures, eight carefully placed active successes suffice to eliminate the first gain. Three suffice for the Hamilton result. These are minimum counts obtained by ranking each missing person's weight across repeats. They say nothing about the likelihood of that pattern.

The direction survived internal refitting. The size depended on the outcome and estimator. An independent trial would have to retain follow-up after discontinuation and specify the drug, comparator, outcome and decision rule in advance to test the clinical interpretation. This exercise supplies no prescribing threshold or estimate of net benefit after harms.
