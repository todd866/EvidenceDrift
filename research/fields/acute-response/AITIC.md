# Thirty more breast cancers detected. Which ones changed sides?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FAITIC.md). Please use public evidence only.

In the [AITIC paired screening trial](https://doi.org/10.1038/s41591-026-04277-x), the same 31,301 women went through standard double reading and an AI pathway. The latter automatically cleared low scores and used AI-assisted double reading for the rest. We reproduced the main counts from the [released workbook](https://doi.org/10.5281/zenodo.17625634). A gain of 30 detections involved **78 cancers detected by only one pathway**. The authors explicitly report this discordance. The linked records let us go further.

## What the net difference conceals

| Screen-detected cancers | Both | AI pathway only | Standard only | Net AI difference |
|---|---:|---:|---:|---:|
| All | 174 | 54 | 24 | +30 |
| Digital mammography | 79 | 36 | 7 | +29 |
| Tomosynthesis | 95 | 18 | 17 | +1 |
| Invasive | 143 | 31 | 15 | +16 |
| Invasive grade II | 69 | 10 | 10 | 0 |
| Node-positive invasive | 30 | 3 | 6 | −3 |
| Grade III invasive | 33 | 6 | 3 | +3 |
| Grade III or node-positive invasive | 54 | 8 | 7 | +1 |

Rows overlap. The 79 grade II detections in each strategy conceal 20 switches. Of the 24 standard-only cancers, 11 were below the AI reading threshold and 13 reached assisted readers but were not recalled there. There were 1,085 AI-only recalls and 863 standard-only recalls. Of those, 1,031 and 839 respectively had no recorded cancer.

These are two workflows with different readers. The design does not isolate a software effect. Neither arm can reveal all cancers missed by both. The article describes at least 180 days of follow-up. Detection is not a measure of survival or overdiagnosis. The authors report lower workload, higher detection and failure to establish noninferiority for recall overall.

## A result the marginal tables cannot settle

We chose an exploratory question after seeing Table 4. Among invasive cancers, which strategy found more with grade III **or** positive nodes? Count a cancer with both features once. This is a test of what survives aggregation, not a validated decision rule.

| Exclusive detections | Invasive | Grade III | Node positive | Either, possible from margins | Either, observed |
|---|---:|---:|---:|---:|---:|
| Digital mammography, AI only | 21 | 5 | 1 | 5–6 | 5 |
| Tomosynthesis, AI only | 10 | 1 | 2 | 2–3 | 3 |
| Digital mammography, standard only | 4 | 0 | 2 | 2 | 2 |
| Tomosynthesis, standard only | 11 | 3 | 4 | 4–7 | 5 |

For each feature, subtract the opposite strategy's count from the union reported in Table 4. Within each row the number with either feature lies between the larger feature count and the smaller of their sum and the row total. Shared detections cancel.

[Lean](Aitic.lean) proves that every pair of totals from 7–9 for AI only and 6–9 for standard only is feasible given these margins alone. The difference can run from **−2 to +3**. The linked records give **+1** overall, comprising +3 in mammography and −2 in tomosynthesis. The sample is small and the trial was not powered for these subgroups.

## The global recall field needs clarification

The published methods and deposited protocol specify referral if any reader requests it. Reconstructing the two strategies from their individual reading slots gives exactly the published 1,501 standard and 1,723 AI recalls. Both strategies recalled 638 women. Their union is 2,586, but the workbook records 2,518 global recalls.

All 68 disagreements go in one direction. At least one reading indicates recall while Global recall says No. Of these, 64 involve only the first standard reading slot, three only one assisted reading, and one all four readings. No discrepancy has a recorded cancer. A slot does not identify an individual radiologist.

A post hoc time check shows a concentration near the end. We sorted by exam date and took the final fifth, keeping all exams on the boundary date together (6,305 exams). Among exams with no recorded cancer and a recall from just one standard slot and no assisted recall, Global recall says No for **59/59** first-slot cases and **0/81** second-slot cases. In the earlier period the corresponding counts were 5/288 and 0/324.

This pattern warrants checking the field definition, export logic and linkage to actual referral and assessment records. The workbook cannot establish that a referral was withheld. If the discrepancy is limited to an export field, the strategy results can stand unchanged. If it reflects differential work-up, case ascertainment would need checking. Treating the global flag as a filter would exclude 65 standard and four AI recalls, changing the recall gap from 222 to 283 without changing the recorded cancer totals.

## Two meanings of high risk

The methods describe score 10 as elevated. Of 3,588 score-10 exams, the workbook labels 1,035 Elevated and 2,553 Intermediate. The latter include 40 AI-pathway detections. Available continuous scores separate the two groups, consistent with a finer threshold. Two score-10 exams lack that continuous value. This distinction does **not** change the published gate. Across all records, scores 1–7, Low and the absence of both assisted readings agree exactly.

[Aggregate checker](aitic.py) reads the hash-pinned AITIC.xlsx locally. Source credit goes to the [AITIC investigators, Córdoba, version 1](https://zenodo.org/records/17625634), CC BY 4.0. We consulted the accompanying dictionary and protocol and checked [Tables 2–4 and Extended Data Tables 2–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13099413/). The [formal argument](Aitic.lean) uses Lean 4.37.1 with Std. It verifies feasibility conditional on the stated margins. The workbook and individual records are excluded from this release.
