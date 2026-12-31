# When two sensitivity checks interact

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Ffresh.md). Please use public evidence only.

The [Canadian guideline, Figure 2g](https://cfas.ca/_Library/Clinical_Practice_Guidance_Documents_/FET_RBMO.pdf#page=7) reports fewer small-for-gestational-age (SGA) events with frozen than fresh transfer. The [GRADE supplement](https://ars.els-cdn.com/content/image/1-s2.0-S1472648325005802-mmc4.docx) rates the evidence moderate. It explicitly retains precision because the interval excludes no effect and accepts the outcome as applicable. It quotes a second interval after removing a higher-risk study.

The [COMPETE fixed-weight substitution](obstetric.md) did not recur in this comparison. All ten SGA counts match size-for-age rows. Two other choices matter. What qualifies as small? How many mothers had at least one affected baby?

## Follow the two size rows

Frozen first in each pair. Denominators are the guideline's group sizes. The [methods](https://ars.els-cdn.com/content/image/1-s2.0-S1472648325005802-mmc1.pdf#page=3) specify the 10th and 90th percentiles. Figure 2f labels the final two rows Wei 2025 and Wong 2021. Matching arm sizes and event counts instead points to Wei 2019 and Wei 2025 respectively. Figure 2g has the latter ordering.

| Trial | Group sizes | Small | Large | Source check |
|---|---:|---:|---:|---|
| [E-Freeze](https://pmc.ncbi.nlm.nih.gov/articles/PMC9206534/#deab279-T2) | 307 / 309 | 8 / 12 | 9 / 10 | Table II reports separate low and high weight counts. The SGA row per clinically relevant population instead gives 9/89 and 12/107. |
| [Stormlund](https://pmc.ncbi.nlm.nih.gov/articles/PMC7399608/#tbl4) | 223 / 230 | 4 / 9 | 4 / 0 | Table 4 uses two standard deviations from expected weight and 56 / 52 observed births. This is a different severity threshold. |
| [Vuong](https://www.nejm.org/doi/pdf/10.1056/NEJMoa1703768#page=8) | 391 / 391 | 3 / 14 | 7 / 3 | Percentile rows as printed per assigned group. |
| [Wei 2019](https://ankaratjod.com/files/guncelliteratur/Esengul_turkyilmaz.pdf) | 825 / 825 | 29 / 33 | 84 / 41 | Post hoc percentile outcomes. 452 / 353 babies with weights. Ten frozen-arm weights missing. |
| [Wei 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11778674/#tbl5) | 419 / 419 | 5 / 16 | 20 / 30 | Tables 4–5 report 150 / 204 assessed live newborns, two missing per arm. |

[Code](fresh.py) checks the two size rows in three open XML tables, the Stormlund definition and the 2025 plurality counts. The remaining two reports and the guideline figures were checked manually. The 2019 PDF SHA-256 is 4712ce1fce734c5c366edeefe8d41799f61042d556acb44f7d6aa43b96fb1699.

## Same model, two choices

| Included rows | SGA odds ratio | Wald 95% interval |
|---|---:|---:|
| All five | 0.513 | 0.300–0.879 |
| Omit E-Freeze | 0.453 | 0.222–0.925 |
| Require percentile threshold, omit Stormlund | 0.507 | 0.264–0.972 |
| Apply both exclusions | 0.432 | 0.167–1.114 |

Omitting E-Freeze reproduces the GRADE sensitivity to its printed precision. Its [appendix entry](https://ars.els-cdn.com/content/image/1-s2.0-S1472648325005802-mmc1.pdf) flags recruitment below plan. The numerical match identifies the exclusion used here. The combined check is exploratory. Even without exclusions the modified Knapp–Hartung interval is 0.240–1.099 using the same heterogeneity estimate. This affects the stated reason for retaining precision. We have not reassigned a GRADE rating.

## What infant counts can establish about mothers

One twin delivery with two affected infants contributes two infant events but one affected mother. Dividing a baby count by women assigned measures an event yield. A binary odds ratio per woman requires the number of women affected. Neither quantity is the probability of being small conditional on birth.

Given e affected babies, t twin deliveries and s singletons, [Lean](Fresh.lean) proves every integer from max(ceil(e/2), e−t) through min(e, s+t) is attainable as the affected-mother count under these margins. The proof separately allows missing infant classifications. It assumes no higher multiples or further allocation constraints. Tests enumerate small families independently.

Holding the other rows fixed, the two Wei studies supply four bounds for known SGA cases. Wei 2019 has 23 / 12 twin deliveries and 416 / 329 singletons. The possible mother counts are 15–29 / 21–33. Wei 2025 has 20 / 38 twin deliveries and 112 / 130 singletons, giving 3–5 / 8–16.

* All 5,265 compatible count combinations give pooled point estimates below one (0.403–0.633). In 706 the conventional interval includes one. These combinations carry no probability weights.
* The smallest change reaching one in the upper limit is eight double-affected twin pairs across the four arms. One witness places all eight in the 2019 fresh group. After omitting Stormlund only two such pairs suffice. Neither is claimed to have occurred.
* Allowing missing weights to qualify gives 17,875 combinations with point estimates 0.389–0.705. This is a bound given the reported margins in two studies. It does not cover missing data in every trial.

The direction is stable under these checks. The claim of precision depends on decisions that the summary table leaves implicit. A distinguishing data request is modest. For each arm, report deliveries with zero, one and two affected infants, their missing classifications, the reference chart and the cutoff. No individual identifiers are required.
