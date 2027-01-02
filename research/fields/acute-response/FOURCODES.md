# Two positive cancer tests and one lost distinction

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFOURCODES.md). Please use public evidence only.

**In a public serum dataset, the continuous liver cancer score ranked 92.0% of liver–ovarian pairs correctly. The best possible ranking from both tests' binary calls attained only 83.84%.** This is an information limit for these samples and these two outputs. It is independent of the algorithm reading the calls.

We applied [Yokoi et al., ovarian model 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6192980/) and [Yamamoto et al., eight-marker liver index](https://pmc.ncbi.nlm.nih.gov/articles/PMC6996324/) to the same [GSE113740 serum matrix](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE113740). We used the printed coefficients, intercepts and published zero thresholds. Both equations were developed for different tasks. The head-to-head comparison below is an exploratory stress test.

## Which samples get the same answers?

| Female-labelled samples | Both negative | Ovarian only | Liver only | Both positive |
|---|---:|---:|---:|---:|
| Liver cancer | 1 | 0 | 9 | 67 |
| Ovarian cancer | 1 | 15 | 0 | 9 |

The 77 × 25 comparison gives 1,925 pairs. In 604 pairs, the two samples get identical answers on both tests. That forces a tie for any deterministic score using only these answers. Another 157 pair-equivalents of ranking credit separate the best binary-input score (1,614) from the continuous liver score (1,771).

[Lean 4.36.0 proof](FourCodes.lean) gives half credit for a tie and bounds each ordering of two different codes by the larger of the two opposing pair counts. One order attains all six bounds simultaneously. From lowest to highest liver score it is ovarian only, both negative, both positive, liver only. Any real-valued ranking of four codes can be replaced by natural-number ranks preserving ties. The proof starts at the count table. It does not establish the disease labels, coefficients or expression values.

Among just the 67 × 9 double-positive pairs, the continuous liver score still ranks the liver sample higher 79.4% of the time with half credit for ties. This is where a binary report discards information that a second reader cannot retrieve without another input.

## What the original task changes

The liver score achieves AUC 0.996 against 1,033 general non-cancer samples, 0.981 against 139 samples with chronic hepatitis or cirrhosis and 0.717 against 300 other cancers. In the latter comparison 162 of 300 other cancers trigger both equations, including 21 of 25 lung cancers. The liver study itself discusses limited discrimination from other cancers.

These are descriptive calculations across the full series, including development samples. The series also [shares ovarian profiles with earlier studies](SERUMLINKS.md). It cannot establish independent clinical performance. Collection sites and storage differ, and the ovarian labels include borderline tumours under the matching screen. The sample mix is artificial. No clinical pathway is assumed to use these two calls in isolation.

[Replay](twoscores.py) takes the [compressed matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE113nnn/GSE113740/matrix/GSE113740_series_matrix.txt.gz) and [platform annotation](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL21263&targ=self&form=text&view=full). It combines both HCC title groups (305 and 40) and reconstructs the reference group from 959 numbered non-cancer, 10 non-cancer control and 64 XA/XB titles. The remaining groups are the 46 hepatitis, 93 cirrhosis and twelve 25-sample cancer groups. NumPy 2.6.0 and SciPy 1.18.1.
