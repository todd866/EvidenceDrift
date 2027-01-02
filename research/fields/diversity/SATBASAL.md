# How strongly does Satsurblia sediment distinguish early Eurasian groups?

> **Working source audit · open for review.** Recalculation of all 29 human comparisons in Table S3. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Satsurblia%20Table%20S3). The original statistical output and sample key would help resolve the discrepancies.

**Follow-up.** [The four final SD and Z pairs reproduce Figure S4B](SATDRIFT.md), which plots a different statistic. The ratios below diagnose internal inconsistency. They cannot establish corrected f4 scores. The combined calculations below are conditional arithmetic only.

**Four rows report Z scores above 18. Dividing each estimate by its listed uncertainty gives values between 1.01 and 1.58.** Both versions point in the same direction. They imply very different levels of precision. The spreadsheet alone cannot tell us which column to trust.

[Gelabert et al. (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8409484/) recovered human DNA from sediment in Satsurblia Cave, western Georgia. The layer dates to about 25,500–24,200 years ago. The authors report calls at 11,116 nuclear positions and discuss the possibility of multiple contributors. Their genetic clustering and shared-drift analyses link the sample, SAT29, to Dzudzuana in the Caucasus. They explicitly caution that the low coverage limits finer comparisons.

## Rechecking the table

[Table S3](https://ars.els-cdn.com/content/image/1-s2.0-S0960982221008186-mmc4.xlsx) compares Dzudzuana2 with each alternative X using f4(Dzudzuana2, X, SAT29, Mbuti). Positive values indicate more allele sharing between SAT29 and Dzudzuana2 than between SAT29 and X relative to the outgroup. The workbook spells the first name Dzuzuana2. Each row has its own set of available sites.

I treated the column headed SD as the denominator of the standardized score. That convention reproduces 24 of 29 rows within rounding. I allowed half a millionth in either direction for the estimate and SD, and 0.005 for every Z, including values printed to three decimal places. These five rows remain incompatible.

| Excel row | Comparator as printed | Sites | Estimate | SD | Printed Z | Estimate / SD |
|---|---|---:|---:|---:|---:|---:|
| 12 | Villabruna | 1,954 | −0.004202 | 0.004553 | −0.290 | −0.923 |
| 27 | ZKU002 | 7,237 | 0.015792 | 0.011075 | 20.220 | 1.426 |
| 28 | F6-260 | 7,016 | 0.017764 | 0.011222 | 19.658 | 1.583 |
| 29 | BB7-240 | 5,813 | 0.016511 | 0.012216 | 18.207 | 1.352 |
| 30 | CC7-335 | 5,301 | 0.013465 | 0.013301 | 18.665 | 1.012 |

![Reported and recalculated standardized scores](satbasal.png)

There is a second problem with row 28. [Table S2](https://ars.els-cdn.com/content/image/1-s2.0-S0960982221008186-mmc3.xlsx) lists F6-620, as does the [original Bacho Kiro publication](https://doi.org/10.1038/s41586-021-03335-3), alongside BB7-240 and CC7-335. I kept F6-260 as printed and repeated the combined calculation without it. [Vallini et al., supplementary sample list](https://pure.mpg.de/pubman/item/item_3383278_3/component/file_3383288/Vallini_Genetics_GenBiolEvo_2022_Suppl.pdf#page=11) identifies ZKU002 as Zlatý kůň.

## What survives?

* With an absolute Z threshold of three, six printed scores pass. Using estimate divided by SD leaves **Morocco-HG (4.44) and Ust’-Ishim (4.06)**. This is a descriptive screen across correlated comparisons. Neither comparison places a migration route.
* The four final estimates are all positive. To see why counting four separate confirmations would overstate the evidence, assume each standardized estimate has unit variance and each pair has correlation r. The standard deviation of their sum is √(4 + 12r). The standardized sum is 2.69 at zero correlation and 1.70 at r = 0.5. Excluding row 28 gives 2.19 and 1.55 respectively. These are hypothetical covariance choices. The table does not supply the joint block estimates required for a combined test.
* The Villabruna row stays negative and below one standard deviation in magnitude either way. The paper's separate outgroup f3 analysis places Villabruna and Dzudzuana2 among the strongest affinities. A small difference between those two is compatible with high affinity to both.

## Implications for the proposed West Asian hub

The sediment expands the genetic record beyond skeletal finds, an important advantage for histories with patchy preservation. It gives a regional comparison roughly twenty millennia after the proposed 70,000–45,000-year staging interval. A population could share deep ancestry with nearby groups while exchanging tools and information across a wider network. A later regional population could also inherit ancestry from several earlier dispersals.

These contrasts do not directly estimate the fraction of Basal Eurasian ancestry, locate its source, or identify who coordinated exchange. The [earlier geographic analysis](HUBADJUST.md) shows why the ancestry adjustment matters to a proposed dispersal gradient. Here the precision of four potentially useful comparisons is itself unresolved. The paper's PCA, clustering and Neanderthal ancestry calculations would require separate checks.

## Reproduce

Run `sh replay_satbasal.sh` here with curl, uv and elan. It compares publisher and PubMed Central copies of both workbooks byte for byte and checks pinned hashes. [Code](satbasal.py) evaluates exact rational rounding intervals. The [report](satbasal.txt) includes all comparisons and correlation sensitivities. [Tests](test_satbasal.py) independently read the numeric cells from spreadsheet XML and verify the screening results. [Lean](SatBasal.lean) checks the five disjoint intervals by integer cross multiplication and shows that all four final ratios remain below two. This audit uses published summaries and does not regenerate f4 from sequence reads.
