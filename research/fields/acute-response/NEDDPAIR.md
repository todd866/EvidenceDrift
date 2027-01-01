# What evidence connects NEDD4 to two cancers and to patient outcomes?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNEDDPAIR.md). Please use public evidence only.

A [21 December 2026 post](https://x.com/JamieAA_Again/status/2134947444320608336) shared a Strange Models comparison of 45 fluorescence panels. We reproduced the matches, found a corresponding seven-row Western blot pattern and traced what later authors inferred. The clearest downstream error can be verified without any image analysis. A review names the wrong cell line for an intervention.

## One experimental pattern under two disease labels

[Weng et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5386762/#F2) describe pancreatic cancer and select PANC-1 for knockdown. [Huang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5588169/#f3-ol-0-0-6532) describe liver cancer and select Hep3B. Their figures 2 and 3 respectively show five markers under three conditions. Each view contributes a nuclear channel, a marker channel and an overlay. Counting 45 independent observations would triple-count the 15 views. The views themselves need not represent independent experimental replicates.

The [checker](neddpair.py) pins four archived JPEGs and samples the interiors on fixed grids excluding labels and scale bars. Within each display type it compares every pancreatic panel with all 15 liver panels. All 45 corresponding panels are each other's closest Pearson match in both directions.

| Display | Lowest corresponding correlation | Highest other correlation |
|---|---:|---:|
| Blue nuclei | 0.897 | 0.181 |
| Red marker | 0.784 | 0.186 |
| Overlay, channel mean | 0.889 | 0.324 |

[Weng Fig 1B](https://pmc.ncbi.nlm.nih.gov/articles/PMC5386762/#F1) and [Huang Fig 2A](https://pmc.ncbi.nlm.nih.gov/articles/PMC5588169/#f2-ol-0-0-6532) also show seven corresponding three-lane strips, including the GAPDH control. For each row we fit a common scale, translation and row spacing to the other six, then compare the omitted strip with every liver strip. All seven matched their named counterpart best. Median correlation was 0.986, minimum 0.925 and maximum off-diagonal 0.880. After subtracting a horizontal Gaussian smooth (σ = 4 pixels), the corresponding numbers were 0.957, 0.915 and 0.667. This reduces the contribution of broad dark bands. The crop geometry was selected visually. These comparisons are descriptive and the other strips are imperfect controls.

The apparent agreement between two methods in two cancers rests on overlapping visual evidence in **both** methods. Huang's blot has an adjacent quantitative chart. Weng's Fig 1B has no corresponding numerical chart. We cannot establish reuse of the measurements or reconstruct the reported replicate variation from these images. That would require original membranes, image acquisition records and replicate-level densitometry. The images cannot establish direction of reuse or intent.

## What survives in the separate patient evidence?

[Huang Table I](https://pmc.ncbi.nlm.nih.gov/articles/PMC5588169/#tI-ol-0-0-6532) compares 55 NEDD4-positive with 23 negative tumours. Uncorrected Pearson chi-square tests recover all 11 displayed results to their reported precision, including the inequality. The methods do not clearly specify the categorical test. The Results prose gives 0.032 for tumour size, duplicating the grade value. The table gives 0.047. The size counts (35/55 versus 9/23 above 3 cm) give 0.04657 by Pearson and 0.07843 by two-sided Fisher.

| Reported association | Pearson p | Holm p across 11 comparisons |
|---|---:|---:|
| Vascular invasion | 0.000080 | 0.000881 |
| Lymph node metastasis | 0.00496 | 0.04964 |
| Differentiation grade | 0.03165 | 0.28487 |
| Tumour size | 0.04657 | 0.37255 |

Holm adjustment is our sensitivity analysis treating the table as one family. The hepatitis comparison includes small expected counts. These marginal tables do not identify the joint distribution of stage, grade and invasion, independent prognostic value, recurrence or survival. Recovering the arithmetic cannot authenticate the cohort. Equally, the image matches alone cannot invalidate the patient counts.

## Where the claims change

* [A 2022 review, references 111 and 112](https://pmc.ncbi.nlm.nih.gov/articles/PMC9604169/), discusses both cancers. It attributes knockdown effects to Huh7 in reference 111. Huang screened Huh7 but explicitly chose Hep3B for the intervention. The review also describes poor clinical outcomes. Huang measured pathological features and proposed future survival research. A reader cannot extract an observed survival difference from this study.
* [A subsequent cardiac injury paper, discussion, references 32 and 33](https://pmc.ncbi.nlm.nih.gov/articles/PMC10053265/), cites the pair for PTEN regulation by polyubiquitination across cancers. The matched panels show protein staining and abundance. Neither display directly measures ubiquitin chains on PTEN. Other work could support the mechanism. This citation issue does not test the cardiac paper's own experiments.

A synthesis should preserve the cell line actually perturbed, the material underlying each assay, and the endpoint actually observed. Otherwise it can turn shared images into cross-cancer replication, a screened cell line into an intervention model and tumour characteristics into follow-up outcomes. We found no basis here to infer a change in patient treatment.
