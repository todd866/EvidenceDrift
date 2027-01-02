# An ovarian cancer score trained without ovarian samples

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSERUMSPLIT.md). Please use public evidence only.

A classifier trained on eight **other** cancer types versus general non-cancer samples ranked ovarian carcinomas above general controls with an AUC of **0.942**. Against benign ovarian disease, its AUC was **0.391**. No ovarian sample entered the fitting or threshold selection for that classifier.

This is an exploratory reanalysis of [GSE106817](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE106817), prompted by [differences between comparators in a later review](MIRPOOL.md). [Yokoi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6192980/) explicitly reported difficulty separating ovarian cancer from benign tumours. Here we test how feature count and the disease used in training affect that gap. We used our own models. This analysis raises no allegation about the original study.

## Keep the 320 carcinoma samples fixed

Each cell reports held-out AUC against the indicated comparator. Each model fits a single linear score. AUC counts ties as half and keeps the training orientation even when performance falls below chance.

| Positive training class | Features | General non-cancer (2,759) | Benign ovarian (29) | Borderline ovarian (66) | Other cancers (859) |
|---|---:|---:|---:|---:|---:|
| Ovarian carcinoma | 4 | 0.828 | 0.423 | 0.485 | 0.470 |
| Ovarian carcinoma | 2,565 | 0.951 | 0.405 | 0.467 | 0.419 |
| Other cancers | 4 | 0.829 | 0.422 | 0.482 | 0.468 |
| Other cancers | 2,565 | 0.942 | 0.391 | 0.468 | 0.384 |

The last column always ranks ovarian carcinoma against other cancers, even in the last two rows. The 13 samples labelled OV_others are excluded from the classifier comparisons. Borderline tumours are a separate group because their clinical handling may differ. The general reference group is heterogeneous and includes people with non-cancer tumours.

## What would trigger follow-up?

We fixed the rule before inspecting held-out classifications. A sample is flagged when its score strictly exceeds the training reference group's 95th percentile. Each model and fold gets its own numerical cutoff.

| Ovarian-trained score | Carcinoma flagged | General non-cancer flagged | Benign flagged | Borderline flagged |
|---|---:|---:|---:|---:|
| Four markers | 89/320 | 138/2,759 | 9/29 | 22/66 |
| All markers | 196/320 | 138/2,759 | 20/29 | 40/66 |

The larger model gained 107 detections at the same aggregate general-control false-positive count. Under the benign comparison it flagged a larger fraction of benign samples (69%) than carcinoma samples (61%). With 20 alternate grouped splits the four-marker score flagged 8–11 benign samples and the full score 19–22. Repartitioning reuses the same 29 samples.

For a hypothetical service with p cancers and n negatives, value b per true positive and cost c per false positive, the incremental value of the larger score is

* **General reference** — p × b × 107/320.
* **Benign comparator** — p × b × 107/320 − n × c × 11/29.

[Lean proof](SerumDecision.lean) checks the sign switch when 3103 × p × b < 3520 × n × c, for positive p and b and integer inputs. For instance, at one case per nine negatives with a detection worth nine false alarms, the model preference flips. This illustrative choice is sensitive to small count changes. It assumes these empirical rates transfer unchanged and ignores costs beyond classification. No referral, treatment or health benefit was observed.

## Does the choice of four markers explain the result?

The four probes represent miR-21-5p and miR-200a/b/c-3p, chosen from the preceding review audit. We also drew 40 random permutations of the assay, fitting nested panels of the first 4, 16, 64, 256 and 1,024 markers in each. **In 37 of 40 comparisons**, expanding from 4 to 1,024 raised both general-control AUC and the number of benign flags.

| Inputs | Median AUC vs general controls | Median AUC vs benign disease |
|---:|---:|---:|
| 4 | 0.847 | 0.445 |
| 16 | 0.922 | 0.414 |
| 64 | 0.944 | 0.410 |
| 256 | 0.952 | 0.406 |
| 1,024 | 0.951 | 0.404 |

The permutations share samples and markers. This is sensitivity to feature choice, not 40 clinical replications. More input measurements can make one projection increasingly precise while leaving the clinically relevant distinction unresolved. Feature count alone says little about the intrinsic dimension of the biology.

## Checks on interpretation

* Even without fitting, higher miR-200a-3p alone gives AUC 0.775 versus general controls and 0.380 versus benign disease. The paired difference is 0.395 (sample-level stratified percentile bootstrap 0.301–0.489, 2,000 draws). Restricting to the 110 stage I–II carcinomas gives 0.789 and 0.404. These intervals ignore possible clustering and no multiple-testing correction was applied.
* General controls come from several sources. The paper describes different storage histories, including −20 °C and −80 °C. For miR-21-5p, AUC against the six control sample-title prefixes ranges from 0.330 to 0.866. We did not equate those prefixes to institutions. Collection effects, age, shared disease biology and other mechanisms remain entangled.
* No general control shares a GEO description prefix before the cell suffix with the 320 carcinomas. Comparing miR-200a-3p only within shared prefixes gives 0.372 over 43 carcinoma–benign pairs. Those pairs reuse samples. Grouping limits one kind of leakage and cannot resolve systematic differences between sets. The analysis uses already processed expression values.

## Reproduction

[Analysis](serumsplit.py) reads the [compressed GEO matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE106nnn/GSE106817/matrix/GSE106817_series_matrix.txt.gz) as its sole file argument and verifies SHA-256. Probe identities follow [GPL21263](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL21263). Checked with NumPy 2.6.0, one OpenBLAS thread and Lean 4.36.0.

Five folds use whole description prefixes, seeded at 106817. Each training weight is the class-mean difference divided by the mean of the two within-class variances, with unit denominator for zero variance. The intercept cancels in thresholding and ranking. AUC pools wins and ties only within held-out folds, weighted by pair count. Bootstrap intervals concern individual markers only. This is internal validation, with no independent site test or prospective screening cohort.
