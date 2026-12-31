# What would a more elaborate depression score buy?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSCORE_PRICE.md). Please use public evidence only.

At 10% prevalence, switching from a PHQ-9 total to a bi-factor score would flag about **49 additional interview-positive people and 167 additional interview-negative people per 10,000 screened**, on net, if the published validation differences transferred. Which trade is preferable depends on what happens after the flag.

The [Danish MDI audit](DK_DETECT.md) showed that no set of ordered thresholds could fully recover interview categories there. That alone cannot tell us whether preserving the pattern of item responses would help. A [different study using the PHQ-9](https://pmc.ncbi.nlm.nih.gov/articles/PMC9393567/) directly compared three ways of weighting responses to the same nine questions against a simple total. All ultimately produce scalar scores. None tests access to richer clinical histories.

## What the validation studies found

The investigators calibrated on 24 studies and validated on 17 others with 4,252 people, including 568 with major depression on the SCID interview. Area under the ROC curve improved by only 0.006–0.007. The operational differences at the chosen cutoffs are easier to interpret.

| Scoring method vs total | Sensitivity change | Specificity change | Net additional true positives | Net additional false positives |
|---|---:|---:|---:|---:|
| Single factor | +3.56 pp | −1.74 pp | 35.6 | 156.6 |
| Two-dimensional, cognitive-affective score | +5.03 pp | −2.57 pp | 50.3 | 231.3 |
| Bi-factor, general score | +4.86 pp | −1.85 pp | 48.6 | 166.5 |

The first two columns come from [Table 4](https://doi.org/10.1017/S0033291721000131). The last two are expectations per 10,000 at an illustrative 10% prevalence. Net counts conceal switches in both directions. Table 3 concerns calibration and its cells sum to 4,542 per rule. The methods describe sampling weights. We use no Table 3 cells as raw validation counts.

## The decision depends on the next step

Suppose the only losses are a missed interview case and a false positive. Let r be the loss from one miss divided by the loss from one false positive. At 10% prevalence the bi-factor score breaks even against the total when 48.6r = 166.5. Moving from that score to the two-dimensional method gains just 1.7 further true positives for 64.8 further false positives.

| Assumed prevalence | Total to bi-factor switch | Bi-factor to two-dimensional switch |
|---|---:|---:|
| 5% | 7.23 | 80.47 |
| 10% | 3.43 | 38.12 |
| 13.36% (568/4,252) | 2.47 | 27.47 |
| 20% | 1.52 | 16.94 |

Read across each row as r rises. Below the first boundary the total wins, between them the bi-factor wins, and above the second the two-dimensional score wins. Neighbouring choices tie at the exact boundaries. For example, with a miss priced at five false positives, the preferred rule changes between 5% and 10% prevalence even with identical accuracy. The single-factor method never wins on these point estimates.

The published criterion of maximising sensitivity plus specificity effectively sets r to (1 − prevalence)/prevalence under this loss model. At 10% prevalence that means one missed case counts as much as nine false positives. **A seemingly neutral scoring criterion already specifies a trade between errors.** This mathematical equivalence says nothing about what the researchers personally value.

## What remains unresolved

The bi-factor sensitivity difference has a bootstrap 95% interval of −0.41 to +10.41 percentage points and the specificity difference spans −4.14 to +0.09 points. All three intervals for combined improvement include zero. The switch points apply only to rounded central estimates. Marginal intervals cannot supply joint uncertainty for the winning method. No advantage over a retuned total at equal referral capacity is established here.

Interview agreement is an intermediate outcome. A brief second assessment and automatic treatment after a flag have different consequences. To evaluate either pathway we need the people whose classifications changed, what clinicians did next, and their later function, distress and adverse effects. [Follow-up in Hong Kong](HK_ROUTE.md) illustrates why recognition alone cannot settle this.

[Lean](ScorePrice.lean) verifies the ordering for nonnegative rational weights after scaling to integers. [Python](score_price.py) reads the published estimates from optional PMC9393567 JATS XML and checks all pairwise intersections using exact fractions. The scripts use aggregate results only.
