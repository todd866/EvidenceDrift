# Eight more cancers detected. Which ones?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPAIREDVOTE.md). Please use public evidence only.

[Erdmann et al.](https://doi.org/10.3390/ijms21113814) tested urinary microRNAs and voided urine cytology in 104 bladder cancer cases and 46 controls. Cytology detected 80 cases. The four-marker panel with cytology detected 88. **The published operating points are compatible with losing zero or 16 cancers already detected by cytology.** Both endpoints are attainable even after matching the six individual markers and all four combination rules.

## What the two counts conceal

The combined rule calls a sample positive with at least three positive votes out of five. Cytology gets one vote. A positive cytology result can therefore become a negative panel result.

| Among 104 cases | Construction A | Construction B |
|---|---:|---:|
| Both positive | 80 | 64 |
| Cytology alone positive | 0 | 16 |
| Panel alone positive | 8 | 24 |
| Both negative | 16 | 0 |
| Net gain | 8 | 8 |
| Two-sided exact McNemar p for sensitivity | 0.0078125 | 0.26819 |

These are synthetic integer constructions. Neither claims to recover the original pairings. The p-values illustrate what a paired analysis of these two constructions would return. They are not reported study tests and do not account for marker and cutoff selection in the same cohort.

Among controls cytology has zero positives and the panel has two. Both constructions therefore give the same improvement in correct classifications, from 126/150 to 132/150. The study’s arithmetic survives the check.

## What changes if cytology keeps a veto?

Consider an alternative that retains every cytology positive and adds the panel positives. It detects 88 cases in A and 104 in B, with two false positives in either construction. The apparent benefit over replacing cytology with the panel ranges from none to 16 extra detections. This is a comparison of rules on compatible samples. It gives no estimate of performance in a new population.

One extra count would resolve the case overlap at these thresholds. Report how many cytology-positive cancers were panel-negative. To understand the consequences, break those discordant cases down by grade and stage. Neither requires releasing identifiable records.

## What was verified?

The [source-linked search](pairedvote.py) reads Tables 4 and 5. Assume a common cohort within each disease group and the same dichotomised markers in all rules. The six markers in order are miR-125b, 145, 183, 221, 96 and 126. Add cytology to give 128 possible binary patterns. The first four markers require three votes, the six require four, and each threshold stays fixed when cytology joins. Unused markers, continuous scores, ROC curves and clinical attributes are outside this model.

The [Lean 4.36.0 proof](PairedVote.lean) checks the two case histograms and one common control histogram by kernel computation. It verifies the totals for all seven inputs and four rules, the endpoint switches and the alternative rule. If x cancers are lost, x + 8 must be gained and only 24 cytology-negative cancers exist. Thus x cannot exceed 16. The witnesses attain both ends. The theorem `noRecovery` rules out any function of these reported case totals that returns the correct loss count for every compatible histogram. Lean does not verify source transcription, statistical inference or biological plausibility of every joint pattern.

The [network review](https://doi.org/10.3389/fonc.2025.1649420) lists the combined test in Table 4. Its sensitivity and specificity cannot supply the missing overlap. See also [the specimen audit](SPECIMEN.md).
