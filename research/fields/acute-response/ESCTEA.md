# How a safety analysis can miss 174 people and keep its headline result

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FESCTEA.md). Please use public evidence only.

[Yin et al. (2023)](https://doi.org/10.1186/s12888-023-05382-8) count 42 people with at least one treatment-emergent adverse event in the Corruble trial. The sponsor's 12-week safety analysis implies 216. Both arms have much higher rates than the review shows. Because the analysis compares one rate with the other, much of that difference cancels.

## Trace one row

The review's [supplement, Figure S11](https://pmc-oa-opendata.s3.amazonaws.com/PMC10675869.1/12888_2023_5382_MOESM1_ESM.doc) compares escitalopram with newer antidepressants. The [trial synopsis, pp. 5 and 10](https://www.clinicaltrialsregister.eu/ctr-search/rest/download/result/attachment/2006-006540-54/1/1283) lists agomelatine first. Here both sources use the same column order.

| Quantity | Escitalopram | Agomelatine |
|---|---:|---:|
| Randomised, also review Table 1 | 160 | 164 |
| Figure S11, Corruble 2013 | 23/164 (14.0%) | 19/160 (11.9%) |
| Sponsor, any emergent adverse event through week 12 or earlier end | 112/160 (70.0%) | 104/163 (63.8%) |
| Withdrew because of an adverse event | 13/160 | 4/164 |

S11 gives escitalopram four more participants than were randomised to it. The sponsor reports percentages, and each allows only one integer count at the stated precision and safety denominator. The [journal article](https://academic.oup.com/ijnp/article/16/10/2219/652957) gives longer-term safety figures. Substituting those would change the observation window.

There is a possible clue in the disposition table. On escitalopram 22 withdrew and one was lost to follow-up. On agomelatine 19 withdrew and one was lost. That can produce 23 and 19 only by treating losses differently across arms. The extraction history is unknown.

## What changes under the review's pooling method?

Fixed-effect Mantel–Haenszel risk ratios with 95% confidence intervals, escitalopram over comparator. Each person counts once if they reported any qualifying event, regardless of severity, frequency or attribution.

| Rows used | Agomelatine only, 2 trials | All S11, 11 estimable trials |
|---|---:|---:|
| As plotted | 1.251 (0.945–1.657) | 0.969 (0.927–1.012) |
| Substitute Corruble safety figures | 1.152 (0.996–1.333) | 0.977 (0.937–1.018) |
| Also substitute second sponsor report | 1.150 (0.994–1.331) | 0.976 (0.937–1.018) |

The [second synopsis, p. 10](https://www.clinicaltrialsregister.eu/ctr-search/rest/download/result/attachment/2010-023576-10/1/5393) reports 55/141 versus 44/144 over 13 weeks. S11 gives 56/143 versus 44/144. The last line tests sensitivity to that window and population. It does not establish a second extraction error.

Every interval includes one. The separate [Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC10675869/figure/Fig5/) comparison with other SSRIs excludes both trials and reproduces at 0.932 (0.892–0.975). This finding leaves that result untouched.

[Calculation and source hashes](esctea.py) · [Pooling functions](esc4111.py). Manual plot transcriptions reproduce the totals and heterogeneity statistics in both analyses. The script checks sponsor text and rounding. Other rows have not all been checked against trial records. These results establish a discrepancy in reported safety burden. They do not establish intent, drug causation, or a change in clinical advice.
