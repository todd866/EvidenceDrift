# Can a symptom trajectory stand in for functional response?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLINKED.md). Please use public evidence only.

Even with hindsight, a rule given the treatment arm and the published symptom trajectory must misclassify **at least 770 of 2,914 functional response labels (26.42%)**. The two partial-responder groups account for 438 of those errors. This is an empirical limit on the compressed record in this table. A clinician or model with additional information could do better.

[Zilcha-Mano et al. (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8407446/) fitted separate symptom (HRSD) and disability (SDS) trajectory models through week eight within each arm. Their abstract reports 75–88% agreement at the most and least favourable extremes. [Supplement, Table S4](https://links.lww.com/JCP/A773) supplies the intermediate groups too. The authors report conditional agreement. The following is our different question about classification.

| Arm and symptom class | SDS responder | SDS nonresponder | Minimum errors |
|---|---:|---:|---:|
| Placebo, fast | 187 | 63 | 63 |
| Placebo, partial | 190 | 231 | 190 |
| Placebo, nonresponder | 67 | 478 | 67 |
| Desvenlafaxine, fast | 186 | 33 | 33 |
| Desvenlafaxine, slow | 557 | 110 | 110 |
| Desvenlafaxine, partial | 248 | 262 | 248 |
| Desvenlafaxine, nonresponder | 59 | 243 | 59 |

For placebo, combine both SDS nonresponder columns, as in the paper's least-favourable comparison. For each row a deterministic rule must give every member the same label. With equal error costs the smaller cell is the unavoidable error count. Predicting each majority attains the sum. [Lean proof](Linked.lean) establishes the general bound and this attainable minimum. [Python check](linked.py) reads the hash-verified supplement, checks totals and enumerates all 128 rules.

## Where would additional information matter?

* At the two extremes, the best rule misses 222/1,316 (16.87%). In the remaining groups it misses 548/1,598 (34.29%).
* Among partial responders it misses 438/931 (47.05%). Checking actual SDS labels for this 32.0% of the table would resolve 56.9% of the best rule's errors by construction. This assumes perfect access to the target and says nothing about the cost or benefit of clinical reassessment.
* A majority rule would label every partial responder a functional nonresponder. In the drug arm that erases 248 functional responses. Flipping the label for that entire row would falsely assign 262 responses. Choosing different error costs moves the mistakes.

## Which patients and which claims?

Table S1 includes [4415](EMPLOYED.md) alongside eight other trials. Of 5,164 across all listed arms, 847 were outside the selected doses and placebo. The paper reports 4,317 symptom records, 3,321 disability records and 2,914 in S4 after requiring both measures and excluding the low baseline disability class. The difference of 1,403 from the symptom population includes exclusions and missing measures. It cannot be counted as treatment failure. S4 does not isolate 4415.

The model defines the classes separately by arm. The minima of 320/1,216 on placebo and 450/1,698 on drug describe two classification problems. Their similarity cannot establish equal treatment effects. The labels summarise overlapping eight-week histories. This is retrospective classification, with no baseline prediction, independent validation, employment outcome or estimate of individual treatment benefit. Even the target is a fitted class from a questionnaire. The result establishes information loss before asking how well the questionnaire captures a life.

Pending independent review.

[Does the gap persist with fixed remission criteria?](FIXED.md)
