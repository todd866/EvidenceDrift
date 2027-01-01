# Zero false positives in the abstract, twelve in the supplement

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMYELOMA.md). Please use public evidence only.

A [May 2026 Scientific Reports study](https://doi.org/10.1038/s41598-026-52109-2) compared 30 newly diagnosed multiple myeloma cases with 30 healthy controls. For SLCO4A1-AS1 expression below 0.805, its abstract, results and discussion report 80% sensitivity and 100% specificity. **Supplementary Table 3 gives 80% and 60% at that same threshold.** Figure 5B visually agrees with the table. At 80% sensitivity the horizontal coordinate is about 40% false positives.

| Reading | Cases detected | Controls flagged | Youden index |
|---|---:|---:|---:|
| Main text | 24/30 | 0/30 | 0.80 |
| Supplement | 24/30 | 12/30 | 0.40 |

Table 3 also gives a specificity interval of 42.32% to 75.41% and a Youden index of 40 percentage points. Both supplementary files contain the same extracted tables. That is one source repeated. The other marker, LIFR-AS1, does have 100% specificity at its listed 30% sensitivity.

## Which numbers can describe one set of people?

Take one empirical ROC on the same 30 cases and 30 controls. Each case below the threshold outranks every control at or above it. The headline would force at least 24 × 30 = 720 strict wins among 900 pairs. An AUC of 0.711, even rounded, cannot accommodate that many. Ties elsewhere cannot undo strict wins. This also follows from monotonicity of the ROC. Separate cohorts or a differently fitted curve would require a different comparison.

The [Lean proof](MyelomaROC.lean) works on arbitrary lists of natural-number ranks with half credit for ties. It proves the bound and the conflict under those assumptions. The [source checker](myeloma.py) also demonstrates the converse compatibility here. A synthetic ordering gives 640/900 wins and passes through all three Table 3 points for this marker, with the maximum Youden index at the stated cutoff. This establishes feasibility only. We have no individual observations to recover the actual ordering.

The supplement and figure point to a reporting error. We cannot determine how it arose. Even the internally consistent estimate compares cases to healthy volunteers at a threshold selected in the same sample. It cannot establish performance among people undergoing diagnostic workup.

## Two different citation failures

We reached the paper through a [29 December 2026 lung cancer retraction](https://doi.org/10.1080/15384047.2026.2766689). Reference 17 supports a proposed lung cancer pathway involving SLCO4A1-AS1. The [cited paper](https://pubmed.ncbi.nlm.nih.gov/32687454/) was retracted **after** the myeloma article appeared. Another [lung study](https://pubmed.ncbi.nlm.nih.gov/37726723/) reported suppression of migration and invasion. Different models and mechanisms make a single direction across cancers unsafe to assume.

Reference 21 supports a breast cancer claim about LIFR-AS1 suppressing proliferation and metastasis. Its [retraction](https://pubmed.ncbi.nlm.nih.gov/39544032/) appeared in **November 2024**, before the myeloma paper was published. Neither citation supplies the myeloma ROC data. Removing both leaves the numerical conflict unchanged.

Source files pinned by SHA-256 in the checker, in argument order: [XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC13443862.1/PMC13443862.1.xml), [supplement 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC13443862.1/41598_2026_52109_MOESM1_ESM.docx), [supplement 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC13443862.1/41598_2026_52109_MOESM2_ESM.docx). [Figure 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC13443862.1/41598_2026_52109_Fig5_HTML.jpg) and retraction notices checked manually. Lean 4.37.1 with Std.
