# Who went unscreened in the trials behind US depression guidance?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSCREENBRIDGE.md). Please use public evidence only.

**None of the eight studies that reproduce the US remission estimate had an unscreened comparison group.** Everyone in these studies went through screening. What differed was whether clinicians got the results and what support followed. That distinction matters to a practice deciding whether to introduce a questionnaire or improve care after a positive result.

## How two panels got different evidence

The [US recommendation](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/screening-depression-suicide-risk-adults) endorses adult depression screening. Its [2023 evidence summary](https://www.uspreventiveservicestaskforce.org/uspstf/document/final-evidence-summary/screening-depression-suicide-risk-adults) explicitly combines two questions. Four studies compared against an unscreened group (references 19, 25, 26 and 28). Thirteen screened both arms and varied disclosure or subsequent support.

[Canada's 2025 guideline](https://canadiantaskforce.ca/guidelines/published-guidelines/depression-in-adults-update/) recommends against routinely screening all adults with a questionnaire cut-off. Its [review](https://doi.org/10.1186/s13643-022-02022-2) sought to isolate screening with comparable access to subsequent care. It included Kronish, Mallen and Leung. The only overlap among **19 distinct trials** was [Leung's Hong Kong postpartum study](HK_POST.md). The US assessed perinatal populations explicitly. Canada also considered postpartum screening separately. The recommendations cover different populations and health systems.

Canada used 1,001 of [CODIACS](CODIACS.md)'s 1,500 participants, comparing screening and notification against usual care. It explicitly left out the 499 offered additional stepped care. The [US eligibility criteria](https://www.ncbi.nlm.nih.gov/books/NBK592801/table/appa.tab4/) exclude samples selected for coronary disease or a cardiovascular event. The US list therefore lacks the trial supplying Canada's most certain direct evidence. This follows from the criteria. We have no individual exclusion decision to attribute to the US reviewers.

## What carries the pooled results?

| US endpoint around six months | Prevalence or above threshold | Remission or below threshold |
|---|---:|---:|
| Reconstructed odds ratio (95% CI) | 0.60 (0.50–0.73) | 1.58 (1.23–2.02) |
| Participants | 10,244 | 2,302 |
| Trials with unscreened controls | 4/8 | 0/8 |
| Their participants | 5,272 | 0 |
| Their estimated statistical weight | 33.6% | 0% |
| Weight of Leung, the shared study | 10.3% | 0% |
| Trials coded CCT rather than RCT | 3/8 | 2/8 |
| Odds ratio after removing CCTs | 0.62 (0.50–0.75) | 1.47 (1.24–1.76) |

The [earlier reconstruction](../selection/SCREENMIX.md) supplies published rounded estimates. We used inverse log-odds variance weights at the fitted zero between-study variance and refitted each sensitivity analysis with REML and Knapp–Hartung intervals. Removing Leung gives prevalence OR 0.61 (0.49–0.76). Both favourable signals survive removing all CCT-coded studies. Neither exercise isolates which component caused the benefit. Weight measures precision in a pooled estimate, not the proportion of patients helped.

### How certain is the remission roster?

The [full report](https://www.ncbi.nlm.nih.gov/books/NBK592800/) gives population subtotals in Table 9 and study estimates in Figure 4. Among those 16 plotted rows, exactly one subset per population matches both the remission study count and analysed sample size.

| Population | Matching rows | Participants |
|---|---|---:|
| General | Bergus, Wells, Rost | 51 + 1,156 + 189 |
| Older | Callahan, Bijl | 136 + 123 |
| Postpartum | Morrell, Glavin | 418 + 144 |
| Pregnant | Wickberg | 85 |

These rows also reproduce the pooled estimate and interval. The inference assumes one unchanged Figure 4 row per included trial. Alternate endpoints or unpublished denominators could break that match. The report's population counts alone allow zero to three studies with unscreened controls for remission.

### A reporting error independent of that reconstruction

The recommendation describes both pools as eight randomised trials. Under the [report's own design codes](https://www.ncbi.nlm.nih.gov/books/NBK592800/table/ch3.tab8/), the only pregnancy study is a controlled clinical trial (CCT). Both pools require it. Prevalence also needs five postpartum studies and only four have RCT codes. Even without Figure 4, the tables require **at least two CCTs for prevalence and one for remission**. The design codes establish an internal inconsistency. Actual allocation requires checking each original report.

[Lean](ScreenBridge.lean) proves the count bounds given the table assumptions. [Python](screenbridge.py) checks the recommendation wording, extracts subgroup counts, enumerates possible rosters, and tests uniqueness within the pinned extraction. Design codes and trial identities are manually mapped. The calculations cannot establish why the panels voted differently or what either would recommend under the other's criteria.
