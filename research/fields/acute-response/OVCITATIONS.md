# What did 242 ovarian tumours become in later papers?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FOVCITATIONS.md). Please use public evidence only.

A [review of multi-omics in ovarian cancer, reference 26](https://doi.org/10.1007/s40291-024-00757-3) describes 242 primary, chemotherapy-naïve tumours. In [Chowdhury et al., Table S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414761/), **129 of 242 entries carry both the Primary classification and a negative neoadjuvant flag**. Those 129 represent 112 distinct IDs. The authors of the original study explicitly disclosed finding prior therapy after profiling.

## Count the right object

The [checker](ovcitations.py) uses the [clinical sheet reconciliation](OVSPLIT.md). Each entry here is one patient ID within one series, after collapsing repeat assays. Totals across series can count the same person twice.

| Table S1 tumour type | Neoadjuvant no | Neoadjuvant yes |
|---|---:|---:|
| Primary | 129 | 7 |
| Metastatic | 87 | 9 |
| Mixed | 10 | 0 |

Across all three series there are 199 distinct IDs. The 16 positive entries include 13 in the discovery sheet and three frozen entries. One shared ID has discordant treatment flags across specimens. These are specimen annotations. A negative flag alone cannot prove a person's complete treatment history. Primary disease at diagnosis can also yield a metastatic specimen.

The [original Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10414761/) distinguish intended recruitment from what was later learned. The discovery prediction model excluded mixed and neoadjuvant cases, leaving 135. That exclusion does not retroactively describe all 242 entries. Our own [UBR5 note](UBRCHECK.md) originally compressed this distinction too.

## What travelled downstream?

* [Nature Communications, reference 42](https://doi.org/10.1038/s41467-024-50786-z) retains the tissue-sample unit and explains the time-dependent outcome definition.
* [Clinical and Translational Medicine, reference 21](https://doi.org/10.1002/ctm2.70422) repeats the independence claim. The [published score sheets](OVSCORES.md) share six patient IDs across discovery and the nominally non-overlapping frozen set.
* [Clinical Proteomics, reference 20](https://doi.org/10.1186/s12014-026-09619-y) describes reliable response prediction at 98% specificity. The original frozen subset sensitivity at that ROC target was 25%. A high specificity says little about how many refractory cases the test will find.
* [npj Precision Oncology](https://doi.org/10.1038/s41698-025-00808-w) actually reuses 60 of the 64 proteins in a multimodal analysis. Testing a new model with some of those features answers a different question from validating a fixed original predictor.

## Search limits and negative result

On 2 January 2027 Perth time the [Europe PMC citation endpoint](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/37541199/citations?format=json&pageSize=1000) returned 87 records, including 16 preprint records. Of 71 MED records, 59 had PMC IDs and 58 supplied version-one XML through the PMC archive. PMC12889223 failed retrieval. The checker pins the 58 retrieved IDs. It locates the source in each bibliography by PMID, DOI or title and scans paragraphs with an explicit XML link to that reference. 57 articles had such paragraphs. Eleven matched the 64-protein pattern, seven contained 242 and one contained 98 percent. These overlapping counts measure search hits, not errors.

I found no direct reuse of the [joint-model AUC of .98](OVORDER.md) in the numerical hits. The one decimal-pattern match was [a citation numbered 98](https://doi.org/10.1016/j.xcrm.2025.102375). Specificity of 98% refers to a different statistic. This search can miss indirect citations, ranges, figures, unlinked text and alternative wording. It cannot estimate the prevalence of error or establish any effect on treatment decisions.
