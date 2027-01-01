# How much of the tobacco result measured smoking?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCAPMIX.md). Please use public evidence only.

In [Supplementary Figure S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC13603272.1/behavsci-16-01498-s001.zip) of a [review of integrated school prevention](https://doi.org/10.3390/bs16091498), **64.4% of the weight went to intentions to use tobacco**. The other 35.6% went to reported use. Both rows come from Debenham et al. (2021). The pooled odds ratio of 0.71 describes neither behaviour by itself nor the chance of either event.

## One trial, two outcomes

The [original report](https://doi.org/10.1016/j.ypmed.2021.106794) followed 1,005 adolescents at 14 schools over three years. Its abstract gives odds ratios of 0.66 for recent tobacco use and 0.77 for intentions. Figure S2 reports 0.62 for any use and 0.76 for intentions. The extraction model behind that difference remains unresolved. Different definitions or adjustments could explain it.

Section 2.6 of the review says a participant sample enters each pooled analysis only once. Figure S2's two subtotals each satisfy that condition separately. Its overall line combines both estimates from one trial. The authors acknowledge the single-study limitation. They do not supply a covariance for this pair. Exact overlap among respondents is unknown.

The [calculation](capmix.py) uses the two displayed log odds ratios and standard errors. A conventional inverse-variance random-effects calculation with zero sampling covariance reproduces the weights, Q, confidence limits and Z to displayed precision. We then held those weights and the estimated between-row variance fixed and varied the correlation between the two estimation errors.

| Sensitivity assumption | Odds ratio (95% CI) | Two-sided p |
|---|---|---:|
| Zero correlation | 0.71 (0.58–0.85) | 0.00035 |
| Correlation 0.5 | 0.71 (0.56–0.89) | 0.00323 |
| Correlation 1 | 0.71 (0.54–0.92) | 0.01039 |
| Reported use alone, Figure S2 | 0.62 (0.45–0.85) | 0.00317 |

Variance increases with correlation because both weights are positive. Even its upper bound in this calculation leaves the interval below one. This checks sampling dependence at fixed weights. It cannot estimate the true correlation, validate the heterogeneity model with two outcomes or establish independent replication. A school asking about smoking should see the use estimate and its definition separately.

## How this connects to the mental-health evidence

We followed [Newton et al.](https://doi.org/10.1177/0004867419877948) forward through Europe PMC. Among 22 indexed citing records at retrieval, we inspected selected open reviews. [One systematic review, Table 4](https://doi.org/10.3389/fpsyg.2025.1671822), gives the 947 high-risk students and describes conduct and hyperactivity effects, which the original reports for standalone delivery versus usual teaching. [A narrative review, Table 2](https://doi.org/10.1007/s44192-026-00532-2), lists 2,190 students but preserves the high-risk restriction in the findings. Neither deserves to be counted as an independent treatment trial.

The integrated review did not quantitatively pool psychiatric symptoms. Its tobacco analysis illustrates a separate problem in the same prevention literature. A reader who extracts only the headline number loses which outcome carried most of the weight, just as [a reader who extracts only the sample count](CEBCROWS.md) can lose which students entered the analysis. The common safeguard is to keep the trial, eligible population, comparison, outcome and time attached to each estimate.
