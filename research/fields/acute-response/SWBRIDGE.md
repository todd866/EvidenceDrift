# Can different patients explain the S1826 safety counts?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSWBRIDGE.md). Please use public evidence only.

**At least 133 people in the paper’s safety population count towards hyperglycaemia in the registry but do not count towards it in the paper.** This follows from aggregate counts alone. The sources may have applied different rules to the same clinical histories.

[Table 2 of the trial manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC11488644/#T2) reports any-grade events at the 70% information fraction. The [registry](https://clinicaltrials.gov/study/NCT03907488?tab=results) gives a window of up to two years. The following counts pool both treatment arms to test whether changing membership can explain the difference, even if arm assignment differs between reports.

| Event | Paper, 958 people | Registry minimum, 957 people | Minimum counted only by registry among paper participants |
|---|---:|---:|---:|
| Hyperglycaemia | 57 + 63 | 141 + 148 | 133 |
| Dyspnoea | 42 + 58 | 96 + 109 | 69 |
| Anaemia | 190 + 217 | 251 + 252 | 60 |
| Fatigue | 228 + 242 | 283 + 277 | 54 |
| Peripheral sensory neuropathy | 139 + 266 | 158 + 280 | 0 |

## The bound

Assume each source counts distinct participants within the same 994 randomised people. At most 36 people fall outside Table 2. Give all 36 hyperglycaemia and allow all 120 paper cases to appear in the registry. That still leaves 289 − 36 − 120 = 133. No assumption about which patients changed groups or remained under observation is needed.

[The checker](swbridge.py) matches 26 of 28 Table 2 terms by case-insensitive name. It skips the two unmatched aminotransferase abbreviations. Within each arm it takes the larger of serious and other affected counts to avoid counting anyone twice. **18 of 26 terms** have a positive lower bound. A zero leaves agreement possible under this test. People can appear under many terms, so the bounds cannot be added to estimate a patient count.

## Which events did each source select?

The [protocol analysis plan](https://cdn.clinicaltrials.gov/large-docs/88/NCT03907488/Prot_SAP_001.pdf#page=105) distinguishes recording maximum grade from comparing treatment-related toxicities. [Questions 12–13](https://cdn.clinicaltrials.gov/large-docs/88/NCT03907488/Prot_SAP_001.pdf#page=205) require reporting all grades in both arms and separately recording attribution. [Late reporting](https://cdn.clinicaltrials.gov/large-docs/88/NCT03907488/Prot_SAP_001.pdf#page=120) has further conditions. Any grade alone tells us little about attribution. We could not establish which filter generated Table 2.

A useful reconciliation would tabulate hyperglycaemia by arm, attribution and onset before or after the paper cutoff, at both database freezes. The registry update date cannot date the discrepancy. The [separate serious-event comparison](S1826.md) concerns classification by seriousness. This calculation establishes neither unreported harm nor an effect on the trial’s efficacy result.
