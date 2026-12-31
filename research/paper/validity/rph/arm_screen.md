# Which embryos were cultured overnight?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Farm_screen.md). Please use public evidence only.

A mismatch of five cycles led to a reversed treatment comparison. [The 2021 review, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8143007/) reports 366 for Agha-Rahimi, split into 195 and 166. The mismatch already appears in the [2019 source](https://pmc.ncbi.nlm.nih.gov/articles/PMC6687221/). There is a further problem in Table 3 of the review.

* The source methods identify 195 overnight cycles and 166 same-day cycles. Its Table 2 switches A and B relative to the methods. However, the timing footnotes agree with the methods on **which group size goes with which exposure**. Clinical pregnancies are 60/195 overnight and 40/166 same day.
* The review puts 60/195 under short culture and 40/166 under long. Its labels use stricter time thresholds than the source, which defines same-day culture as at least one hour. Alignment here concerns same-day versus overnight only.
* [Joshi](https://pmc.ncbi.nlm.nih.gov/articles/PMC2970795/) reports 89 short and 415 overnight. [Wang, Fig 1 and Tables 1–2](https://advances.umw.edu.pl/pdf/2019/28/4/523.pdf#page=4) gives 321 short and 531 long transfers in the optimal embryo stratum. Both orientations match the review. Wang also explains a separate ten-cycle gap in review Table 1. Ten thaw failures precede the split into culture groups.

## Clinical pregnancy per transfer, short over long

| Mapping | RR | 95% interval | Q |
|---|---:|---:|---:|
| Printed | 1.094 | 0.953–1.256 | 2.25 |
| Exchange both numerators and denominators for Agha-Rahimi | 0.941 | 0.730–1.215 | 4.67 |
| Omit that study | 1.036 | 0.827–1.298 | 1.46 |

The [reconstruction](thaw.py) reproduces the printed RR, interval, Q and all three weights with the [existing random effects calculation](comparator.py). Sensitivity results change direction and increase estimated heterogeneity when aligned. None excludes one. We cannot recover five missing cycle dispositions, confirm the strict time cutoffs, infer effects on live birth or settle which patients should be treated from these retrospective data.

## Search and limits

The [screen](arm_screen.py) defines the Europe PMC search for open-access fertility-related titles with meta-analysis, 2020–2025. All 390 distinct XML records were retrieved. Ledger includes their SHA256 digests. Source object pattern is https://pmc-oa-opendata.s3.amazonaws.com/PMCID.1/PMCID.1.xml with the accession in both positions. The frozen CSV supplies the replay IDs. The retrieval query is broader than clinical intervention reviews.

Only 15 records supplied a comparison. The parser requires a rectangular study table with a single header, at least three rows and a fully numeric recognised size column. It compares the column sum to a single recognised abstract count. To propose a decomposition it requires two other columns adding to the total in at least two rows and at least half of the table. These rules favour tidy tables with some correct arithmetic. The seed Liu table fails the majority rule. Parser refinements followed inspection of this set, including spaced thousands and separate registry counts. No prevalence inference is warranted.

* Fourteen abstract comparisons gave eight equal sums and six discrepancies. Two flags concern sensitivity or subgroup tables ([follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC12595728/), [treatment](https://pmc.ncbi.nlm.nih.gov/articles/PMC8238312/)). Those do not require the full sample.
* Four need reconciliation of apparently comparable study lists. Abstract and summed table counts respectively are [43,427 and 48,096](https://pmc.ncbi.nlm.nih.gov/articles/PMC11657275/), [22,303 and 31,525](https://pmc.ncbi.nlm.nih.gov/articles/PMC12625511/), [2,078 and 2,121](https://pmc.ncbi.nlm.nih.gov/articles/PMC7487641/) and [22,367 and 23,359](https://pmc.ncbi.nlm.nih.gov/articles/PMC7971888/). Overlap, analytic exclusions and unit changes remain possible.
* Two tables allowed row comparisons, one also had an abstract comparison. All 26 case/control rows reconciled in [one review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12757865/). The two mismatches in the five-row transfer review are discussed above. A match is evidence of arithmetic consistency alone.

The timing adjudication is manual. The code reads the review rows, holds the other two rows fixed, and recomputes weights in each scenario. It does not establish the source's true allocation from patient records.

[A stable estimate of what?](fertility_frame.md) follows the 22,303 discrepancy through the ten pooled rows and their underlying populations.
