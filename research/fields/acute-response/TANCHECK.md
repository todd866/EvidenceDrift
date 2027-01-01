# Do cancer markers work better in plasma than in tissue?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTANCHECK.md). Please use public evidence only.

[Tan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6497823/) describe better diagnostic accuracy with plasma or saliva. Their discussion of heterogeneity also reports a negative meta-regression. We reproduced the higher pooled sensitivity. **Only three of the 12 non-tissue rows have an exact tissue counterpart.** In two of those three comparisons plasma sensitivity was lower.

## What changes when we hold the marker fixed?

Each line compares plasma with tissue from the same publication, cancer and marker number in [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6497823/#T0001). Changes are percentage points, plasma minus tissue.

| Marker | Cancer | Sensitivity change | Specificity change |
|---|---|---:|---:|
| 0013958 | Lung adenocarcinoma | −8.8 | +13.7 |
| 0000181 | Gastric | +45.1 | −64.6 |
| 0000190 | Gastric | −30.7 | +19.2 |

One result drives the average sensitivity gain. Equal weighting gives +1.9 points sensitivity and −10.6 specificity. Leaving one comparison out gives sensitivity differences from −19.8 to +18.2 points. There is a plausible fourth pair. Tan labels the two Sun rows 0000520 and 0000521. [Sun et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13078270/) describe 0000520 in both specimens. Including that pair gives +8.6 and −8.3 points. The comparison is sensitive even to how we match names.

These are descriptive contrasts. The cohorts, thresholds and controls can still differ within a paper. Adjacent tissue and blood from unaffected people answer different questions. These results cannot isolate the effect of changing specimen in the same patients.

## How much do two Li rows matter?

The [forest plot](https://pmc.ncbi.nlm.nih.gov/articles/PMC6497823/#F0003) shows 98% sensitivity for Li T(a). Table 1 gives 0.974, consistent with 118/121 after rounding to a count. [Ouyang et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7345955/#tab2) give 0.794 with the same 0.811 specificity for **tissue**. Their two plasma rows have very different operating points. Changing digits alone cannot resolve the specimen conflict.

| Reconstruction | Non-tissue sensitivity | Non-tissue specificity | Gastric sensitivity | Gastric specificity |
|---|---:|---:|---:|---:|
| As printed | 83.9% | 70.4% | 79.8% | 70.6% |
| Change 0.974 to 0.794 only | 81.2% | 69.9% | 77.7% | 70.4% |
| Substitute both Ouyang plasma rows | 78.7% | 76.7% | 75.6% | 75.0% |
| Omit both Li rows | 79.8% | 70.1% | 76.0% | 70.4% |

Tissue stays at 75.0% sensitivity and 74.8% specificity. The non-tissue sensitivity lead survives all four fits. **The specificity difference changes sign** with the plasma substitution. That scenario holds Tan's 121 cases and 121 controls per row fixed and uses both plasma rate pairs regardless of their disputed ordering. It is a stress test. [The conflicting extractions](LISCOPE.md) cannot adjudicate the original thresholds.

## Checks and limits

The [checker](tancheck.py) multiplies each printed rate by its denominator and rounds to the nearest count. All 64 estimates and 127 of 128 exact binomial interval endpoints match Figure 3 to display precision. For Zhao Q(b), 22/105 gives an upper specificity limit of 30% against 29% in the plot. Row denominators sum to 2,400 cases and 2,285 controls. The abstract reports 2,295 controls. Neither sum measures unique people when cohorts recur.

The [bivariate binomial fit](girows.py) treats rows as independent. It reproduces the rounded overall and specimen and gastric subgroup sensitivity and specificity. Changing quadrature order from 40 to 64 moved each estimate by under 0.01 percentage points. The original model files and within-person correlations are unavailable here. The matched averages use printed rates directly and a different weighting scheme, so their difference from the pooled contrast cannot be attributed solely to matching.
