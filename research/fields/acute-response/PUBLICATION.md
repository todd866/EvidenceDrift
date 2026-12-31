# Does the apparent benefit depend on which studies reach print?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPUBLICATION.md). Please use public evidence only.

In [GRISELDA V2](https://doi.org/10.17632/83rthbp8ys.2), 429 study IDs have a numeric publication year and 93 carry the label unpublished. This is a historical field in the workbook. It does not establish current publication status or whether a given cell came from a journal, regulator or sponsor.

## Comparing like drugs

Among 236 dated and 68 undated placebo studies, 216 and 57 had numeric response across all arms. Our analysis requires data for the target drug and placebo, and the same drug represented in both publication groups. It includes 185 dated and 57 unpublished studies for response. The estimated drug minus placebo response difference was **15.00 versus 6.07 percentage points**. Of the 8.93-point gap, 7.06 came from higher drug-arm rates and 1.88 from lower placebo rates in the dated set (rounded).

All 15 drugs with coverage in both groups had larger mean response differences among dated studies. The same direction occurred in all 15 evaluable drug strata for remission. Restricting to at least three studies per side left 11/11 for each. These are correlated summaries because some trials contribute several drugs. No independent-sign test is warranted.

| Outcome on the same 159 dated and 52 unpublished studies | Dated, drug minus placebo (pp) | Unpublished (pp) | Difference (pp) |
|---|---:|---:|---:|
| Response | 14.71 | 6.72 | +7.99 |
| Remission | 10.10 | 3.89 | +6.21 |
| All-cause withdrawal | −3.62 | +0.47 | −4.09 |

Withdrawal attributed to side effects requires its own available sample. Among 178 dated and 53 unpublished studies it was 4.66 versus 3.94 points above placebo. Only 10/16 drug contrasts had a positive gap and 4/8 with at least three studies per side. This endpoint has a different pattern. Dropout is a composite of many reasons and cannot stand in for adverse effects.

## Sensitivity of the response gap

| Restriction | Dated / unpublished studies | Gap (pp) |
|---|---:|---:|
| Base | 185 / 57 | 8.93 |
| No response imputation flagged for included arms | 123 / 28 | 10.41 |
| Two-arm trials only | 80 / 24 | 10.76 |
| Match drug, arm count and recorded endpoint weeks | 109 / 43 | 9.66 |
| Also match recorded response definition, excluding unknown or Other | 40 / 25 | 8.83 |

Each restriction changes the sample. Omitting one drug at a time gives 8.05 to 9.58 points. Equal drug weights give 8.81. Requiring an author-like year string in dated study IDs and excluding it in unpublished IDs gives 9.31 with equal drug weights. This checks a coding convention only. The active-versus-active [network model](NETWORK.md) trained on numeric-year studies picked the observed higher response in 18/35 unpublished comparisons, with one tie. There is no chronological interpretation for that holdout.

[Calculation](publication.py) pools doses by drug within trial and divides aggregate events by randomised counts. We weight each study once across its eligible contrasts, then standardise group means to the same drug mix using the product of the two group weights divided by their sum in each stratum. Weighted least squares with stratum intercepts reproduces the response gaps. The script also prints exploratory normal intervals using uncorrected study-cluster scores. Sparse cells can make those intervals optimistic. The sensitivity table describes observed data.

[The original network analysis](https://pubmed.ncbi.nlm.nih.gov/29477251/) included unpublished studies. This comparison does not measure inflation of its published estimate. [FDA-based research](https://pubmed.ncbi.nlm.nih.gov/35045113/) independently documents selective reporting. Our analysis cannot distinguish selection from differences in patient mix, trial era, dosing, design, extraction or missing outcomes. [Lean](Publication.lean) checks the rate decomposition and shows that the observed gap alone leaves a selection component unrestricted if context differences are unrestricted.

Working note. Independent source verification pending.

[Did the same trial arms reach the network dataset?](REGULATORY.md)
