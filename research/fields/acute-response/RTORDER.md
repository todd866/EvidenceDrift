# Is there a natural order from oesophageal cancer to brain metastases?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRTORDER.md). Please use public evidence only.

[Shokr et al. (2025)](https://doi.org/10.1186/s12885-025-15038-3) report a single cancer-type coefficient of −0.29 (95% CI −0.45 to −0.13, p < 0.01) and describe better survival with statins in four cancer groups and worse survival in two. **What does one unit of cancer type mean?** We found no definition of that unit or coding key in the article. A single slope cannot establish all six directions.

## The pooled result checks out

We transcribed all 11 overall-survival rows in [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12570484/#Tab3). Counts sum to 1,434/2,128 versus 3,777/5,729. All 11 odds ratios agree to two decimals. Inverse-variance DerSimonian–Laird pooling of log odds ratios gives **1.291 (0.988–1.688), I² 69.9%**, reproducing the reported result. The [brain-metastasis denominator issue](BRAINVISIT.md) reaches this table too, as 1/15 versus 2/15. Removing that row gives 1.306 (0.995–1.714). Neither interval excludes one. We did not substitute reconstructed patient counts for estimated survival probabilities.

## Same observations, different ranks

[Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12570484/#Fig2) labels five horizontal positions. Head and neck cancer has a row in Table 3 but no separately labelled position. We tested a possible interpretation of the single coefficient. We assigned the six distinct sites ranks 1 through 6, fit a linear random-effects meta-regression and repeated it under all 720 assignments. The counts, groups and sampling variances never change. Each fit re-estimates residual heterogeneity by restricted maximum likelihood and uses a Knapp–Hartung t test with nine degrees of freedom.

| Diagnostic | Result |
|---|---:|
| Smallest to largest two-sided p | 0.00056 to 0.99409 |
| Orders with p below 0.05 | 210/720 |
| Orders with p below 0.01 | 124/720 |
| Alphabetical order using the checker's English labels | p = 0.738 |
| Reversing any order | Opposite slope, same p |

One ordering matches the published slope and both confidence limits to two decimals. It is glioblastoma, oesophageal, prostate, head and neck, NSCLC, then brain metastases. **That ordering disagrees with the figure.** None of the six ways of inserting the unlabelled category while preserving the displayed order reproduces all three numbers under this estimator. We cannot recover the authors' model from a numerical match. The ranks are a sensitivity experiment. Their frequencies are neither a permutation p value nor evidence that anyone searched for significance.

## Does any between-site signal survive?

Yes, under some assumptions. A separate mean per cancer group avoids imposing an order. We treat the published rows as independent and use approximate binomial log-odds variances throughout.

| Unordered comparison | Result |
|---|---|
| Common effect within each site | Between-group Q = 24.57 on 5 df, p = 0.00017 |
| Shared residual heterogeneity estimated by REML, Knapp–Hartung | F(5, 5) = 3.57, p = 0.094 |
| Same model excluding the oesophageal study | F(4, 5) = 2.33, p = 0.189 |
| Same model excluding the brain-metastasis study | F(4, 5) = 4.29, p = 0.071 |
| Only sites represented more than once, prostate versus NSCLC | F(1, 5) = 7.34, p = 0.042 |

These exploratory comparisons answer different questions. The last contrast merits investigation. It cannot establish whether statins help or harm an individual patient. A global difference test also cannot establish each subgroup's direction. Nine of the 11 printed individual intervals include one. The exceptions are Moyad and Chen.

## Where the clinical interpretation breaks

Five studies concern prostate cancer and two concern NSCLC. Each remaining site has one study. The [glioblastoma study](https://doi.org/10.1007/s10637-020-00992-5) was single-arm and compared one-year survival with historical controls. The [brain-metastasis trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC7838650/) randomised treatment. The review prioritised survival closest to five years when several time points were available. A one-year historical comparison and a randomised comparison have different sources of uncertainty even if their results occupy adjacent rows.

[Lean 4.37.1](SiteOrder.lean) proves that an injective recoding with a left inverse preserves the predictions available to a categorical model. It gives a three-site counterexample for an integer linear trend. It also proves a separate identification limit for additive integer scores. For a site represented once, any shift in its effect can be cancelled exactly by the opposite shift in its study offset without changing a single observation. Random-effects assumptions constrain those offsets. The trial rows alone cannot verify those assumptions.

The [Python reconstruction](rtorder.py) pins the two source images and checks every rank reversal. To reproduce the original coefficient directly we need the study-level design matrix, weighting and variance options, and the coding of the head and neck study. To test clinical effect modification we would also want comparable follow-up horizons and within-study contrasts across cancer sites.
