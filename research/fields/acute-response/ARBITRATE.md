# What survives when two screening decisions become two votes?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FARBITRATE.md). Please use public evidence only.

In 45,602 breast screens, the simplest rule that best imitates the two study pathways agrees with **97.49%** of their final decisions. It reverses the sign of the difference in recalls among exams linked to cancer within 39 months. The AI pathway goes from nine ahead to nine behind. The calculation illustrates how a good aggregate fit can lose the comparison of interest.

This is a reanalysis of a [retrospective UK reader study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13035470/). Both arms used the same historical first reader. The second vote came from AI or the historical second human reader. Study readers arbitrated according to centre rules. Each entry below counts exams, AI arm first and human arm second.

| Outcome | Either vote positive | Recorded final recall | Both votes positive |
|---|---:|---:|---:|
| Screen-detected (352) | 349 / 352 | 325 / 326 | 307 / 315 |
| Interval (136) | 44 / 21 | 12 / 8 | 7 / 8 |
| Next round (235) | 80 / 30 | 19 / 13 | 9 / 9 |
| All three (723) | 473 / 403 | 356 / 347 | 323 / 332 |
| Negative (44,879) | 5,289 / 3,926 | 1,431 / 1,579 | 685 / 1,806 |

## Where the difference arose

The two final pathways recalled 323 cancer-linked exams in common. Of the other 57 recalls, 33 were AI-arm only and 24 human-arm only. In **40 of those 57** both pathways already had at least one positive vote. Those split 19 to 21. The remaining 17 split 14 to 3. The net difference is therefore −2 + 11 = 9.

Even the ordered pair of votes matched in 20 of the 57 (13 to 7), and in 288 more discordant exams with negative follow-up (144 to 144). A deterministic rule fed identical information across arms must disagree with at least one decision on each of those 308 exams. Giving it the arm label can distinguish them. Other differences include reader notes, lesion markings and arbitration sessions. The centres had different arbitration rules, including breast-level criteria. The two binary fields cannot tell us which difference mattered.

## Fitting the decisions

Group the 91,204 arm decisions by centre, arm and ordered votes. Count a mismatch in either direction equally. In every one of the 16 cells the majority decision was recall exactly when both votes were positive. Picking each majority gives the in-sample minimum of 2,293 mismatches. Dropping centre and arm leaves that minimum unchanged. Keeping only whether anyone flagged the exam raises it to 3,713, the error count from always choosing routine screening.

The fitted rule also changes the negative-exam recall difference from −148 to −1,121. It represents a different operating point. Agreement measures imitation. It cannot establish clinical value, the visibility of a future cancer at the index screen, or that a recall concerned the right lesion. These paired observations are dependent. The reversal is descriptive and gives no evidence of wrongdoing or a statistically established advantage for either pathway.

[Python check](arbitrate.py) pins [Supplementary Tables 1–4](https://pmc-oa-opendata.s3.amazonaws.com/PMC13035470.1/43018_2026_1128_MOESM3_ESM.xlsx) by SHA-256 and cross-checks the three published contingency tables against included rows in Table 4. [Lean 4.37.1](Arbitrate.lean) proves the cellwise error bound, its attainment and the identical-input constraint. The data extraction and interpretation remain empirical.

For a different question, [MASAI](https://pubmed.ncbi.nlm.nih.gov/41620232/) randomised screening workflows and measured interval cancers. Its AI triage strategy met its noninferiority criterion. That result can coexist with the loss of information here. Compare the [AITIC reader audit](AITREADERS.md) for a different assisted-reading design.
