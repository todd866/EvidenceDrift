# How much of a postpartum depression comparison table depends on two trials?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRISKMATCH.md). Please use public evidence only.

**45 of 276 treatment comparisons involve a drug represented by just one trial that an earlier Cochrane review rated at high risk of attrition bias.** Two trials account for all 45. Both received low risk for missing outcomes in the later review.

We matched all 11 study entries in [Brown et al. (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8094614/) against the treatment studies in [Mishra et al. (2026), Tables 1 and 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13429777/#T2). Nine matched. Chibanda and Sharp had no match. We used primary publications and checked arms. Brown's Hantsoo 2013 entry cites the 2014 print paper.

| Trial | Brown PDF page | Attrition, 2021 | Missing outcomes, 2026 | Overall, 2026 |
|---|---:|---|---|---|
| [Appleby](https://pubmed.ncbi.nlm.nih.gov/9099116/) | 45 | Unclear | Low | Low |
| [Bloch](https://pubmed.ncbi.nlm.nih.gov/22401479/) | 48 | Low | Low | Some concerns |
| [Hantsoo](https://pubmed.ncbi.nlm.nih.gov/24173623/) | 51 | Unclear | Low | Low |
| [Kashani](https://pubmed.ncbi.nlm.nih.gov/27595298/) | 53 | High | Low | Low |
| [Milgrom](https://pubmed.ncbi.nlm.nih.gov/25586754/) | 55 | Unclear | Low | Low |
| [O’Hara](https://pubmed.ncbi.nlm.nih.gov/30447565/) | 57 | Unclear | Low | Low |
| [Wisner 2006](https://pubmed.ncbi.nlm.nih.gov/16855451/) | 62 | High | Low | Some concerns |
| [Wisner 2015](https://pubmed.ncbi.nlm.nih.gov/26061609/) | 64 | Unclear | Some concerns | High |
| [Yonkers](https://pubmed.ncbi.nlm.nih.gov/18363420/) | 66 | High | Low | Some concerns |

All three high and four of five unclear judgements correspond to low D3 ratings. The distinction between domain and overall matters. Two of the three retained concerns elsewhere. Brown assessed incomplete data across outcomes under the older Cochrane tool. Mishra used RoB 2 and reports one set of ratings per row. Different estimands, time points, handling of withdrawal and assumptions about missing scores can justify different answers. The two rubrics have no automatic conversion. This is one pair of reviews selected after [a separate prevention discrepancy](TRIALFLOW.md).

## What the ratings hide

* **Kashani.** Brown records 34 per arm randomised and 32 per arm analysed. In both arms two participants were excluded after depression worsened. Equal counts can hide outcome-dependent selection. They do not determine the direction of bias.
* **Wisner 2006.** Brown reports withdrawals of 23/55 on sertraline and 13/54 on nortriptyline over eight weeks, a difference of 17.7 percentage points. Treatment withdrawal and missing symptom measurements are distinct. The audit needs to know who was followed after stopping.
* **Yonkers.** Only 31 of 70 completed treatment. [The primary report](https://pmc.ncbi.nlm.nih.gov/articles/PMC3073141/) describes an eight-week trial. Mishra Table 1 lists six weeks and acknowledges attrition. The table alone cannot establish which visit entered the model. Even the [earlier Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10589908/) reports that its pooled remission finding survived two common dropout assumptions. High attrition alone does not overturn the result.

## Removing the three high-risk studies as a stress test

In the treatment arm descriptions, dropping Yonkers removes the only paroxetine arm. Dropping Wisner 2006 removes the only nortriptyline arm. Dropping Kashani removes the direct saffron versus fluoxetine comparison, but both drugs retain a placebo trial. This difference matters for deciding where a fresh extraction would be valuable.

[Table 3B](https://pmc.ncbi.nlm.nih.gov/articles/PMC13429777/#d69e7359) prints 24 interventions and 276 unordered comparisons. Each of the two lost drugs appears in 23, with their mutual comparison counted twice. That leaves **23 + 23 − 1 = 45 (16.3%)**. These contrasts would lose their drug-specific trial support under this exclusion rule. They are dependent estimates. No refit was performed and no treatment effect, rank reversal or change in guidance follows from the count.

## Audit trail

[Checker](riskmatch.py) validates the 11 study headings and ratings in layout-preserving text from the [White Rose PDF](https://eprints.whiterose.ac.uk/171272/1/Brown_et_al_2021_Cochrane_Database_of_Systematic_Reviews.pdf), SHA-256 `cbe9f9e6b338a7023c61e398bde65a479b4c345e0cfedc918ef90d875bf2352c`. The manual PMID crosswalk links these to the [same PMC XML snapshot as the interval audit](BAYESFLAGS.md). The checker joins both tables by reference, counts named treatment arms and checks the upper triangle. It does not adjudicate the reviewers' unpublished reasoning.
