# Which errors reached the depression guideline from earlier reviews?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FINTERVALTRAIL.md). Please use public evidence only.

A scan of all 311 pages of the [German national depression guideline evidence supplement, version 3.0](https://dev.leitlinien.de/themen/depression/leitlinienreport/depression-vers3-0-suppl-evidenzgrundlage.pdf) matched 350 numerical entries. Nine had reversed limits or a point estimate outside the interval. All nine were visible on the rendered pages. Five came from one review. Two others reproduce discrepancies already visible in their sources.

The most consequential example for automated extraction is the Hamilton anxiety result on page 162. The guideline gives 1.12 with limits 2.56 and 0.32. Sorting those limits produces a plausible positive interval excluding zero. The source gives **−1.12 with limits −2.56 and +0.32**, which includes zero. Sorting would turn a typesetting problem into a false statistical conclusion.

## Follow the five rows upstream

| PDF page | Flags | Comparison with source |
|---|---:|---|
| [31](https://dev.leitlinien.de/themen/depression/leitlinienreport/depression-vers3-0-suppl-evidenzgrundlage.pdf#page=31) | 1 | Blinded comparisons of psychotherapy and medication. The table gives 0.02 with limits 0.15 and 0.18. [Cuijpers et al., Fig. 2](https://research.vu.nl/ws/portalfiles/portal/1307548/2015%20Cuijpers_%20Eur%20Psychiatry_%20meta%20blinding.pdf#page=7) give −0.15 to +0.18. |
| [38](NEWMEDS.md) | 1 | The lower bound −0.035 became 70.035. The journal PDF produces that string under text extraction. |
| [58](https://dev.leitlinien.de/themen/depression/leitlinienreport/depression-vers3-0-suppl-evidenzgrundlage.pdf#page=58) | 1 | Music therapy versus psychological therapies, quality of life, 11 participants. The [Cochrane abstract](https://www.cochrane.org/evidence/CD004517_music-therapy-depression) also gives −1.31 with limits −0.36 to +2.99. The [summary of findings](https://spiral.imperial.ac.uk/server/api/core/bitstreams/c0b43835-fe05-4e47-8a0e-6db4a3929dcf/content#page=29) describes a 1.31 SD increase. Both intervals allow zero. |
| [162](https://dev.leitlinien.de/themen/depression/leitlinienreport/depression-vers3-0-suppl-evidenzgrundlage.pdf#page=162) | 5 | The table prints all five effects and ten limits as positive. [Wu et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6314717/) report five negative effects and nine negative limits. The sole positive limit is the upper Hamilton anxiety bound. |
| [188](https://dev.leitlinien.de/themen/depression/leitlinienreport/depression-vers3-0-suppl-evidenzgrundlage.pdf#page=188) | 1 | For episode counts at 12 months the [Briggs et al. text](https://www.cambridge.org/core/journals/the-british-journal-of-psychiatry/article/effectiveness-of-psychoanalyticpsychodynamic-psychotherapy-for-reducing-suicide-attempts-and-selfharm-systematic-review-and-metaanalysis/389C98850F875893D54996597DF6DF3A) also gives 0.388 to 0.089. Figure 5 gives −0.388 to +0.089 around −0.149. |

The source comparisons locate where the printed versions differ. They cannot identify who introduced an error. We found no evidence here that correcting a number would change a recommendation.

## A separate discrepancy inside Figure 3

Briggs et al. distinguish the number of patients attempting suicide from the number of attempts. Figure 3 concerns the latter. For Bateman 2009 the tabular upper limit is −0.015. The forest plot label gives +0.20. The two limits imply different answers to whether that individual interval includes zero.

Using the two tabulated effects and their rounded 95% limits, a DerSimonian–Laird calculation gives a pooled standardized mean difference of −0.235 (approximately −0.502 to +0.032). This closely reproduces the published pooled interval and agrees with the inconclusive narrative. The two-sided normal test gives P ≈ 0.085 and the heterogeneity test gives P ≈ 0.297, consistent with the plot's 0.296. A separate P < 0.001 label beside the pooled result matches neither test. We cannot determine what that label refers to. This check uses summary statistics and does not verify either original trial.

## What the scan misses

The [scanner and Figure 3 calculation](intervaltrail.py) use Poppler 25.08.0 in raw reading order and a byte-pinned PDF. The pattern requires a decimal estimate immediately before a labelled 95% interval, two decimal limits and a recognised separator. It flagged seven reversed pairs and two estimates outside ordered limits. An unusual interval warrants review. The scanner makes no corrections.

The denominator counts text matches, including the [previously known case](NEWMEDS.md). It excludes unrecognised formats. For example, the overall estimate on page 31 lacks a recognised separator between its limits and was missed. Correctly ordered but wrong numbers can pass. The 341 unflagged entries have not been independently verified. Nine in 350 is a screening yield for this document, not a rate of erroneous studies or decisions.
