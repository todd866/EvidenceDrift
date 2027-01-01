# How often did both assisted readers catch the extra cancer?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FAITREADERS.md). Please use public evidence only.

The [AITIC report](https://doi.org/10.1038/s41591-026-04277-x), in “Cancers missed for each strategy”, says both assisted radiologists recalled 34 of the 54 cancers detected only by the AI pathway. The [released workbook](https://doi.org/10.5281/zenodo.17625634) gives **17 of 54 (31.5%)**. This reverses the majority claim. The 54 detections themselves reproduce.

Among those 54, the first assisted slot recalled 35 and the second 36. Their intersection must be 35 + 36 − 54 = 17. There were 18 first-only and 19 second-only calls. Counting individual recall decisions in the 17 dual-recall cases gives 34, a possible explanation that we cannot verify. In the reverse direction the published 23 single recalls among 24 standard-only cancers reproduce exactly.

## Reconstructing the decisions

We first counted the exclusive cases using the strategy cancer flags and individual readings. A second extraction used a different workbook parser, the four reading columns and the pathology field alone to reconstruct the following matrix. Both were performed in the same AI-assisted audit. The counts describe exams with recorded cancer, not a reference set of all cancers present.

| Standard recall votes | No assisted recall | One assisted recall | Two assisted recalls |
|---|---:|---:|---:|
| Zero | 0 | 37 | 17 |
| One | 23 | 22 | 29 |
| Two | 1 | 8 | 115 |

The first column includes 11 low-score cancers that never reached assisted readers. The other 13 reached them and drew no recall. Reader slots indicate positions in the workbook, not individual radiologists.

## Which part of the workflow increased detection?

The 31,301 exams received standard double reading. In the AI pathway, only 11,384 exams scoring 8–10 received assisted double reading. We applied that gate to the recorded standard decisions to separate selection from the change of readings.

| Reading policy | Human readings | Recall decisions per exam, counted once | Recorded cancers detected |
|---|---:|---:|---:|
| Standard double reading | 62,602 | 1,501 | 198 |
| Gate then keep standard decisions | 22,768 | 982 | 187 |
| Gate then use assisted decisions | 22,768 | 1,723 | 228 |
| Gate then retain one fair random assisted slot, expectation | 11,384 | 1,120 | 194.5 |

Automatic clearance removes 519 standard recalls including 11 cancers. On the retained exams, replacing the standard decisions adds 741 net recalls and 41 net detections (54 gained, 13 lost). The net change is +222 recalls and +30 detections. Different readers participated, so this decomposition cannot isolate the causal effect of AI assistance. Reading counts do not measure minutes or cognitive workload.

The [global recall discrepancies](AITIC.md) do not affect this calculation. It uses reader decisions directly. Filtering to global Yes would remove 65 standard, 27 gated standard and four assisted recalls, with no change to recorded cancer counts. Actual follow-up for the discordant records remains unknown.

## When the overlap changes the answer

Both assisted slots recalled 144 of the cancers detected in common. Holding that count and the published detection totals fixed, let d be the dual recalls among the AI-only cancers. A fair choice of one assisted slot per retained exam keeps an expected (228 + 144 + d)/2 cancers. It takes d ≥ 24 to match 198.

* Substituting the article's 34 gives 203.
* Substituting the workbook's 17 gives 194.5. Keeping the first slot throughout gives 190 and the second gives 199.

Under independent fair choices, 161 cancers are always retained and each of 67 others has a half chance. The exact probability of retaining at least 198 is 23.19%. This is randomness introduced by our replay, not a probability of clinical success. A reader who knows there is no second read may behave differently. The trial evaluated double reading after triage. Neither the replay nor the reporting discrepancy overturns its observed detection gain.

[Source check](aitreaders.py) takes AITIC.xlsx from the [AITIC investigators, Córdoba, version 1, CC BY 4.0](https://zenodo.org/records/17625634) and [article XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC13099413.1/PMC13099413.1.xml). [Lean 4.37.1 proof](AiticReaders.lean) verifies the slot identity, forced overlap and break-even arithmetic. Only aggregates and code are shared.
