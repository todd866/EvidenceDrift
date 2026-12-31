# What does “similar” leave out?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fhta.md). Please use public evidence only.

We compared the scientific and plain-language abstracts of 31 UK Health Technology Assessment reports. Five reported failure to establish noninferiority without a competing successful noninferiority result in the abstract. Two of those five lay accounts described the measured outcomes as similar without carrying over uncertainty about the trial's limit. Neither explicitly says the statistical test passed.

The [plan](hta_plan.md) was committed at 34367de before reading results. The [search](hta.py) used Europe PMC MED, this journal, 2020–2025 and two spellings of noninferiority in the abstract. All 31 PubMed XML records had English plain-language summaries. Seven lacked an eligible test result. The ledger gives exclusions, coding and paired text digests. It counts reports once, including reports with several comparisons. Abstract indexing and the specified terms determine coverage. This frame excludes the [IVF example](public_claim.md).

| Scientific abstract | Reports | Positive comparison without same-outcome caveat | Uncertainty or disadvantage | Mixed wording | No direct comparison at primary time |
|---|---:|---:|---:|---:|---:|
| Met | 15 | 12 | 1 | 0 | 2 |
| Failed to establish | 5 | 2 | 3 | 0 | 0 |
| Mixed | 4 | 0 | 2 | 2 | 0 |

These are endpoint-specific readings. A statement of higher satisfaction does not establish a continence comparison. A 3-year comparison does not answer a 15-month primary question. No lay text among the 24 gave the numerical noninferiority margin or confidence interval for the target comparison. This omission was common even when the decision was clearly communicated. Wording is judgment-dependent. The small selected frame cannot estimate the prevalence of misleading summaries or a commercial sponsorship effect.

## Two descriptive comparisons that drop a qualification

* [CAVA summary](https://pubmed.ncbi.nlm.nih.gov/34318743/). The [randomised comparison](https://pubmed.ncbi.nlm.nih.gov/34297997/) observed complications in 110/212 versus 103/212 patients with two catheter types. The 3.3-point difference falls inside ten points. The uncertainty did not establish noninferiority. The lay comparison communicates the closeness, leaving out that second fact. The separate finding favouring implanted ports addresses another comparison.
* [PHOENIX summary](https://pubmed.ncbi.nlm.nih.gov/36547875/). Average two-year developmental scores were in the normal range. In the [follow-up paper](https://doi.org/10.1111/1471-0528.17167), the difference was −2.4 points with a 95% interval from −5.4 to +0.5 across a −4 boundary. Both groups can be normal and a clinically relevant decrement can remain compatible with the data. The lay summary does acknowledge more neonatal admissions.

A stricter screen requiring an explicit false assertion that the test passed finds zero of five. A useful control is [RAPID](https://pubmed.ncbi.nlm.nih.gov/37982902/), which distinguishes a positive 16-week result from uncertainty at 52 weeks in plain language.

## Sometimes the technical abstract is the less reliable account

**EASI-SWITCH.** The [abstract](https://www.ncbi.nlm.nih.gov/books/NBK602156/) assigns 17.7% treatment failure to 53 early-switch patients in the per-protocol analysis. No integer numerator fits. Its two printed rates differ by 4.4 points despite a stated 3.7. The [results chapter](https://www.ncbi.nlm.nih.gov/books/NBK602149/) reports 9/53 versus 8/60, or 17.0% versus 13.3%. The raw difference is 3.648 points. Subtraction after rounding the two rates gives 3.7.

Both abstract intervals have lower limits above their own point estimates when read as proportions. The chapter instead gives bounds of −1 to +22 points in the intention-to-treat analysis and −7 to +14.8 per protocol. The upper bounds put the two analyses on opposite sides of the 15-point limit. The full results explain why a general reassurance would be unwarranted. The lay text retains the uncertainty and the possibility of higher failure. Moving this record from failed to mixed on full-report evidence changes 2/5 to 2/4. The numerical errors do not move either upper bound across the margin.

**PACE.** The [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/32202490/) pairs +0.19 with a 90% interval of −0.33 to −0.05. The [original trial](https://doi.org/10.1056/NEJMoa1803185) gives −0.19. Restoring the sign changes which arm the point estimate favours. The upper limit still clears +0.3. These observations locate inconsistencies in accessible records. Their production stage and prior discovery are unknown.

The replay checks source drift, numerator feasibility and aggregate counts. It cannot verify semantic labels automatically. No conclusion here requires assuming who wrote the summaries or why.

The full Gemini review timed out. On a second, narrower read Gemini received the last 1,320 characters of each of the five unsuccessful reports' lay summaries and an endpoint label, without the technical abstracts. It agreed on which two conveyed neither uncertainty nor a worse outcome. This checks the selected wording only. The remaining semantic labels are single-reader AI judgments.

[Outside this journal](outside.md) only 22 of 4,075 indexed records supplied paired fields.
