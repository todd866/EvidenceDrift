# How often can arbitrary specimen labels produce a significant cancer comparison?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFIELDJACK.md). Please use public evidence only.

**61.5% of the time** in a controlled relabelling exercise using the field-level analysis in [Figures 4 and 5 of a breast cancer paper](https://doi.org/10.1038/s41467-026-73163-4). Giving each sample one vote brought that figure to **6.6%**. Both tests used a nominal 5% cutoff. These rates describe this workbook under artificial labels. They do not estimate the fraction of false discoveries in the paper or in oncology.

## Keep the tissue intact and change only the labels

We took the [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC13402668.1/41467_2026_73163_MOESM6_ESM.xlsx) and kept every sample's microscope fields together. Within each two-group comparison we enumerated every way to assign the same number of samples to each group. For example, Figure 4d's HER2-positive comparison has 14 sample labels, ten on one side and four on the other. There are 1,001 ways to choose the four. The field test returned p < 0.05 in **60.5%** of those assignments averaged across six measurements. The sample-mean test did so in **5.9%**.

The artificial groups have no designed biological significance. Yet the difference between two samples can recur across many fields. Counting those fields as independent can give a chance imbalance between groups the appearance of precision. The sample-mean test also misses nominal calibration in some small groups.

Across four Figure 4 contrasts and six Figure 5 contrasts, we evaluated 13,189 group assignments in total, including the observed assignments. Each contrast has six readouts. We averaged rejection fractions with equal weight per readout and contrast. Assignment counts range from 21 to 6,435. Pooling all assignments would give the largest pools more weight.

## What survives with the original labels?

| Comparisons below 0.05 | By field | Same field means, sample jackknife | By sample mean | Whole-sample permutation |
|---|---:|---:|---:|---:|
| Figure 4, 24 tests | 22 | 8 | 8 | 10 |
| Figure 5, 36 tests | 26 | 1 | 2 | 1 |
| Total, 60 tests | 48 | 9 | 10 | 11 |

The jackknife keeps every original point estimate. Changing the uncertainty calculation alone moves 39 of the 48 below-threshold comparisons above it. Giving samples equal weight preserves 56 of 60 directions. Deleting any one sample preserves the field-weighted direction in 45 of 60 comparisons. The evidence for direction and the evidence for precision differ.

Figure 5 compares in situ disease, node-negative invasive disease and node-positive invasive disease in Li-Fraumeni syndrome. [The caption](https://pmc.ncbi.nlm.nih.gov/articles/PMC13402668/pdf/#page=11) gives 53, 21 and 78 fields for both panels. Fig5c has 57, 21 and 78. Fig5d has 73, 15 and 123, representing just 5, 2 and 8 sample labels. The worksheet rows reproduce the reported workbook tests at displayed precision.

## Checks and limits

[Aggregate checker](fieldjack.py) extends the [original audit](STROMAFIELDS.md). It checks the workbook hash, reconstructs all 60 two-sided Welch tests from columns D–I and cross-checks the observed assignment against SciPy. It also doubles every field within its sample as a synthetic control. The field count below threshold rises from 48 to 49. The jackknife and sample-mean p-values remain numerically unchanged.

For each group of k samples we drop each sample in turn and recompute the pooled field mean. The variance estimate is (k−1)/k times the sum of squared deviations of those estimates from their average. We add the two group variances and use a Welch–Satterthwaite approximation with k−1 degrees of freedom per group. This approximation is fragile with only two or three samples. The permutation column instead counts the fraction of whole-sample assignments with a field Welch p-value as small as or smaller than the observed one. This uses the field statistic for ranking only.

Interpreting the permutation column inferentially requires exchangeability. These are observational groups. The artificial-label exercise tests the procedure on a fixed collection of specimens, even if the actual biological groups differ. Sample labels may not identify independent patients. The comparisons overlap, thresholds are unadjusted and the second figure comes from the same study. This check cannot establish a disease trajectory, misconduct or a clinical treatment effect.
