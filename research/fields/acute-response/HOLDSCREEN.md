# Which patients helped choose the cancer model?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHOLDSCREEN.md). Please use public evidence only.

In a targeted search of 230 open-access oncology papers, **at least 20 explicitly describe using validation performance to rank or choose models**. The word validation alone cannot tell a reader whether a cohort was still available to test the winner. A validation set can legitimately guide development. The key question is which outcomes remained unseen when the rule was fixed.

## Follow the outcome through the method

| Study | What the description establishes |
|---|---|
| [Prostate cancer](https://doi.org/10.1038/s41746-025-02297-4) | MSKCC and GSE70770 helped select the final algorithm by mean concordance, together with parsimony and stability. They are external to fitting but involved in selection. |
| [Low-grade astrocytoma](https://doi.org/10.1371/journal.pone.0359523) | The reported selection criterion combined performance in REMBRANDT and CGGA. The latter is described as external validation. |
| [Melanoma](https://doi.org/10.3389/fcell.2026.1939452) | Six GEO cohorts supplied the scores for choosing GBM. Figure 5 compares the chosen signature with others on those same cohorts and TCGA. |
| [Liver cancer](https://doi.org/10.3389/fimmu.2026.1624883) | The 30% test split decided the winner among 101 candidates. The article also reports OEP000321 separately and compares candidates there. The split alone cannot establish how the selected procedure will travel. |
| [Head and neck cancer](https://doi.org/10.1177/11772719261463532) | The paper explicitly confines ranking to training and internal validation and reserves GSE41613 and ICGC for external assessment. |
| [Gastric cancer](https://doi.org/10.1038/s41698-026-01359-4) | The stated procedure fixes the algorithm and risk threshold in TCGA before GEO evaluation. |
| [Triple-negative breast cancer](https://doi.org/10.1007/s10565-026-10250-8) | The paper explicitly discusses optimism when comparing 101 models using a 97-case training set and the lack of an archived nested resampling record. |

These are source descriptions, not inspections of private fitting code. An additional evaluation on an unrelated endpoint cannot by itself validate survival prediction. We have not ruled out other held-out analyses in these papers.

## How we counted

The [screen](holdscreen.py) freezes the Europe PMC query, 230 distinct PMC identifiers and a digest covering all 230 full-text XML files. The search used 2026 first publication, open access, cancer, carcinoma or tumor in title or abstract, and the terms 101, CoxBoost and C-index. The terms can occur separately. This is a search for one family of methods, not a representative sample of oncology.

We matched short fragments within body paragraphs containing evaluation-cohort language, concordance, a ranking term and a choice term. **66 fragments in 51 papers** triggered review. The checker prints zero-based XML paragraph positions. The following 20 examples explicitly describe using validation results in ranking or choosing models. They form a conservative documented subset. Other hits remain outside this count. The check for these IDs verifies retrieval, not interpretation.

[12813880](https://pmc.ncbi.nlm.nih.gov/articles/PMC12813880/) · [12868606](https://pmc.ncbi.nlm.nih.gov/articles/PMC12868606/) · [12884624](https://pmc.ncbi.nlm.nih.gov/articles/PMC12884624/) · [12917040](https://pmc.ncbi.nlm.nih.gov/articles/PMC12917040/) · [12946077](https://pmc.ncbi.nlm.nih.gov/articles/PMC12946077/) · [12988925](https://pmc.ncbi.nlm.nih.gov/articles/PMC12988925/) · [12992800](https://pmc.ncbi.nlm.nih.gov/articles/PMC12992800/) · [13132838](https://pmc.ncbi.nlm.nih.gov/articles/PMC13132838/) · [13158725](https://pmc.ncbi.nlm.nih.gov/articles/PMC13158725/) · [13202878](https://pmc.ncbi.nlm.nih.gov/articles/PMC13202878/) · [13461941](https://pmc.ncbi.nlm.nih.gov/articles/PMC13461941/) · [13543803](https://pmc.ncbi.nlm.nih.gov/articles/PMC13543803/) · [13560452](https://pmc.ncbi.nlm.nih.gov/articles/PMC13560452/) · [13579322](https://pmc.ncbi.nlm.nih.gov/articles/PMC13579322/) · [13579852](https://pmc.ncbi.nlm.nih.gov/articles/PMC13579852/) · [13638666](https://pmc.ncbi.nlm.nih.gov/articles/PMC13638666/) · [13719984](https://pmc.ncbi.nlm.nih.gov/articles/PMC13719984/) · [13773281](https://pmc.ncbi.nlm.nih.gov/articles/PMC13773281/) · [13889761](https://pmc.ncbi.nlm.nih.gov/articles/PMC13889761/) · [13896068](https://pmc.ncbi.nlm.nih.gov/articles/PMC13896068/)

The melanoma example fell outside the screen because evaluation and selection details span sentences. The head and neck study triggered it despite the explicit separation of external assessment. No rate of biased studies follows from the hit rate. A ranked model can be clinically useful. We cannot estimate its optimism from the wording alone.

[The breast cancer workbook audit](AAMRANK.md) checks the ranking arithmetic in one article. [Our two-trial experiment](POLICYSEARCH.md) measures how scores changed when evaluation patients were separated from selection patients in a different setting. Its numerical effects cannot be transferred to these papers.
