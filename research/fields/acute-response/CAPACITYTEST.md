# A cancer classifier can predict a coin toss if it has seen the sample

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCAPACITYTEST.md). Please use public evidence only.

We assigned random labels to real serum profiles and deliberately varied how often a second record of the same array appeared in training. With 2,550 markers, a linear model ranked the random labels at **0.488 AUC with no linked profiles, 0.849 with half linked and 1.000 rounded with all linked**. Training and evaluation had zero GEO sample accessions in common throughout.

This is a controlled experiment on [two archives with molecular overlap](GASTRIC.md). We chose the exposure fractions. They are not estimates of the overlap or accuracy of any published model.

## Change the fraction seen, keep the test fixed

Each evaluation set contains 48 gastric, 24 colorectal and 24 oesophageal cancer profiles from [GSE164174](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE164174). Each training set has the same counts from [GSE211692](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE211692). Starting with different arrays, replace training rows with the evaluation arrays' counterparts in steps of 24. Keep diagnosis, random label and training size fixed at every replacement. Random labels are balanced within each diagnosis, so they convey no disease information. Both records of a linked array carry the same random label.

| Evaluation profiles seen | Gastric vs other cancer, ridge | Random labels, ridge | Random labels, nearest neighbour |
|---:|---:|---:|---:|
|0%|0.9343|0.4876|0.4940|
|25%|0.9617|0.7025|0.6283|
|50%|0.9798|0.8487|0.7523|
|75%|0.9926|0.9478|0.8734|
|100%|1.0000|0.99999|1.0000|

Why can 50% exposure give much more than 0.75 AUC? AUC compares a positive with a negative. With equal exposure fraction q in each class, only (1 − q)² of pairs have **both** members unseen. If a score ranks every pair involving a seen member correctly and splits the remaining pairs evenly, AUC is 1 − (1 − q)²/2. That gives 0.875 at half exposure. This is an illustrative ranking rule. A nearest neighbour returning only a binary vote has many more ties.

## Give the model more coordinates

In a separate endpoint experiment we randomised the labels again, selected nested random marker subsets and alternated which half supplied training. We scored each evaluation half both ways. Same gastric versus other cancer contrast, ridge regression throughout.

| Markers | Random, unseen | Random, seen | Diagnosis, unseen | Diagnosis, seen |
|---:|---:|---:|---:|---:|
|8|0.4935|0.6545|0.6857|0.7712|
|64|0.4991|0.9239|0.8383|0.9854|
|512|0.4983|0.9998|0.9128|0.9999|
|2,550|0.4926|1.0000|0.9278|1.0000|

Adding coordinates improved discrimination on unseen arrays for real labels. It also let the linear model recover arbitrary labels on repeated arrays. Eight coordinates already sufficed for nearest neighbour to recover the repeated random labels at 1.0000 AUC. Marker count is an experimental input. It does not measure intrinsic biological dimension.

The comparator matters too. Against the archive's non-cancer groups A, B and C separately, the full ridge model scored 0.9958, 1.0000 and 1.0000 on unseen arrays. Repetition added little there. Separating these source groups can reflect recruitment or processing as well as disease. An unseen array does not certify an unseen donor or an independent clinical site.

## Audit design

[Replay](capacitytest.py) takes the five hash-checked inputs of [the gastric audit](GASTRIC.md). We selected pairs by array code and cell position with at most 25 differences above 0.000501 across 2,550 aligned values. Eligible counts were 1,415 gastric, 50 colorectal, 50 oesophageal and 487, 425 and 504 non-cancer A, B and C. Both archive versions were used to screen for matches. The exercise estimates performance on that selected set only.

Each of 32 seeded draws samples two disjoint halves without replacement, then swaps their roles. Results are means of 64 within-half AUCs with half credit for ties. The draws reuse observations. They are not independent replications. We standardised each marker using training data alone. Ridge scores use targets ±1 and a penalty equal to the mean squared length of the standardised training vectors. Nearest neighbour uses Euclidean distance. The endpoint and graded experiments draw different samples and label allocations. No marker or penalty was selected by maximising test AUC.

The missing quantity in an actual audit is the fraction of evaluation profiles already represented in training. Without the split manifest, this curve cannot correct a reported AUC.
