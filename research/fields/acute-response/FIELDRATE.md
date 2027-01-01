# Does cancer stand out after counting the papers searched?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFIELDRATE.md). Please use public evidence only.

A [26 December post](https://x.com/aisearchio/status/2136685834460135556), reproduced in [Sulat's 27 December coverage](https://news.sulat.com/2026/12/27/ai-science-paper-audits/), circulated large counts of image matches. That coverage reported 1,005 cancer matches among 3,677 Duped matches. The denominator needed for a cancer flag rate is the number of cancer papers or images actually screened. A separate [December case audit](PANCREAS.md) checks an individual claim directly.

Here we ask a different question with observable denominators. How often do PubMed records bearing a particular title term carry the publication type Retracted Publication? We queried [Europe PMC](https://europepmc.org/RestfulWebService) on 1 January 2027. Dates below are first publication dates. These are historical cohorts, not counts of discoveries during December.

| Title search | 2015–19 retracted / total | Per 10,000 | 2020–22 retracted / total | Per 10,000 |
|---|---:|---:|---:|---:|
| Cancer | 1,874 / 288,644 | 64.9 | 1,770 / 238,278 | 74.3 |
| Depression | 28 / 26,016 | 10.8 | 75 / 23,050 | 32.5 |
| All MED records | 8,658 / 5,768,828 | 15.0 | 13,574 / 4,554,481 | 29.8 |
| Cancer, randomised trial tag | 8 / 6,280 | 12.7 | 29 / 4,222 | 68.7 |
| Depression, randomised trial tag | 6 / 1,767 | 34.0 | 5 / 1,126 | 44.4 |

Cancer exceeded depression in both overall comparisons. The ordering for randomised trials changes across periods with few retractions. In the exploratory 2015–19 screen, glioblastoma had fewer retractions (81) but a higher rate (102 per 10,000) than the word cancer. Titles overlap and miss papers using different terminology. They cannot rank entire disciplines.

## Where the signal concentrates

Within cancer titles, a broad RNA-related screen captured **5.3% of records and 49.8% of retractions** in 2015–19. The corresponding fractions in 2020–22 were **5.7% and 37.1%**. The broad prefix miR* can pick up unrelated words. Removing it and keeping microRNA*, lncRNA*, “long noncoding” and “long non-coding” still found 588 retractions among 8,388 records and 377 among 7,163 in the two periods. The narrower screen is a sensitivity check on the same data.

[Counts and live query generator](fieldrate.py) preserve both screens. The numerator uses the index tag on the original paper. Index coverage, time at risk, coordinated publisher investigations and differences in detection all influence these proportions. Neither the tag nor an automated image match establishes misconduct. No extrapolation to undetected errors or to the safety of specific treatments follows.
