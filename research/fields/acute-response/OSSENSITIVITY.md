# When two trial registries agree, what have we checked?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOSSENSITIVITY.md). Please use public evidence only.

For GATSBY the [US registry](https://clinicaltrials.gov/study/NCT01641939?tab=results) and [European registry](https://www.clinicaltrialsregister.eu/ctr-search/trial/2012-000660-22/results) agree on a hazard ratio of 1.15 with 95% limits 0.87–1.60. The [Lancet Oncology paper](https://pubmed.ncbi.nlm.nih.gov/28343975/) gives 0.87–1.51. The same two survival medians and one-sided P value to published precision identify the comparison. The registries describe an adaptive design with an interim treatment selection adjustment to the test. We cannot tell whether that accounts for the interval difference. Two records of one analysis provide no independent replication.

We reviewed the 25 [log-symmetry flags](OSPRECISION.md) across 17 records. The screen tests whether the square of a hazard ratio could equal the product of its confidence limits within rounding. A mismatch can reflect the interval method, the reported precision or a transcription issue. This ledger distinguishes what could be checked from what remains open.

## What a pooled analysis could inherit

If a fixed-effect extractor infers standard errors from two-sided 95% log-interval widths, switching sources changes its unnormalised inverse-variance weights as follows.

| Trial | US registry | Paper | Registry / paper weight |
|---|---|---|---:|
| [CALGB 90401](https://clinicaltrials.gov/study/NCT00110214?tab=results) | 0.7–1.05 | [0.78–1.05](https://pubmed.ncbi.nlm.nih.gov/22454414/) | 0.54 |
| GATSBY | 0.87–1.60 | 0.87–1.51 | 0.82 |
| [BRIGHTER](https://clinicaltrials.gov/study/NCT02178956?tab=results) | 0.86–1.02 | [0.86–1.20](https://pmc.ncbi.nlm.nih.gov/articles/PMC9433958/) | 3.81 |

All six intervals contain one. For CALGB the HR (0.91), P value (0.181) and medians agree. The lower limit 0.78 would round to 0.8 at one decimal. These are hypothetical weight changes for separate questions. We found no reason to pool these trials together and no evidence that the discrepancies changed guidance.

In [VICTORIA](https://clinicaltrials.gov/study/NCT02054338?tab=results), the US record gives HR 0.98 (0.87–1.19). The [European synopsis](https://www.clinicaltrialsregister.eu/ctr-search/rest/download/result/attachment/2006-001139-23/1/6695) gives 1.01 (0.87–1.20) on PDF page 9 and 1.01 (0.87–1.19) on page 11. Both sources give medians of 18.9 and 19.1 months and P = 0.86. The point estimates straddle one. A reversal of treatment reference would require reciprocating and exchanging the limits too. These summaries do not resolve the correct coding.

## The other 21 flags

| Trial or registry | Count | What the analysis represents |
|---|---:|---|
| [CheckMate 577](OSPRECISION.md) | 1 | Likely decimal error. The independent reporting uses a different confidence level. |
| [EMERALD](EMERALDOS.md) | 1 | Explicit profile likelihood interval. Asymmetry is legitimate. |
| [NeoALTTO](https://clinicaltrials.gov/study/NCT00553358?tab=results) | 4 | Outcome 14 compares post-treatment pathological response with nonresponse in landmark populations. Treatment randomisation does not randomise response. Interval method unresolved. |
| [SAVOIR](https://ascopubs.org/doi/full/10.1200/JCO.2020.38.15_suppl.5002) NCT03091192 | 1 | The trial abstract reproduces 0.51 (0.21–1.17) and P = 0.110. No source discrepancy established. |
| [NCT04590963](https://cdn.clinicaltrials.gov/large-docs/63/NCT04590963/SAP_001.pdf#page=75) | 2 | The primary HPV-unrelated OS analysis specifies profile likelihood. The full analysis set is a distinct comparison. |
| [NCT03706690](https://cdn.clinicaltrials.gov/large-docs/90/NCT03706690/SAP_001.pdf#page=70) | 1 | The plan on pp. 70 and 77 links survival to a primary method using profile likelihood. The exact registry implementation remains unverified. |
| [NCT01844986](https://cdn.clinicaltrials.gov/large-docs/86/NCT01844986/SAP_003.pdf#page=50), [NCT03737643](https://cdn.clinicaltrials.gov/large-docs/43/NCT03737643/SAP_001.pdf#page=71), [NCT01874353](https://clinicaltrials.gov/study/NCT01874353?tab=results) | 1 + 2 + 1 | China comparisons. The first two global plans describe profile likelihood for progression and link survival methods to progression. We did not assume the regional analyses used identical procedures. |
| [NCT02273375](https://cdn.clinicaltrials.gov/large-docs/75/NCT02273375/SAP_001.pdf#page=21) | 4 | The plan names profile likelihood for disease-free survival on p. 16. The overall survival section does not establish it for all four comparisons. |
| [NCT03519971](https://cdn.clinicaltrials.gov/large-docs/71/NCT03519971/SAP_002.pdf#page=70), [NCT03367702](https://clinicaltrials.gov/study/NCT03367702?tab=results), [NCT01244191](https://clinicaltrials.gov/study/NCT01244191?tab=results) | 1 each | Method unresolved. A log-rank test label alone does not determine how a confidence interval was built. |

## What happens to the apparent sponsor cluster?

The most flagged lead sponsor by number of records was AstraZeneca. Seven of its 34 screened records triggered the test versus 10 of 650 others. Selection was retrospective. We widened the allowed error around each of the three printed values to at least the indicated amount without changing their centres. This sensitivity analysis asks how much the detector depends on precision. It does not correct the values.

| Allowed half-width | All flagged comparisons | AstraZeneca records | Other records |
|---|---:|---:|---:|
| Half the final displayed unit | 25 / 1,011 | 7 / 34 | 10 / 650 |
| At least 0.005 | 15 / 1,011 | 4 / 34 | 7 / 650 |
| At least 0.05 | 1 / 1,011 | 0 / 34 | 1 / 650 |

The cluster persists at the middle tolerance. At that tolerance three of the four remaining AstraZeneca records concern China analyses. The fourth is SAVOIR. Common modelling choices and small subgroup analyses could create clustering. We have no estimate of sponsor-specific error rates. The widest tolerance misses the documented BRIGHTER discrepancy, so suppressing flags also loses useful signals.

[Checker](ossensitivity.py) joins the [original screen](osprecision.py) to lead-sponsor metadata by trial ID and checks equality of the two 1,610-record sets and API versions. It reads the outcome and metadata directories in that order. The --fetch option requests a fresh pair. ClinicalTrials.gov snapshot 2026-12-29T10:00:05. The source comparisons above are manual. The VICTORIA PDF SHA-256 is ae066e6233398b36a89172725a0d579a3f0558960fb425dc0007b87d20d53ed9.
