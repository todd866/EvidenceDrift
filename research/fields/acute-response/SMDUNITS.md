# The numbers match. What does 0.24 measure?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSMDUNITS.md). Please use public evidence only.

In a [Cochrane review of mental health prevention](https://pmc.ncbi.nlm.nih.gov/articles/PMC10594594/), the abstract, findings table and Analysis 6.11 agree on **0.24 (95% interval −1.28 to 1.76)** for distress/PTSD symptoms in children. All refer to two studies and 448 participants. Two questions survive that perfect numeric match.

* **Units.** Analysis 6.11 labels the estimate a mean difference. The abstract and findings table call it a standardized mean difference. A raw difference of 0.24 scale points cannot be interpreted as 0.24 standard deviations without a conversion. The findings table invokes a standardized effect-size benchmark.
* **Direction.** The findings table says higher scores indicate worse symptoms and places the intervention group 0.24 SD higher. Its interpretation suggests a small reduction. The main results narrative describes little or no difference. The interval spans zero and the authors rate the evidence low certainty. This comparison does not establish benefit or harm.

The contrast is indicated prevention versus control at 0–1 months. The same review reports functional impairment in 448 participants in Analysis 6.4. A system linking on sample size alone could assign the wrong endpoint. We have not reconstructed the trial-level scales to adjudicate the unit conflict.

## What passed the arithmetic checks?

We repeated the [abstract screen](SMDSCREEN.md) with a different sampling frame. We required open access in Europe PMC and removed the depression keyword to include cross-field comparators. The search retained MED records in the Cochrane Database of Systematic Reviews with SMD in the abstract, 2000–2025. This is a separate sample and overlaps the original.

Of 34 records, 18 yielded 77 parseable estimates. Two triggered earlier arithmetic checks, the child depression sign and the HIV anxiety denominator. Among the **75 that passed**:

| Analysis-table linkage | Estimates |
|---|---:|
| Same count, estimate, limits and standardized label | 58 |
| Same four numbers, raw mean difference label | 1 |
| Same estimate and limits, different count | 2 |
| No qualifying match | 14 |

We checked the three discrepant matches against their outcome descriptions. The two count differences were as follows.

* [Welfare-to-work and maternal mental health](https://pmc.ncbi.nlm.nih.gov/articles/PMC5846185/), T3, Analysis 3.1. Four studies, −0.07 [−0.15, 0.00]. Abstract and narrative give 8,873 participants. The analysis table gives 8,904. The reason for the difference is unresolved.
* [Eosinophilic esophagitis](https://pmc.ncbi.nlm.nih.gov/articles/PMC10358040/), biologics versus placebo, continuous endoscopic improvement, Analysis 3.27. The abstract gives one study and 11 participants. The table gives three studies and 197 participants. The main text reports 115 plus 82. All give 2.79 [0.36, 5.22]. The review retains very low certainty.

The [checker](smdunits.py) links within each article by exact numeric fields, preferring complete matches before testing partial ones. It reads public PMC XML, depends on the pinned [abstract parser](smdscreen.py), and prints a fingerprint. A numeric match does not verify clinical meaning. Unlinked rows may simply have different formatting. No prevalence estimate follows from this selected subset. An automated summary should preserve both source locations and withhold directional labels when units or scale orientation conflict.
