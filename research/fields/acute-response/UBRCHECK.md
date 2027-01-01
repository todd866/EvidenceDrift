# Does UBR5 point the other way in ovarian cancer?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FUBRCHECK.md). Please use public evidence only.

**Correction on patient overlap.** We previously treated the frozen subset as independent. [Matching the clinical sheets](OVSPLIT.md) identifies 43 shared patient IDs, including 14 outside the 29 paired specimens. The numerical comparisons below describe the published sheets. They cannot establish patient-independent replication.

A [26 December 2026 post](https://x.com/mathluvr3000/status/2136879835129520233) raised two separate questions. The [Figure 5e audit](ONCBARS.md) supports a denominator discrepancy. The claim that the underlying association probably runs in reverse fares worse. **In a second study, the sign depends on which tumour samples count as validation. Every UBR5 protein estimate below is within 2.1% of parity.**

## What counts as resistance?

[Matsuura et al.](https://doi.org/10.1038/onc.2016.336) reported higher UBR5 in resistant tumours. They used a six-month progression-free interval after treatment. [Chowdhury et al., Figure 1 and Table S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414761/) aimed to study pretreatment tumours but [later identified prior treatment in a subset](OVCITATIONS.md). They contrasted stable or progressive disease within six cycles of platinum/taxane therapy against response without progression within two years. A patient who initially responds and relapses four months after treatment can count as resistant in the first comparison and miss both groups in the second. The latter study cannot settle the cisplatin-specific question.

## What counts as independent?

The second study explicitly paired 29 of 64 frozen tumours with its fixed-tissue discovery series. Pairing helps test specimen handling. Counting the whole series as fresh patients would overstate independent support. These are the published protein contrasts from the Assoc_test sheets, with cohort sizes before protein-specific missingness. FC_sen above one favours higher abundance in sensitive tumours. The [checker](ubrcheck.py) cross-checks orientation against the paper's TGM2, CARMIL1, CCDC167 and TPMT results.

| Series | N | UBR5 fold change | Nominal p | FDR |
|---|---:|---:|---:|---:|
| Fixed discovery | 158 | 1.0206 | .0759 | .698 |
| Fixed validation | 20 | 1.0176 | .5972 | .999 |
| Frozen, all | 64 | 1.0048 | .8423 | .970 |
| Frozen, NOV subset | 35 | 0.9849 | .6495 | .960 |

The last two rows are nested. The subset points in the original direction. A fifth sheet, CPTAC-2016, gives 0.9935 (p = .642) using overall survival extremes under 1.5 and over 5.5 years as proxies. Pooling these rows would mix patients, outcomes and assays.

## How unusual is the flip?

We matched unique protein symbols with positive fold changes unequal to one in both frozen sheets. **1,428 of 8,272 (17.3%)** crossed one. Only 1 of 919 with full-series nominal p below .05 crossed one. None of the matched full-series entries had FDR below .05. The nominal subset selects stronger apparent signals and reuses the same observations. Its stability cannot establish replication. Removing paired samples also changes sample size and case mix, so overlap alone cannot explain the shift.

This is a new comparison of published estimates, independent of the social post's analysis. We did not refit patient models, establish equivalence, or test the cellular mechanism. A direct test needs the same treatment, interval, assay calibration and eligibility rules in a separate cohort. The original exclusions still need an explanation.
