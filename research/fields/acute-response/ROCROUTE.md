# How many cancers survive the first diagnostic decision?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FROCROUTE.md). Please use public evidence only.

A [pleural effusion study](https://doi.org/10.1155/humu/5946608) gives enough information to see why accuracy for one test can mislead a reader about the decision sequence. It also supplies three different numbers for cancer detection. Two can coexist. The third needs an explanation.

## What the order of the tests changes

The study enrolled 564 people, including 170 with malignancy. Its proposed sequence assigns tuberculosis first using ADA. Only those who pass that step reach a cancer decision based on CEA or CYFRA21-1. The authors describe further evaluation for selected unresolved cases.

* Applied across the cohort, ADA correctly identifies 249 of 299 tuberculosis cases and misclassifies 28 of 265 others.
* The cancer panel alone detects 167 of 170 malignancies and flags five of 394 benign cases.

How many of the 167 would reach the cancer decision? **Every integer from 139 to 167 is possible** with those margins. All 28 false tuberculosis calls could fall among marker-positive cancers, or all 28 could fall among the 95 inflammatory cases. No independence assumption resolves which patients actually overlap. The [Lean proof](PleuralRoute.lean) establishes sharpness for this simplified sequence before any subsequent rescue or overrides.

| Source | Malignancies detected | Sensitivity |
|---|---:|---:|
| [Figure 5d](https://pmc-oa-opendata.s3.amazonaws.com/PMC13084142.1/HUMU-2026-5946608-g028.jpg), standalone OR rule | 167 | 98.2% |
| [Figure 5e](https://pmc-oa-opendata.s3.amazonaws.com/PMC13084142.1/HUMU-2026-5946608-g029.jpg), algorithm performance and accompanying results text | 155 implied | 91.2% |
| [Figure 5f](https://pmc-oa-opendata.s3.amazonaws.com/PMC13084142.1/HUMU-2026-5946608-g030.jpg), three-way matrix | 164 | 96.5% |

Figure 5f sends three cancers to tuberculosis and three to inflammation. Its diagonal gives exactly the stated 481/564 correct classifications. It fits the standalone totals if the first gate removes three marker-positive cancers and three of the five benign marker positives. That is a possible joint allocation, not a reconstruction of individual records.

With only three gated cancers the unchanged marker rule must retain at least 164. Figure 5e instead reports the same sensitivity and specificity as CEA alone in 5d. Its cancer specificity is 98.7% against 392/394 (99.5%) in 5f. The text switches between strict and inclusive cutoffs. A different rule, ties, dataset or subsequent decisions would need explicit accounting. Regardless of the mechanism, panels e and f cannot both summarise the same final classifications.

Two further checks matter here.

* The reported ADA counts imply positive and negative predictive values of 89.9% and 82.6%. The results and [Figure 1e](https://pmc-oa-opendata.s3.amazonaws.com/PMC13084142.1/HUMU-2026-5946608-g005.jpg) give 84.2% and 88.7%. This assumes ordinary unweighted values in the stated cohort.
* A score whose threshold detects 167 cases and excludes 389 controls must have empirical AUC at least 167 × 389 / (170 × 394) = 0.96989. The binary rule itself scores 0.98483 with half credit for ties. The paper also reports 0.957. A separately fitted continuous combination could explain this difference. [Figure 5b](https://pmc-oa-opendata.s3.amazonaws.com/PMC13084142.1/HUMU-2026-5946608-g026.jpg) shows a multilevel curve. We cannot assign its AUC to the binary rule without a score definition.

## A second check on an independent test cohort

A [radiotherapy study](https://doi.org/10.1186/s12880-026-02573-z) predicts dry mouth at 12 months. Table 2 lists 31 affected and nine unaffected test patients. Table 3 gives the week-four combined SVM 100% sensitivity, 86% specificity, 94% accuracy and AUC 0.81. No integer count out of nine rounds to 86%, and no count out of 40 rounds to 94%. Even allowing rounding, the same-score AUC must be at least 0.995 × 0.855 = 0.850725. This rules out one ordinary unweighted evaluation on that split. The table gives variability estimates and the methods describe cross-validation during training. Averaging or reporting different evaluations could break the single-split assumption. The underlying predictions are needed to resolve this.

## How these papers surfaced

The [screen](rocscreen.py) collected 2,366 Europe PMC MED records on 2 January 2027 using first publication year 2026, cancer terms in title or abstract, and sensitivity, specificity and AUC in the abstract. It extracted candidate triples within 210 characters from 1,046 records. Of 1,959 windows, 68 in 60 records failed a rounding-aware bound. For sensitivity s and specificity c the lower bound is sc and the upper bound is 1 − (1−s)(1−c). Correctly ordered pairs force the lower limit and reversed pairs force the upper limit. See the [rank proof](MyelomaROC.lean) for the lower bound.

These are search leads. A [thyroid paper](https://pubmed.ncbi.nlm.nih.gov/42890555/) triggered a false alarm by proximity to a precision-recall AUC. The screen missed the [known myeloma conflict](MYELOMA.md) because the second marker shared an AUC label. We selected the two full texts above for detailed checks. The screen cannot estimate error prevalence.

[Checker](rocroute.py) pins the [pleural XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC13084142.1/PMC13084142.1.xml) and [radiotherapy XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC13632303.1/PMC13632303.1.xml). Figure transcription was manual. Lean 4.37.1 with Std. The screen prints sorted PMID set hashes to detect changes in indexing. The full and flagged set SHA-256 values were respectively `b82b4d6f7a9b42c2aab7872f2bee576d974a061334a72cc4ac400b832723ed91` and `9bf6e279b298abe3092ef5ae46def9dbdb482a01f3a13728ac6a81b54e1030bd`.
