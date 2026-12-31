# Does the same depression questionnaire mean the same thing in both trial arms?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEP_TRANSFER.md). Please use public evidence only.

In a Canadian peer-support trial, the questionnaire and a brief diagnostic interview gave different estimates of the benefit. Even without the individual records, the published totals force a difference between arms in how often the questionnaire flagged women who were negative at interview.

## A paired check in Canada

At 12 weeks [Dennis and colleagues](https://www.bmj.com/content/338/bmj.a3064) reported these counts. The EPDS threshold was 13. Assume that the two measures cover the same respondents within each arm. The displayed denominators sum to 612, while the abstract reports 613 follow-ups. The calculation uses the outcome denominators.

| Outcome | Peer support | Usual care |
|---|---:|---:|
| EPDS positive | 40/297 | 78/315 |
| Brief interview positive | 14/297 | 23/315 |
| EPDS positive among interview negatives, all possible overlaps | 26–40 of 283 | 55–78 of 292 |

The questionnaire gap was 11.29 percentage points and the interview gap was 2.59. In all 360 possible pairs of overlap counts, **the screen-positive rate among interview negatives was 4.70 to 17.53 percentage points higher in usual care**. The smallest difference occurs at opposite overlap extremes, 55/292 minus 40/283. No assumption that interview positives are a subset of questionnaire positives is needed.

This is a constraint on observed frequencies. It does not establish a change in population specificity or an effect of support on how people answered. The interview was shortened and unvalidated in this form. Interview-negative participants may have had substantial symptoms. Conditioning on a post-treatment interview also selects potentially different groups in each arm. [Earlier audit of baseline symptoms and subsequent contact](POST_PEER.md).

## Can an external calibration recover diagnoses in Hong Kong?

This separate check uses the lower threshold of 10. In the [Hong Kong trial flowchart](https://www.fhs.gov.hk/english/archive/files/reports/DH_booklet_18-7-2013.pdf#page=32), 30/215 (13.95%) and 51/215 (23.72%) respondents crossed that threshold at six months. The [BMJ individual participant meta-analysis](https://www.bmj.com/content/371/bmj.m4022) estimates 85% sensitivity and 84% specificity against semi-structured interviews across 36 studies with 9,066 participants.

If p is interview prevalence, the expected fraction positive on the questionnaire is

    sensitivity × p + (1 − specificity) × (1 − p).

The pooled inputs give 0.16 + 0.69p. Even a population with zero interview cases would have 16% expected positives. Equating that expectation to 30/215 gives an impossible prevalence of approximately −3%. Dropping negative estimates to zero would hide the failed assumption.

We checked every study in [supplementary eFigure 3a, page 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC7656313/#supplementary-materials1). Allow each trial arm its own prevalence between zero and one, with the same accuracy pair applied to both.

* **15 of 36** printed sensitivity and specificity pairs can reproduce both observed proportions exactly.
* Allowing half a percentage point for rounding raises that number to **17**.
* For **11** studies even the printed upper specificity confidence limit plus rounding remains below the required 86.05%.

This is an arithmetic test of direct substitution. The studies span pregnancy and postpartum populations. The counts give every study one vote and do not estimate a population failure rate. The Hong Kong observations have sampling error too. A 16% expectation can readily produce a sample below 16%. Neither the pooled study nor the trial is contradicted. The Hong Kong trial used an external positive predictive value for its [cases-prevented calculation](HK_POST.md), a different assumption from transporting sensitivity and specificity.

For a trial intended to estimate prevented diagnoses, collect blinded follow-up interviews in both arms, including a probability sample of questionnaire negatives. Publish the cross-tabulations and sampling fractions by arm. That would let readers test the conversion directly.

[Lean](EpTransfer.lean) proves the Canadian bounds after cross multiplication and the pooled minimum. [Python](ep_transfer.py) checks all overlaps and the 36 calibration pairs. The supplement hash and row order are recorded in the script. All 108 transcribed values were compared with a separate text extraction from the figure.
