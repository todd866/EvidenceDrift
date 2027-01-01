# Which treatment was the control in NeoSphere?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNEOSPHERE.md). Please use public evidence only.

One row in [Conforti et al., supplementary Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8689398.1/conf066381.ww1.pdf) pairs a tumour response risk ratio of **0.82** with a progression-free survival hazard ratio of **2.05**. The first number compares D with A. The second compares D with B. Matching the latter comparison gives a response ratio of **0.45**.

## Reconstructing the comparison

The [registry](https://clinicaltrials.gov/study/NCT00545688?tab=results) reports complete response with negative nodes in outcome 5 and the progression comparisons in outcome 16. The [FDA review, table 1](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2013/125409Orig1s051CrossR.pdf#page=8) gives the counts. The [five-year report](https://pubmed.ncbi.nlm.nih.gov/27179402/) specifies the directions.

| Group | Neoadjuvant treatment | Breast and node response | Progression HR and reference |
|---|---|---:|---|
| A | Trastuzumab + docetaxel | 23/107 | Reference for B and C |
| B | Trastuzumab + pertuzumab + docetaxel | 42/107 | 0.69 vs A |
| C | Trastuzumab + pertuzumab | 12/107 | 1.25 vs A |
| D | Pertuzumab + docetaxel | 17/96 | 2.05 vs B |

Table S1's first two NeoSphere rows reproduce B/A and C/A. The third repeats the first pair's treatment labels despite listing 203 participants. Both A and B contain 107 people. Adding either to D gives 203, so a sample-size check cannot detect the swap. The clinical questions differ. D versus A replaces trastuzumab with pertuzumab. D versus B removes trastuzumab while retaining pertuzumab.

This is a discrepancy in the displayed table. The original regression inputs were unavailable to us. We cannot establish whether the published fit used the same pairing.

## How much does it matter?

We repeated the [54-group analysis](NEOTRACE.md) on all 67 comparisons with progression or related endpoints. The sample-weighted model predicts the log survival hazard ratio from the log response ratio. Each fold holds out one trial group, keeping shared controls together. Relative to the training mean, the reduction in held-out squared error was 11.23% using the table, 13.11% with the matched D/B ratio and 10.41% dropping the third row. The original review's warning about weak surrogacy survives. This is a sensitivity check on our model, separate from the authors' event-weighted analysis. NeoSphere contributes no overall survival ratio to Table S1.

## Following the missing survival results

Eight of 67 comparisons have no overall survival HR in Table S1. We fit the same sample-weighted line once on the other 59 and looked for reports on the eight. The constant prediction was 0.877. The following three estimates illustrate how the population can change between reports. We chose the reports retrospectively and did not register predictions before reading them.

| Table S1 row | Predicted OS HR | Reported OS HR (95% CI) | Population check |
|---|---:|---:|---|
| 10, TRAIN-2 | 0.916 | [0.91 (0.35–2.36)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8138752/) | 438 randomised. Published in 2021, so this is a missing table entry rather than a later discovery. |
| 38, SB3 | 0.866 | [0.61 (0.36–1.05)](https://pubmed.ncbi.nlm.nih.gov/37022687/) | The 2023 follow-up included 538 participants versus 875 in the table. |
| 56, KEYNOTE-522 | 0.864 | [0.66 (0.50–0.87)](https://www.annalsofoncology.org/article/S0923-7534%2824%2903827-4/fulltext) | The [early response analysis](https://pubmed.ncbi.nlm.nih.gov/32101663/) used 602 participants. The 2024 survival analysis used all 1,174. |

For KEYNOTE-522, using [whole-cohort response rates](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761467s007lbl.pdf#page=182) of 63.0% and 55.6% moves the prediction to 0.890, farther from the observed point estimate. The endpoint-specific cohorts and wide uncertainty preclude a reliable validation score from these three examples. We did not verify comparable overall survival HRs for the three NeoSphere comparisons, ETNA or Jovanovic et al.

[Python audit](neosphere.py) checks the table, registry arm identities and numerical sensitivity. [Lean 4.37.1](NeoSphere.lean) checks the two ordered pairs, rounded count ratios and cross-multiplication identity. The arm assignments and interpretation require source review.
