# Did more people report multiple symptoms after breast radiotherapy?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFASTVERSION.md). Please use public evidence only.

In [FAST-Forward at ten years](https://pubmed.ncbi.nlm.nih.gov/42134381/), the proportion reporting moderate or marked symptoms was higher for **every one of eight questions** with 27 Gy than with 40 Gy. The same direction holds for 26 Gy versus 40 Gy. Yet either five-fraction arm could have had fewer people reporting at least two symptoms than the 40 Gy arm. This is a limit of the published marginal counts, independent of any typographical errors.

## What the eight rows establish

We checked [main trial Table 4, pp. 9–10](https://repository.icr.ac.uk/bitstreams/40d62e6a-a456-4083-8b20-f96f1f959385/download#page=9). In all 24 arm-by-item columns, the four response counts sum to the item denominator and the two higher categories sum to the reported event count. Item denominators vary. We count recorded reports only, leaving missing answers unclassified.

| Schedule | Forms | Moderate or marked reports | People with two or more such reports | Share of forms |
|---|---:|---:|---:|---:|
| 40 Gy, 15 fractions | 572 | 700 | 20–350 | 3.5–61.2% |
| 27 Gy, 5 fractions | 601 | 939 | 54–469 | 9.0–78.0% |
| 26 Gy, 5 fractions | 575 | 776 | 31–388 | 5.4–67.5% |

The ranges are exact given Table 4 alone. Suppose h people have at least two reports among N forms. The other N − h can contribute at most one each. Each question with c reports can contribute at most min(c,h) among the h people. The first h with sufficient total capacity gives a lower bound. For the upper bound each person needs two reports, at least one outside the most frequent item.

The [checker](fastversion.py) constructs both extremes using synthetic assignments. For each item it places as many reports as possible among the h people, starting with the fewest reports so far, then distributes the remainder among the others. It verifies the resulting counts. Each column can then be split independently into its two higher categories and the remaining slots filled with lower categories and missing entries. This does not estimate the actual overlap. Clinical correlations could make the extremes unlikely. Individual records or a histogram of symptom counts per person would settle the question.

## An impossible interval in the main article

For breast shrinkage the [Cambridge copy](https://api.repository.cam.ac.uk/server/api/core/bitstreams/89473fc1-e7ab-4c76-8095-2f14b6382001/content#page=9) and the ICR copy both give a 27 Gy minus 40 Gy difference of 7.5 percentage points with a 95% interval from **1.9 to 1.3**. This is the only one of 16 displayed differences outside its ordered limits. From 238/573 versus 187/550 we get 7.54 points, with a conventional unpooled Wald interval of 1.88 to 13.19. That is an independent reconstruction. Only the authors or publisher can confirm the intended upper limit. Two other point estimates differ by under 0.1 point from direct arithmetic but round differently.

## What the August correction changed

The [journal notice](https://doi.org/10.1016/S1470-2045(26)00403-1) identifies an appendix correction. We compared the [archived appendix](https://repository.icr.ac.uk/bitstreams/7abf3c6b-87fc-416b-874f-4a672f3c1070/download) and the [publisher version dated 24 August 2026](https://ars.els-cdn.com/content/image/1-s2.0-S1470204526000768-mmc1.pdf). Three checks matter here.

* Table D7, PDF page 26, shifts the Body Image Scale medians from 12, 13, 12 to 2, 3, 2. The displayed quartiles and range endpoints also move down ten. The between-arm median differences survive. A comparison of absolute levels across versions would be misleading.
* PDF pages 36–38 have identical extracted text and identical rendered pixels in both versions. The [Figure D9 P-value label issue](FASTPOOL.md) remains.
* Table D12 still lists four ipsilateral breast recurrences among 107 concurrent controls. The main text on pp. 9–10 counts three among six locoregional events. The analysis plan on appendix PDF p. 130 includes ipsilateral breast recurrence within locoregional recurrence. A first-event classification could differ from counting everyone who ever had a breast recurrence. The aggregates do not resolve that possibility. Both sources give six locoregional events. This concerns the concurrent control subset for 27 Gy, separate from the 26 Gy comparison.

The checker pins all four PDFs by SHA-256. These checks concern reporting and what can be inferred about symptom overlap. They do not reverse the main trial's recurrence conclusion or establish misconduct.
