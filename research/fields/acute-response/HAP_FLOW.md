# Did the same people recover, relapse and regain function?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHAP_FLOW.md). Please use public evidence only.

The [Goa HAP follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC5595303/) shows improvement in depressive symptoms. It also illustrates three ways an evidence system could overstate what happened to individuals.

## Two different meanings of recovery

The [analysis plan](https://pmc-oa-opendata.s3.amazonaws.com/PMC5595303.1/pmed.1002385.s013.doc) and Table 1 define recovery as PHQ-9 below 5 at both three and twelve months. Remission uses below 10. [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5595303/figure/pmed.1002385.g003/) divides complete cases by remission timing but calls the both-visits category recovered.

| Group | Figure 3 both visits | Minimum implied count | Table 1 strict recovery, imputed |
|---|---:|---:|---:|
| Enhanced usual care | 30% of 225 | 67 | 33 of 248 (13.27%) |
| HAP plus usual care | 48% of 213 | 102 | 64 of 245 (26.10%) |

Ordinary imputation that preserves observed visits cannot shrink at least 102 observed recoveries to 64 or 67 to 33. This argument treats Table 1 counts as pooled event counts, not covariate-standardised predictions. The figure's 12-month shares (both plus late only) are 46% and 63%, close to Table 1 remission (46.98% and 63.14%). The likely interpretation is remission at both visits. The caption does not state its cutoff. Do not substitute 48% for 26% or treat two snapshots as uninterrupted recovery.

## Relapse has two denominators

In Figure 3, 8% of controls and 17% of HAP participants remitted only at month three. Among early remitters the corresponding proportions losing remission are approximately 8/38 and 17/65. Allowing whole-percent rounding gives 20.0–22.1% and 25.9–26.6%. These are descriptive complete-case bounds. Table 1's partial relapse numbers (7 and 21) and percentages (2.70% and 8.60%) use approximately the size of the whole arms. Its adjusted prevalence ratio of 3.19 concerns partial relapse. It should not be read as a tripling of the risk of any relapse among early remitters.

Even if the same underlying population were followed completely, early remission is changed by treatment. Take the figure percentages as synthetic masses per hundred. Assume everyone who remits early under usual care would also remit early under HAP. Of 65 early HAP remitters, 38 would remit early either way and 27 only with HAP. All 17 subsequent losses could fall in the latter 27 or all in the former 38. For the 38 comparable people, the HAP loss rate could therefore range from 0 to 17/38 against 8/38 under usual care. The sign is unresolved even under that strong assumption.

[Lean](HapFlow.lean) checks the counts and two joint tables preserving all four trajectory categories in each arm. [Python](hap_flow.py) verifies the archived sources, rounding bounds and all 18 integer allocations. Figure labels were visually transcribed. The examples do not reconstruct actual patient histories.

## Did function follow symptoms?

[Table 2](https://doi.org/10.1371/journal.pmed.1002385.t002) reports adjusted differences in disability of −1.58 (95% CI −3.33 to 0.17) and days unable to work of −1.29 (−2.89 to 0.31). Both favour HAP on average but allow zero. The reported effect-size intervals are 0.12–0.19 and 0.11–0.19. Dividing the original intervals by any fixed positive SD and reversing direction preserves zero. For example, using control SDs 9.22 and 8.81 yields approximately −0.018 to 0.361 and −0.035 to 0.328. A separate estimator or reporting error needs clarification. Do not treat the narrow intervals as independent confirmation.

The [linked dataset](https://doi.org/10.17037/DATA.205) requires an agreement and committee approval according to the paper. No request was submitted or participant data accessed. Aggregate tables cannot establish whether the people meeting the strict symptom criterion also regained function. The missing comparison is the joint distribution of symptom transitions, disability change and days unable to work by assignment, retaining losses to follow-up and baseline capacity for work. [Economic outcomes](DEPRESSION_NEGATIVES.md) alone cannot supply it.
