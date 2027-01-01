# How many ovarian cancer patients were new to the prediction model?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOVSPLIT.md). Please use public evidence only.

**Update.** The [published scores now checked against Table S1](OVSCORES.md) confirm the six shared IDs and give a fixed-score AUC of 0.759 after their removal. The original bound below remains valid.

**At most 28 of the 34 patients described as independent could have new patient IDs under the published eligibility rules.** In [Chowdhury et al., Cell, Figure 3D and STAR Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414761/), 29 paired specimens account for only part of the overlap. Another 14 people appear under the same patient IDs with different types of tumour material. That distinction matters when the target is a patient's response to chemotherapy.

## Reconstructing the split

The [aggregate checker](ovsplit.py) reads [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10414761.1/NIHMS1918576-supplement-MMC1.xlsx) and keeps rows labelled sensitive or refractory. It collapses repeat assays within each sheet after checking agreement on age, source, response, neoadjuvant status and tumour type. It prints no individual records.

* FFPE_Discovery_clinical has 168 labelled measurements for 158 IDs. Frozen_clinical has 72 for 64 IDs. **43 IDs match across sheets**, all with matching age, source and response.
* All 29 pairs in FFPEFrozen_overlap_corr_protein map back to matching IDs and tumour types. The other 14 matches comprise six metastatic-to-primary, four mixed-to-primary and four mixed-to-metastatic comparisons, in discovery-to-frozen order.
* Excluding mixed and neoadjuvant discovery samples yields exactly 83 sensitive and 52 refractory patients. Removing neoadjuvant frozen samples leaves 61, of whom 33 share IDs with those 135. That leaves 28 possible new IDs. Any 34 drawn from those 61 must share **at least six** with training.

| Frozen comparison after exclusions | Sensitive | Refractory |
|---|---:|---:|
| Listed specimen pairs | 20 | 7 |
| Remaining, matching published validation size | 22 | 12 |
| Of those, shared with training | 5 | 1 |
| Of those, absent from training | 17 | 11 |

The six shared IDs in this reconstruction had metastatic tissue in discovery and primary tissue in validation. The two specimens can differ considerably while sharing host biology and the same outcome. The count assumes stable patient identifiers across sheets. It does not establish that a fitted model memorised patients. The decisive check would be a crosswalk for the actual fitted split and predictions grouped by patient. The published [R script](https://github.com/WangLab-MSSM/CPTAC_Ovarian_Chemo_Response/blob/48357fd63ccbfe3954f38c8efc558b4f88bd6051/Protein_prediction_refractoriness/Figure_3D_part3.R#L134-L179) loads preassembled inputs.

## How much could the six matter?

Assume this reconstruction, the reported AUC of .79 rounded to two decimals, ordinary unweighted ranks, half credit for ties and unchanged scores. Of 22 × 12 = 264 sensitive–refractory comparisons, 17 × 11 = 187 remain after excluding the six. The reported AUC requires at least 207.5 concordant-equivalent pairs. Removing at most 77 leaves at least 130.5. **The remaining AUC lies between 0.698 and 1.000** (lower bound rounded). This is an arithmetic bound on existing scores. It gives neither a confidence interval nor the result of retraining or repeating preprocessing.

The paper also reports 25% sensitivity at 98% specificity in this subset. With 22 sensitive patients, zero false positives gives 100% specificity and one gives 95.45%. Exactly 98% is unavailable at any single deterministic cutoff. An interpolated ROC target is legitimate. The [discovery code](https://github.com/WangLab-MSSM/CPTAC_Ovarian_Chemo_Response/blob/48357fd63ccbfe3954f38c8efc558b4f88bd6051/Protein_prediction_refractoriness/Figure_3D_part3.R#L123-L132) uses a grid. I could not verify a locked threshold carried into frozen validation. Even with zero errors, a prespecified cutoff would need 149 independent sensitive patients for a one-sided exact 95% binomial lower bound of at least 98%.

The separate 20-person fixed-tissue series used three-fold cross-validation after refitting, as the authors disclose. This audit corrects our earlier interpretation of the [UBR5 comparison](UBRCHECK.md) and [protein directions](PROTEOMEAXIS.md). Their 35-sample frozen NOV series precedes the prediction exclusions. We have not verified its precise membership.
