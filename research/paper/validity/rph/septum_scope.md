# Which patients had the babies?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fseptum_scope.md). Please use public evidence only.

[WHO chapter 8](https://www.ncbi.nlm.nih.gov/sites/books/NBK620427/) conditionally advises against uterine septum resection for infertility without recurrent pregnancy loss. WHO discusses the mixed populations explicitly. [ASRM 2024](https://www.asrm.org/practice-guidance/practice-committee-documents/evidence-based-diagnosis-and-treatment-for-uterine-septum-a-guideline-2024/) allows offering surgery after counselling in infertility. Their populations overlap and their defaults differ. Both consider evidence beyond this trial. The [2025 Cochrane review](https://www.cochrane.org/evidence/CD008576_does-septum-resection-improve-chance-live-birth-women-childbearing-age-septate-uterus) found just one eligible randomised trial and flagged its size.

[Rikken et al., Tables I and III](https://pmc.ncbi.nlm.nih.gov/articles/PMC8058590/) report live births in 12/39 assigned surgery and 14/40 assigned expectant management. The difference is −4.23 percentage points. Only 15 and 13 respectively had the subfertility inclusion marker (at least 12 months trying). Trial eligibility broadened during recruitment. Indications can overlap, and the loss indicator does not distinguish recurrence. The authors explicitly acknowledge inadequate power for differential effects.

## Two missing cells

Hold the reported arm sizes, birth counts and subfertility counts fixed. Change which women had the births. Each row is hypothetical.

| Surgery, subfertility | Control, subfertility | Surgery, remainder | Control, remainder | Subfertility difference |
|---|---|---|---|---|
| 4/15 | 4/13 | 8/24 | 10/27 | −4.10 pp |
| 5/15 | 4/13 | 7/24 | 10/27 | +2.56 pp |
| 7/15 | 6/13 | 5/24 | 8/27 | +0.51 pp |

The first two rows exchange one birth and one nonbirth between strata within surgery. The third minimises the observed interaction among all strictly positive subgroup differences. There the remainder differs by −8.80 pp. A sign reversal therefore requires **at least 9.31 pp** separation between the two observed risk differences. Sampling noise alone could produce such separation.

For group size k among n with e events, the subgroup count ranges from max(0,e+k−n) to min(k,e). The 182 integer pairs span −100 to +80 pp under these margins alone. They carry no probability weights. These are logical bounds on a sample contrast, neither a confidence interval nor a range of plausible causal effects. The actual WHO subgroup cannot be isolated from these fields.

[Lean](SeptumScope.lean) verifies the cell criterion, the two opposite examples and the lower bound by clearing denominators. [Python](septum_scope.py) reads the pinned trial, enumerates pairs and [tests](test_septum_scope.py) attainment. The proof assumes the supplied counts. It cannot validate the clinical mapping.

## Collection rule

For the marker alone, publish the two missing event counts. For WHO's question, record eligibility under the guideline definition at baseline, including recurrence history, then report eligible totals, live births and missing outcomes by assigned arm. Preserve eligibility version and follow-up window. This resolves the missing cross-tabulation. Small numbers and transport to another clinic remain separate problems.

[When observation was surgery](comparator.md) traces the same trial into a review with an active comparator classified as expectant management.
