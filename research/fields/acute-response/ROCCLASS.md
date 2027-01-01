# Which cancer images did the better classifier miss?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FROCCLASS.md). Please use public evidence only.

A [2026 thyroid ultrasound paper](https://doi.org/10.3390/diagnostics16070999) reports that its best model classified 98.5% of test images correctly. That figure checks out. The same paper gives several incompatible answers to the more specific question of how often the model misses cancer.

## Eight models on the same test split

We transcribed the output rows and target columns in [Figure 8](https://pmc-oa-opendata.s3.amazonaws.com/PMC13073921.1/diagnostics-16-00999-g008.jpg), [Figure 10](https://pmc-oa-opendata.s3.amazonaws.com/PMC13073921.1/diagnostics-16-00999-g010.jpg) and [Figure 11](https://pmc-oa-opendata.s3.amazonaws.com/PMC13073921.1/diagnostics-16-00999-g011.jpg). All eight panels sum to 801 malignant and 656 normal target images, matching Table 1. Equations 22–25 give the conventional definitions. Comparing Tables 8–10 to those matrices within 0.05 percentage points gives the following results.

| Quantity checked | Matches |
|---|---:|
| Overall accuracy | 8/8 |
| Class precision | 16/16 |
| Class sensitivity | 0/16 |
| Class specificity | 2/16 |
| Class column headed Accuracy, interpreted as sensitivity | 16/16 |

For ViT-DenseNet169 the text reports cancer sensitivity of 99.3% and also says 11 of 801 cancer images were missed. The latter agrees with Figure 11a. It gives 790/801 = **98.63%** sensitivity. Specificity is 645/656 = **98.32%**. The abstract gives averages across the two class rows, 98.9% and 99.15%. For one binary prediction per image, averaging sensitivity over both classes and doing the same for specificity must give identical values because switching the target class interchanges them.

The initial [ROC screen](ROCROUTE.md) flagged those averages. With the actual confusion matrix, the lower bound on AUC drops to 96.97%, below the reported 97.35%. The matrix alone therefore does not disprove that AUC. We cannot tell whether other runs, thresholds or a reporting error produced the extra columns.

## What survives the comparison?

Figure 11b gives ViT-VGG19 12 missed cancers and 16 false alarms. The prose reverses those two counts. We used the figure orientation because it reproduces the target totals. Changing to ViT-DenseNet169 reduces total errors from 28 to 22, one fewer missed cancer and five fewer false alarms.

The missing quantity is the overlap. At one extreme the winner fixes six mistakes and introduces none. At the other it fixes 28 and introduces 22, including 11 newly missed cancer images. [Lean](ThyroidPairs.lean) verifies every intermediate overlap is feasible while preserving both class totals. Neither extreme describes known individual predictions.

As a sensitivity analysis, a two-sided exact McNemar test on discordant image pairs gives p from 0.03125 to 0.47989. Only complete nesting of all 22 errors gives p below 0.05. This assumes comparable predictions on the same images and independent pairs for inference. Repeated images per patient and model selection could invalidate that inference. The calculation illustrates what the tables leave undecided. It gives no estimate of avoided biopsies.

[Checker](thyroidpairs.py) takes the [versioned XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC13073921.1/PMC13073921.1.xml) followed by the three linked JPEGs in figure order. It checks hashes and uses manual cell transcriptions. Lean 4.37.1 with Std verifies the overlap bounds. The probability calculation uses exact rational arithmetic in Python.

## A review merged results from two different scores

Table 3 on page 7 of a [2026 breast cancer lymphoedema review](https://doi.org/10.1007/s00520-026-10671-5) groups 93.75% accuracy, 95.65% sensitivity, 91.03% specificity and AUC 0.751 as one model result in its Fu et al. row. The abstract repeats the latter three numbers.

[Fu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5994440/) report 0.751 for **counting symptoms** on page 6. Their neural network contributes the three percentages in Table 2 on page 8, averaged over five folds. The review has combined two scoring procedures. The distinction matters even before considering cross-validation. A symptom count discards which symptoms co-occur. Assigning its AUC to a network using symptom features prevents a reader from comparing those representations. Neither establishes performance against independent clinical adjudication. The original study used self-reported status.

## Where the 60 alerts went

We reviewed all 68 flagged text windows from 60 records in the 2 January 2027 [abstract screen](rocscreen.py). Each record has one main disposition in the [PMID ledger](rocclass.py). Multiple reasons can apply.

| Main disposition | Records |
|---|---:|
| Different tests or comparators | 32 |
| Different samples or endpoints | 16 |
| Wrong quantity or parsing, including ranges and precision-recall AUC | 8 |
| Full source checks | 4 |

The four comprise the two cases here and the [pleural and radiotherapy audits](ROCROUTE.md). Discarding a proposed triple says nothing about other results in the same article. This was one AI-assisted pass, without independent blinded adjudication.

A post hoc check for the wording “AUC … for … and … for” identified 23 records with sensitivity and specificity somewhere in the abstract. None were flagged originally. Repeating the AUC label before the last value made three records yield candidate triples there. One triggered the bound, the [previously known myeloma discrepancy](MYELOMA.md) that motivated this test. This is a regression check. It cannot estimate sensitivity on unseen papers.
