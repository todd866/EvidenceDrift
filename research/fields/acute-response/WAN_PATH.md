# How eight rows became eight randomized trials

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FWAN_PATH.md). Please use public evidence only.

A [Nature Cardiovascular Research article](https://doi.org/10.1038/s44161-026-00822-6) attributes substantial long-term symptom improvement after myocardial infarction to a synthesis of eight randomized trials. Reference 146 is [Wan et al.](https://doi.org/10.1186/s12888-025-06843-y). Crossref confirms the reference and [Semantic Scholar's citation contexts](https://api.semanticscholar.org/graph/v1/paper/76a91c5b51ac533b59eddd5a30513b27c835b5f2/references?fields=contexts,title&limit=500) supply the wording. The same article is more cautious about cardiovascular benefit.

**Figure 2B has eight effect estimates. One comes from the observational [TRIUMPH registry](https://pmc.ncbi.nlm.nih.gov/articles/PMC5796757/), identified as a cohort in Wan Table 1.** The registry counted a documented depression diagnosis as sufficient for treatment status. Counting forest plot rows as independent randomized drug trials changes what readers think was tested.

## Two rows drive the size of the effect

The largest reported improvement, Vasiuk (2010), is −3.74 standard deviations. We could not match that label to any of the twelve studies in Table 1 or to a reference in the paper. A [possible source](https://pubmed.ncbi.nlm.nih.gov/21341460/) studied tianeptine, outside the drug classes named in Wan's limitations. Author and year alone cannot resolve the identity. We need the exact source and arm statistics.

The second largest, Glassman (2002), is −2.76 (−3.05 to −2.48). In the [original trial](https://pubmed.ncbi.nlm.nih.gov/12169073/) the full-sample Hamilton depression comparison had P = .14. Clinical global improvement and some subgroup comparisons did favour sertraline. A [separate extraction by Taylor et al., page 181](https://doi.org/10.1192/bjp.bp.110.077610) gives Hamilton changes of −8.4 and −7.6, SD 5.59 in each arm, with 186 and 183 participants. The standardized difference is about −0.14 (−0.35 to 0.06). Wan's −2.76 cannot describe that same contrast with those dispersions. A [subsequent reconstruction](CGI_SCALE.md) matches all three numbers using the full-sample global improvement row and its parenthetical values as SDs. The Hamilton substitution below changes outcome as well as dispersion.

## Recalculate before deciding what to believe

[Python](wan_path.py) reconstructs the DerSimonian–Laird random-effects estimate using the printed interval widths divided by 3.92 for standard errors. Negative values favour treatment. We changed only the specified rows and refitted the between-study variance each time.

| Diagnostic | Standardized difference | 95% interval |
|---|---:|---:|
| All eight as displayed | −1.023 | −1.671 to −0.375 |
| Omit unidentified Vasiuk row | −0.667 | −1.294 to −0.040 |
| Substitute Taylor's Glassman extraction | −0.605 | −1.011 to −0.199 |
| Both changes | −0.212 | −0.521 to +0.098 |

Either change alone preserves nominal significance. Together they reduce the absolute estimate by about 79% and the interval crosses zero. These are sensitivity checks selected after inspecting the data. The last row still mixes designs and does not estimate the effect from independent randomized trials alone. [Lean](WanPath.lean) verifies the arithmetic incompatibility under the stated inputs and the ceiling on randomized rows. It does not identify Wan's intended outcome.

## Which later papers used the review?

The [OpenAlex lookup](https://api.openalex.org/works?filter=cites:W4409698132) returned eleven records on 31 December 2026. All eleven DOI links were independently present in Crossref deposits. The script stores the exact reference keys and checks them with `--live`. A deposit proves a reference exists. The following five records also had readable citation passages, including the indexed excerpt above.

| Citing work | Use observed |
|---|---|
| [Genetic perspectives](https://doi.org/10.1038/s44161-026-00822-6), ref 146 | Upgrades the design count as described above |
| [Clozapine poisoning](https://doi.org/10.3389/fphar.2025.1572578), discussion | Cites Wan for drug-related troponin elevation. We found no troponin outcome in the article, its tables or the accompanying checklist, search and baseline materials. This citation cannot establish the proposed mechanism. |
| [Cardiovascular disease narrative review](https://doi.org/10.3390/jcm15186967), ref 88 | Uses Wan for tricyclic toxicity. Wan mentions tricyclics in discussion but does not evaluate the cited adverse properties. |
| [Women's cardiovascular health](https://doi.org/10.3390/jcdd13070301), ref 143 | One of several sources introducing a table of mental health interventions. Attribution of any individual effect is unclear. |
| [Post-stroke and infarction review](https://doi.org/10.1093/eurjpc/zwag144), ref 4 | Identifies prior coverage of pharmacological interventions |

Six citation contexts remain unverified. These are [incident heart disease](https://doi.org/10.1016/j.psychres.2026.117329), [cell death](https://doi.org/10.1016/j.pnpbp.2026.111801), [nonpharmacological interventions](https://doi.org/10.4103/jmedsci.jmedsci_159_25), [network meta-analysis](https://doi.org/10.1016/j.jpsychores.2026.113065) and two book records, [Antidepressiva](https://doi.org/10.1007/978-3-662-72452-1_1) and [Literatur](https://doi.org/10.1016/b978-3-437-21403-5.00054-0). They cannot be classified from titles or abstracts alone.

None of the checked passages repeats the numerical [mortality](MI_ORDER.md) or [recurrent infarction](RECURRENT_MI.md) estimates. We have evidence of a changed description of study design. We have no evidence here of a resulting prescribing change.
