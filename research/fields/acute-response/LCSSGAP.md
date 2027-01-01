# Did the best symptom scores occur together?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLCSSGAP.md). Please use public evidence only.

Three randomised lung cancer trials report the best change for each symptom and the best change in their average. In all six arms, averaging the separate best changes gives a larger apparent gain. In the clearest example, the same 73-person analysis population under the registry's scoring rules gives **6.22 points separately and 2.82 together**. Rounding can account for at most 0.055 points of that gap.

This is an expected mathematical consequence of allowing the best visit to vary by symptom. The registries usefully report both quantities. A reader combining individual peaks into a description of how well people felt risks inventing a visit they never had.

## What the records say

These are older results identified while following up [the TBCRC049 best-visit analysis](SYMPTOMWEIGHTS.md). The Lung Cancer Symptom Scale has six symptom items and three further items covering distress, interference and quality of life. We orient changes so positive means improvement. Separate is the average of the six reported mean peak improvements. Together is the reported mean peak improvement in the six-item average (ASBI). N is the ASBI denominator. The last column allows for unequal denominators and rounding under the assumptions below.

| Registry and outcome | Arm | N | Separate | Together | Minimum gap¹ |
|---|---|---:|---:|---:|---:|
| [NCT00102804 #7](https://clinicaltrials.gov/study/NCT00102804?tab=results) | Pemetrexed + supportive care | 392 | 6.60 | 3.70 | 0.62 |
| Same | Placebo + supportive care | 195 | 6.58 | 3.80 | 1.88 |
| [NCT01168973 #5](https://clinicaltrials.gov/study/NCT01168973?tab=results) | Ramucirumab + docetaxel | 455 | 10.08 | 6.10 | 0.50 |
| Same | Placebo + docetaxel | 456 | 10.07 | 6.90 | 0 |
| [NCT01703091 #6](https://clinicaltrials.gov/study/NCT01703091?tab=results) | Ramucirumab + docetaxel | 73 | 6.22 | 2.82 | 3.34 |
| Same | Placebo + docetaxel | 79 | 10.62 | 6.93 | 2.67 |

¹ Conservative lower bound rounded down. Zero means the summaries do not force a positive gap. Across the nine-item totals the separate means also exceed the joint means in all six arms. Four of those six gaps remain strictly positive under the same bounds.

In the larger docetaxel trial the separate averages are nearly tied. The joint score favours placebo by 0.8 points descriptively. The tiny ordering difference between separate averages is within rounding uncertainty. These comparisons establish neither a treatment ranking nor a clinically meaningful difference.

## Why the order matters

For a person with improvement d(j,t) on symptom j at visit t, the average of the item maxima is at least the maximum of the visit averages. Equality requires a visit attaining every item maximum together when all items have the same visit set. If individual items have extra visits, missing forms can also create a gap. Aggregate summaries cannot identify which people experienced asynchronous relief or whether it lasted. The first registry separately reports time to worsening in outcome 4, a different question from duration of improvement.

We assume that everyone in the composite analysis contributed to each corresponding item analysis, using the same baseline and eligible complete visits. Matching denominators alone cannot prove that assumption. The second registry explicitly describes complete-item scoring. The first labels the endpoint maximum improvement without the detailed sign convention in the other two. We interpret its positive numbers as improvement.

For an item with n observations, reported mean y and standard deviation s, let m be the composite subset size. Round y down and s up by half a displayed unit. The subset mean is at least the larger of

* (n y − 100(n − m)) / m, because excluded improvements cannot exceed 100
* y − s √((n − m)/m), from the between-group contribution to total variance.

Average those bounds and subtract the composite mean rounded up. This protects against different participants being excluded from different items. It does not address sampling error or selective follow-up.

## Selection and checks

The [checker](lcssgap.py) includes the ClinicalTrials.gov query, outcome numbers and hashes of the results objects. The query returned 18 records on 2 January 2027 Perth time. We selected tables with unadjusted means, standard deviations and item counts for all nine LCSS items and both composites. [NCT02411448](https://clinicaltrials.gov/study/NCT02411448?tab=results) reports least-squares means and was excluded. All three included trials list Eli Lilly and Company as lead sponsor. This is a shared reporting practice within one sponsor's trials, a poor basis for estimating how common the practice is across oncology. We checked current registry entries, without establishing when the analysis rules were first specified.
