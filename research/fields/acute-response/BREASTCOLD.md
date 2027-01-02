# One breast cancer cohort accounts for 74 of 79 misses

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBREASTCOLD.md). Please use public evidence only.

[miRBiT](https://doi.org/10.1093/bib/bbag189) reports 79 missed breast cancers in GSE73002. Joining its [ST3 predictions](https://pmc-oa-opendata.s3.amazonaws.com/PMC13109054.1/bbag189_supplementary_materials.zip) to the original study groups shows **zero positive calls among all 74 cancers in one cohort, versus 1,200 of 1,205 in the other**. All 54 benign breast samples scored above every one of the 74 cancers.

These are results for the later miRBiT classifier. The original investigators developed a different five-marker test. Their training and test labels describe where samples came from. Both groups enter miRBiT as test data.

| Original [GEO group](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE73002) | Positive calls | AUC vs 2,683 non-cancer controls | AUC vs 54 benign breast samples |
|---|---:|---:|---:|
| TR_B, breast cancer |0/74|0.4840|0.0000|
| TS_B, breast cancer |1,200/1,205|0.9994|0.5415|
| Both |1,200/1,279|0.9696|0.5102|

AUC uses the printed cancer score and gives half credit for ties. The same comparators are used in each row. The original series has 1,206 TS_B cases, of which 1,205 appear in ST3. All 54 benign breast samples received positive calls, as did 14 of 2,683 other controls.

## The four comparisons move together

We recomputed the strict ordering of each miRNA pair directly from the GSE73002 matrix using its own GPL18941 annotation. Counts show how often the left marker exceeded the right. These are individual votes before weighting.

| miRBiT rule | TR_B cancers | TS_B cancers | Benign breast |
|---|---:|---:|---:|
| miR-4258 > miR-4730 |0/74|1,188/1,205|53/54|
| miR-663a > miR-1228-5p |0/74|1,119/1,205|47/54|
| miR-6787-5p > miR-6800-5p |2/74|1,193/1,205|53/54|
| miR-1469 > miR-1268a |0/74|1,167/1,205|52/54|

All four comparisons failed in 72 of 74 TR_B cancers. All four held in 1,086 TS_B cancers and 44 benign samples. Changing a final decision threshold cannot make the 74 cancers outrank the benign group while preserving the score direction.

[Shimomura et al., Methods, Results and Discussion](https://doi.org/10.1111/cas.12880) describe 74 previously collected cancer sera stored at −80°C and 1,206 biobank cancer sera stored at −20°C. The benign breast samples were stored at −20°C. The investigators considered storage effects likely small after normalisation in their own analysis. Here temperature and cohort travel together. Collection history, case mix, assay processing and storage remain competing explanations. Testing temperature itself would require matched aliquots handled under different conditions.

## Revisiting our earlier comparison

[Our first audit](MIRBIT.md) found 544/545 positives among cancers sharing an array key with miRBiT training and 656/734 among those without a key match. The pooled difference is 10.44 percentage points. Every shared key is in TS_B. Restricting to that group gives 544/545 versus 656/660, a difference of **0.42 points**. Including TR_B lowers the unmatched rate by 10.02 points, accounting arithmetically for 96% of the pooled gap. No shared TR_B keys exist to estimate a within-group contrast there. Key sharing alone does not establish the effect of reuse.

[Replay](breastcold.py) takes the GSE211692 and GSE73002 compressed GEO series matrices, the miRBiT supplement ZIP and [GPL18941 full text](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL18941&targ=self&form=text&view=full), in order. All four inputs are hash checked. The analysis is exploratory and counts archive records.
