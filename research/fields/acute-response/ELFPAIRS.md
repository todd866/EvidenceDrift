# Can identical ROC curves hide opposite results within a hospital?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FELFPAIRS.md). Please use public evidence only.

**Yes. Two synthetic rankings on the ovarian cohort give the same ROC curve in every fold. Within the same centre and tissue type, one orders 38 of 147 pairs correctly and the other orders 145.** Their mean AUC and standard error both round to the .761 ± .018 reported for ovarian platinum response in [ELF, Figure 4A](https://pmc.ncbi.nlm.nih.gov/articles/PMC13564370/).

The two rankings share their curves with each other. Only the two summary numbers are matched to the paper. We do not have ELF's actual ovarian folds or scores. These examples establish what the published summary cannot determine.

## What stays fixed?

The [archive audit](ELFTISSUE.md) matches 158 people across the [TCIA collection](https://doi.org/10.7937/6RDA-P940) and the original clinical workbook. We use the first response-stratified five-fold partition from that audit. Each cell combines collection centre and tissue category (primary, metastatic or both). Both rankings use the same patient counts by cell and response within each fold.

Imagine swapping scores between two refractory patients at different hospitals. The same number of refractory patients clears every cutoff. But the higher score now competes against a different set of sensitive patients when we restrict comparisons to the same setting. Repeating this exchange can reverse the conclusion.

| Fold | All concordant / eligible | Matched pairs | Correct in A | Correct in B |
|---|---:|---:|---:|---:|
| 1 | 189/266 | 30 | 5 | 30 |
| 2 | 185/252 | 29 | 8 | 27 |
| 3 | 178/234 | 21 | 1 | 21 |
| 4 | 185/234 | 31 | 9 | 31 |
| 5 | 189/234 | 36 | 15 | 36 |
| Total matched | | 147 | 38 | 145 |

The unweighted mean of the five overall AUCs is .760726 and its sample standard deviation divided by √5 is .017784. Pooling only matched pairs within folds gives .259 versus .986. The direction relative to .5 reverses in every fold. Pairs share patients. These fractions are descriptive and the examples are deliberately extreme, with no claim of optimality or likelihood.

## What was verified?

For each fold we chose how many sensitive observations each refractory score beats. We searched over those counts and cell orderings, using linear assignment to minimise or maximise correct matched comparisons. The search used outcomes. This is a mathematical construction and cannot be used to predict a new patient's response.

[Lean 4.37.1 with Std](ElfPairs.lean) checks each finite example by kernel reduction. Sensitive scores are odd numbers in increasing order. A refractory slot k has score 2k and beats exactly k sensitive observations. The two assignments preserve the cell multiset and share all scores by outcome, so the true and false positive counts agree at every threshold. Lean checks slot bounds, sums, pair denominators and both matched counts.

The [Python checker](elfpairs.py) reads the same examples, verifies cell counts against the source cohort, recomputes comparisons directly and checks rounding. The examples contain synthetic positions and fold-local group numbers only.

To resolve the question for the fitted model, report concordant and eligible pairs per fold within each centre and tissue category. Those counts can be calculated at source without publishing any patient scores. They test within-setting discrimination. Transport to an unseen hospital remains a separate question.
