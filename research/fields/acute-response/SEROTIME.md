# Did low serotonin precede the prescription?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSEROTIME.md). Please use public evidence only.

[Wu et al. (2025)](https://doi.org/10.1038/s41598-025-25464-9) found lower serotonin in glioma tissue from patients taking antidepressants (Figure 5, p = .005, adjusted p = .025). Their discussion favours a difference that preceded treatment. **The tissue was collected after the prescription.** The follow-up adds a measure of how patients felt, but the hospital's questionnaire rollout determines which years that evidence represents.

## Who contributes to each claim?

The [original supplement, Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12569211.1/41598_2025_25464_MOESM2_ESM.xlsx) counts 22 users and 194 non-users among 216 people. Fifteen had repeat surgery, yielding 232 specimens. Medication was recorded 1–4 days before the first operation. These totals alone cannot establish which specimens entered Figure 5 or how repeat observations were handled. A repeat operation does not supply a pretreatment baseline.

The [follow-up](https://doi.org/10.1007/s11060-026-05694-1) reports 11 users among 153 hospital patients with glioblastoma. Both papers draw on Umeå surgeries in 2004–2016. Patient overlap is unresolved. The earlier count of 153 IDH-wildtype **specimens** cannot establish identity with the later 153 **people**, nine of whom had IDH-mutant tumours. Treat independent replication as unverified. The follow-up's separate population cohort of 801 informs survival comparisons. It adds no paired tissue and questionnaire observations.

## How much of the hospital cohort can speak for itself?

[Table 1](https://link.springer.com/article/10.1007/s11060-026-05694-1/tables/1) gives the following coverage of preoperative quality of life (QoL).

| Operation year | With QoL / eligible | Coverage |
|---|---:|---:|
| 2004–06 | 1 / 40 | 2.5% |
| 2007–09 | 4 / 52 | 7.7% |
| 2010–12 | 16 / 27 | 59.3% |
| 2013–16 | 25 / 34 | 73.5% |

The authors describe gradual implementation in 2005–10 and flag calendar selection. Coverage was **12.37 times** as high in the last two bands combined as in the first two. This is a feature of how evidence was collected, with no implication of deliberate exclusion.

Suppose we want the 46 respondents to represent all 153 patients by operation period. Give each respondent in band j weight Nⱼ/mⱼ, assuming respondents represent their band. The single earliest respondent carries 40/153 = **26.1%** of the total. Kish's weight-only effective sample size is 153² / Σ(Nⱼ²/mⱼ) = **9.89**. This is our stress test for a different target population. It neither estimates bias nor changes the sample size or confidence intervals of the published regression. Even perfect calendar balance would leave within-period selection unresolved.

## What survives checking?

* [Table 2](https://link.springer.com/article/10.1007/s11060-026-05694-1/tables/2) gives an adjusted log₂ serotonin difference of −1.62 (95% CI −2.88 to −0.36). Results gives −2.28 as the lower limit. Only the table interval centres on −1.62 under a symmetric interval convention. Both exclude zero. The discrepancy changes the implied lower ratio from 0.136 to 0.206, leaving the direction intact.
* [Table 4](https://link.springer.com/article/10.1007/s11060-026-05694-1/tables/4) gives +3.04 global QoL points per serotonin doubling after adjustment (−0.08 to 6.17). The separate general-health item has an odds ratio of 1.38 (1.06 to 1.80). The authors explicitly say too few users had QoL observations to evaluate whether QoL explains the medication association.
* Even taking −1.62 as exact, a simple additive model allows a baseline gap of −2.12 followed by a relative change of +0.50, or a gap of −1.12 followed by −0.50. Both give exactly the observed contrast. These are illustrative log₂ histories. Neither the sign of the change nor a diagnosis of depression follows from that contrast.

The useful next evidence would link indication, symptom history, exposure timing and a validated pretreatment measure within the same people. A questionnaire before surgery can still come after treatment began. Tumour content also needs independent validation as a proxy for the neural process of interest.

[Aggregate checker](serotime.py) pins the follow-up XML, extracts the calendar cells and checks the conflicting interval against the text. No individual observations or fitted models were available for reanalysis here.
