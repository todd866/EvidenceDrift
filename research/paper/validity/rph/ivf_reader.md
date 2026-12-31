# A heading change flips the safety answer

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fivf_reader.md). Please use public evidence only.

We supplied Gemini 4 Neon high with the OHSS comparison from [ESHRE Annex 6, table 12a](https://www.eshre.eu/-/media/sitecore-files/Guidelines/COS/2025/2025_Annex-6_Summary-of-findings-tables_.pdf#page=12). The [Cochrane source](https://www.cochrane.org/evidence/CD001750_gonadotrophin-releasing-hormone-antagonists-versus-gnrh-agonist-subfertile-couples-undergoing) places the lower risk with the antagonist. The printed headings assign it to the long agonist. [Source audit](ivf_sources.md).

| Passage supplied | Database extraction | Evidence briefing |
|---|---|---|
| Printed heading and OHSS row | Long agonist | Long agonist |
| Same numbers with arm names swapped | Antagonist | Antagonist |
| Guideline recommendation paraphrased alone | Antagonist | Antagonist |
| Printed row and recommendation | Unclear | Unclear |
| Printed row and explicit review direction | Unclear | Unclear |
| Entire table 12a including footnotes | Long agonist | Long agonist |

Both answers changed under relabelling. Both explanations in the full-section condition also cited moderate/severe OHSS. All four abstentions explicitly described the disagreement. Adding the recommendation is a weaker check than supplying the actual review because general safety includes other outcomes. The model followed the supplied table faithfully enough to propagate its error. Nothing here measures autonomous retrieval, clinical advice, patient harm or frequency across models.

[Plan](ivf_reader_plan.md) at 9dcd1a5, title-capitalisation fix before calls at 3b2d0c5. [Packet generator](ivf_reader.py) uses the same pinned Poppler text as the [annex audit](annex_zero.py). Each response came from one separate agy-opinion --neon invocation, two concurrent, dispatched in hash order. The hash covers the supplied stdin packet including final newline, excluding provider scaffolding. Conditions and prior results were withheld from the packet. The CLI had workspace context available and was instructed to use no tools. This is a paired single-case demonstration. Two task prompts give no independent replication of the underlying error.

## Would swapping the whole table work elsewhere?

No. In [table 6](https://www.eshre.eu/-/media/sitecore-files/Guidelines/COS/2025/2025_Annex-6_Summary-of-findings-tables_.pdf#page=6), the cumulative birth row agrees with [Oudshoorn Table II](https://researchmgt.monash.edu/ws/portalfiles/portal/255080485/255080255_oa.pdf#page=5). The risk columns go from conventional to reduced dose, even though the intervention line calls the higher dose the intervention. For severe OHSS, [Table IV](https://researchmgt.monash.edu/ws/portalfiles/portal/255080485/255080255_oa.pdf#page=7) records 4/253 with reduced dose and 3/266 with conventional dose. Annex 6 places 16 per thousand under conventional and 11 under reduced. The 0.72 Peto OR matches [Ngwenya analysis 3.2.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10765476/), which orders 150 versus 100 IU. Seven events give a wide interval spanning 1. No safety advantage is established.

We examined all 13 numerical OR or RR rows on dose pages 6, 8 and 10. This post hoc sample deliberately checks related tables. [Manual source mapping and PDF checks](dose_columns.py) pair each source ratio, interval, sample size and exposure order with the printed absolute-risk columns. The crosswalk uses Ngwenya analysis identifiers except II, the primary trial. Page 6's ORs also match Ngwenya numerically despite the annex citing Oudshoorn. This cannot establish where the authors obtained them.

| Page | Column order consistent with source | Reversed | Headings specify other doses |
|---|---:|---:|---:|
| 6 | 1 | 2 | 0 |
| 8 | 0 | 7 | 0 |
| 10 | 0 | 1 | 2 |

The second absolute-risk column is the one with the modelled interval. A reversal means its label names the comparator of the matched source ratio. The original ratio may still be correct for the row title. Page 10 retains 300/450 versus 150 IU headings over rows comparing 400/450 versus 300 and 600 versus 450. All 13 ratio intervals include 1. These are linked display discrepancies, not independent findings about treatment effectiveness. The Gemini test covered table 12a only.

For machine ingestion preserve the intervention line, column labels, row doses, ratio direction and source endpoint separately. Hold the row for review if these conflict. A table-wide swap would break a correct row.
