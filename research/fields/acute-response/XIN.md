# Two markers in a breast cancer review trace to one marker in nested groups

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FXIN.md). Please use public evidence only.

[Xin et al., Table I and Figure 4](https://www.europeanreview.org/wp/wp-content/uploads/284-291-Diagnostic-value-of-microRNAs-in-breast-cancer-a-meta-analysis.pdf#page=5) give two blood results from Antolín et al. They carry a combined 8.98% weight. Both forest rows report an odds ratio of 42.00 with the same 95% interval, 9.32–189.25. Pooling them narrows that interval to 14.49–121.77. **The supposed second result adds precision without adding an independent cohort.**

## Follow the percentages back to the figure

The [primary paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC4405843/) measured both markers in 57 patients and 20 controls. It reports that miR-141 did not discriminate. Its [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC4405843.1/12885_2015_1238_Fig2_HTML.jpg) gives the two operating points below for miR-200c at the same cutoff, 0.165.

| Review entry | Sensitivity / specificity in review | Where the numbers appear in the primary study |
|---|---:|---|
| Antolín a, miR-141 |90% / 70.2%|Figure 2A, miR-200c, all 57 cases|
| Antolín b, miR-200c |90% / 79.5%|Figure 2C, miR-200c, 44 stage I–III cases|

The review gives both entries 57 cases and 20 controls. The second source group excludes 13 stage IV cases. Even if each group had been transcribed correctly, treating these comparisons as independent would reuse controls and cases.

There is a second inconsistency. With 20 controls, empirical specificity moves in five-point steps. The percentages are consistent with the opposite class orientation (18/20, 40/57 and 35/44). This is a possible interpretation, not a recovered confusion matrix. Neither pair of printed rates produces an odds ratio of 42 by multiplying the sensitivity and specificity odds. Enumerating positive integer cells with margins 57 and 20 reproduces the forest point estimate at 54 true positives and 14 true negatives, with a near-identical Wald interval. That would imply 94.7% sensitivity and 70% specificity. The underlying analysis sheet is needed to resolve the discrepancy.

## What changed in the synthesis?

[Replay](xin.py) uses all 17 printed effects in Figure 4, estimates log-scale standard errors from the intervals and refits inverse-variance DerSimonian–Laird random effects after each change. The printed overall result was 17.96 (11.42–28.24), I² 72.6%. Rounding the input intervals accounts for small replay differences.

| Scenario | Pooled odds ratio | 95% interval |
|---|---:|---:|
| Both printed rows |17.96|11.43–28.24|
| Keep one printed row |17.25|10.87–27.38|
| Replace both by the all-stage orientation scenario above |16.63|10.56–26.21|
| Omit both unresolved rows |16.50|10.29–26.45|

The overall association survives. The blood subgroup loses its apparent replication. A single printed effect retains roughly 41% more log-scale standard error than the published two-row combination. Keeping one is a dependence check, not an endorsement of that effect.

Table I sums to 2,722 case and 2,446 control entries. Counting Fu, Matamala and Antolín once each recovers the review's 2,351 and 2,230 exactly. Figure 4 retains all three Fu rows and both Matamala rows as well. Keeping one row from each of the three sets in every possible combination gives pooled estimates from 14.66 to 17.25. This tests sensitivity to repeated contributions. It cannot determine the correct covariance or establish shared participants by surname alone.

## The lead that brought us here

The [Shimomura source, Table 2](https://doi.org/10.1111/cas.12880) gives 91.0% accuracy, 88.3% sensitivity and 93.4% specificity for **miR-1246 alone**. The review places 91.0% and 88.3% in the sensitivity and specificity columns. It lists 1,260 cases where the source has 1,206 test cancers and 54 separate benign samples. [Our earlier audit](FIVEBREAST.md) concerns the five-marker index, a different score.

Shimomura appears in Figure 2a but disappears in Figure 2b and the final Figure 4. We therefore do not attribute the final pooled estimate to that extraction error. The replay includes hypothetical add-backs using rounded rates only to illustrate why correcting the row and excluding it are different operations.

The review PDF used for transcription has SHA-256 e9a6d56f20bd9416f0833409e8d0e0363ad3db7f9cb151313e45ccc89d5f9730. This audit addresses the odds-ratio plot. It does not reproduce the separate diagnostic ROC model or demonstrate a change in clinical guidance.
