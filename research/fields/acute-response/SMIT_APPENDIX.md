# Did the review's own subgroup analysis support functional recovery?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSMIT_APPENDIX.md). Please use public evidence only.

[Smit et al.](https://doi.org/10.1017/S0033291722002422) say in the [discussion](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/92E0C2FA17EC13A33193B05CFB8D4179/S0033291722002422a.pdf/effectiveness_of_peer_support_for_individuals_with_mental_illness_systematic_review_and_metaanalysis.pdf#page=6) that peer support produced significant benefits in all three recovery categories for people with serious mental illness. Their [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC10476060.1/S0033291722002422sup001.docx) contradicts the functional part of that claim.

| Source, serious mental illness at post-test | k | Hedges' g | 95% CI |
|---|---:|---:|---:|
| Table 1 clinical |14|0.18|0.10 to 0.26|
| Table 3 functional |14|0.18|0.10 to 0.26|
| Appendix I functional |18|0.08|−0.02 to 0.19|
| [Reconstruction with t intervals](SMIT.md) functional |18|0.085|−0.033 to 0.202|

The discrepancy exists in the publication itself. Changing the interval convention cannot change the count or point estimate. The clinical row appears to have been repeated in Table 3. The original analysis files would help establish how that happened. Appendix I's moderator p tests differences between groups. The within-group inference here uses the interval.

## How widespread is the discrepancy?

[Source check](smit_appendix.py) parses the hash-pinned Word table and compares every populated subgroup estimate across the three domains with the later MetaPsy release. Counts are comparison rows. Applying a normal critical value to the same REML and Hartung–Knapp calculation reproduces 45 of 55 entries including both interval limits to two decimals. Six more match on count and g with one endpoint differing by 0.01. This exploratory fit does not identify the original software settings. The four remaining differences all concern functioning.

* Appendix I gives perinatal yes (20, 0.10) and no (5, −0.04). The release gives yes (5, −0.04) and no (20, 0.10). The Table 3 footnote also identifies five perinatal comparisons. Clinical labels agree. A functional label swap is plausible.
* Other control has g = 0.17 versus 0.14 reconstructed. Unstructured has 0.05 versus 0.07. Both pairs of interval endpoints match. Neither of these two discrepancies changes whether the interval includes zero.

## Where did the claim travel?

[Bipolar Science](https://bipolarscience.org/en/what-are-complementary-approaches-worth) quotes the three-domain statement alongside the review's cautions and overall null functional result. The [doctoral thesis, p. 71](https://www.publicatie-online.nl/files/8016/6539/6351/161580-Dorien-Smit_PDF.pdf#page=71) also describes benefits across the three domains. These are repetitions of one source. No change in a clinical recommendation has been established.

An evidence system should preserve the separate symptom, personal recovery and functioning claims. Even an accurate quotation can transmit a contradicted inference. The data leave room for a modest functional benefit. They do not establish one in this subgroup.
