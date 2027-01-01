# What happens to the ovarian cancer predictor on patients it has never seen?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOVSCORES.md). Please use public evidence only.

**Six of the 34 frozen patients labelled non-overlapping have IDs in the 135-person discovery prediction sheet.** Removing those six reduces the published score's AUC from 0.792 to 0.759. That drop is fairly common among equally sized subsets. The sharper problem for clinical use is whether a single numerical cutoff works across cohorts.

The [checker](ovscores.py) joins the [released prediction scores](https://pmc-oa-opendata.s3.amazonaws.com/PMC10414761.1/NIHMS1918576-supplement-MMC4.xlsx) to [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10414761.1/NIHMS1918576-supplement-MMC1.xlsx) by exact sample label before comparing patient IDs. All 135 discovery, 34 non-overlap and 27 overlap IDs match the [previous reconstruction](OVSPLIT.md) set for set. This verifies membership in the score sheets. The underlying fitted objects and preprocessing history remain unverified.

## Which patients count as new?

Each pair compares one refractory tumour with one sensitive tumour. Higher scores predict refractory disease. The 34 frozen scores are distinct.

| Frozen patients retained | Sensitive | Refractory | Correctly ranked pairs | AUC |
|---|---:|---:|---:|---:|
| Frozen_nonoverlap_pred_scores | 22 | 12 | 209/264 | .792 |
| Absent from FFPE_pred_scores | 17 | 11 | 142/187 | .759 |
| Absent from all 158 discovery IDs | 13 | 8 | 69/104 | .663 |

The last row removes seven further patients who were **already excluded** from the 135-person model cohort. It tests selection into the broader study. It cannot attribute the extra drop to training leakage. All scores stay fixed throughout. A fresh fit could change them.

## How unusual is the loss?

For each comparison we counted every subset with the retained response counts, then repeated with counts fixed within primary and metastatic tissue. Entries give the fraction with AUC at or below the observed retained AUC.

| Starting → retained | Response matched | Response and specimen type matched |
|---|---:|---:|
| 34 → 28 | 64,016/316,008 (20.26%) | 8,043/49,504 (16.25%) |
| 34 → 21 | 6,043,633/246,222,900 (2.45%) | 1,260,968/32,672,640 (3.86%) |
| 28 → 21 | 21,234/392,700 (5.41%) | 2,786/27,720 (10.05%) |

The first calculation walks scores in ascending order. Retaining a refractory patient adds one concordance per lower-scoring sensitive patient retained so far. The stratified check instead enumerates refractory sets and counts possible sensitive contributions by tissue type. These are descriptive ranks among observed subsets. Exclusions were not randomised, and the comparisons are nested and exploratory.

## Does the cutoff travel?

[Chowdhury et al., Figure 3D](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414761/) report sensitivity at 98% specificity. Among 83 sensitive discovery patients that target allows one false positive. Using a strict greater-than rule at the second-highest sensitive score detects 14/52 refractory discovery cases and flags 1/83 sensitive cases. **Every cutoff meeting that discovery specificity detects zero of the 12 refractory frozen cases.** Even one detection would cost at least seven discovery false positives. The very same frozen rankings allow three detections before the first false positive when the cutoff is chosen within the frozen cohort.

This is a transport stress test we constructed. The authors did not claim to deploy this threshold. Different fits, specimen preparation and score calibration can preserve rank while shifting the numerical scale. A prospective test needs a locked assay, fitted model and calibration rule.

## Reproduction limits

The frozen overlap AUC also reproduces (.814 versus .81). Direct ranks on FFPE_pred_scores and FFPE_valid_pred_scores give .809 and .940 versus .83 and .91 in the text. Fold averaging, different runs or score versions could matter. We did not resolve these differences. The [released code](https://github.com/WangLab-MSSM/CPTAC_Ovarian_Chemo_Response/blob/48357fd63ccbfe3954f38c8efc558b4f88bd6051/Protein_prediction_refractoriness/Figure_3D_part3.R) references external inputs. No individual records are included in this audit.
