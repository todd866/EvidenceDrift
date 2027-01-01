# Which ovarian cancer proteins survived the discovery cutoff?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPROTEOMEAXIS.md). Please use public evidence only.

**Correction on patient overlap.** We previously treated the frozen subset as independent. [Matching the clinical sheets](OVSPLIT.md) identifies 43 shared patient IDs, including 14 outside the 29 paired specimens. The numerical comparisons below describe the published sheets. They cannot establish patient-independent replication.

[Chowdhury et al., Cell, Figure 1E and accompanying Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414761/) report four proteins associated with chemotherapy response at FDR ≤ 0.10. **Three clear that cutoff in Table S1. The fourth, CCDC167, is the only one of the four with nominal p < .05 in either validation comparison.** Rounding can explain the discrepancy. The evidence for CCDC167 barely changes across that boundary.

## Reconstructing the selection

The [checker](proteomeaxis.py) uses the [same pinned Table S1](ubrcheck.py) as the [UBR5 audit](UBRCHECK.md). It counts numeric FDR_sen values on the three Assoc_test_FFPE discovery sheets, then repeats the comparison after rounding to three decimal places.

| Assay | Tests | Reported | Full precision | Rounded |
|---|---:|---:|---:|---:|
| RNA | 19,605 | 22 | 22 | 22 |
| Protein | 8,800 | 4 | 3 | 4 |
| Phosphosite | 2,648 | 1 | 1 | 1 |

CCDC167 ranks fourth by nominal p. Recomputing the Benjamini–Hochberg adjusted value as the minimum of 8,800 × p(i) / i over ranks i ≥ 4 gives **0.100262533080378** to the precision shown in the sheet. Rank five has adjusted value 0.162284. We cannot tell how the authors selected the four. The [published erratum](https://scholars.mssm.edu/en/publications/erratum-proteogenomic-analysis-of-chemo-refractory-high-grade-ser/) discusses supplementary figure legends.

In the frozen NOV subset, CCDC167 has sensitive/refractory fold change 1.068 (p = .347). In the separate fixed-tissue validation series it has fold change 1.338 (p = .00360). The latter survives a four-candidate Bonferroni comparison (.0144) if those four alone were the planned family for that cohort. Its sheet-wide FDR is .9993. Those answer different questions. The paper explicitly calls this a marginal p value.

## Does the broader pattern travel?

We matched 7,359 unique symbols with positive, non-unit fold changes across discovery and all three validation sheets. For each series we compared its vector of log2 fold changes with discovery. Cosine is the dot product divided by both lengths. It measures alignment and ignores overall scale. The last column restricts both vectors to 563 coordinates selected by discovery p < .05 alone.

| Comparison with fixed discovery | Same sign | Cosine | Selected same sign | Selected cosine |
|---|---:|---:|---:|---:|
| Frozen, including 29 paired cases | 4,181 | .2024 | 420 | .5618 |
| Frozen, 35 unpaired cases | 4,160 | .1896 | 413 | .5181 |
| Fixed validation, 20 cases | 3,692 | .0161 | 279 | −.0579 |

Dropping the paired cases preserves much of the discovery alignment in frozen tissue. The smaller fixed series shows little overall alignment, even though **all four named proteins agree in direction in both validation comparisons**. Allowing a different symbol intersection per comparison gives full-vector cosines .2020, .1895 and .0205 respectively.

The assay, patients, sample size and model adjustments can all affect these estimates. Correlated proteins do not supply thousands of independent replications. These descriptive contrasts cannot estimate patient-level discrimination or establish a treatment effect. The authors separately report AUC .79 (95% CI .63–.96) for their multivariable model in the unpaired frozen subset. This audit does not refit that model.
