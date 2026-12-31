# Which patients does the mortality figure describe?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FCLAIM_UPTAKE.md). Please use public evidence only.

Two separate paths lead from one [Cochrane review](https://doi.org/10.1002/14651858.CD007498.pub3). One leads to an ICU guideline with matching identifiers. The other leads to a pulmonary embolism article where the DOI and PMID resolve to different editions. The second article also has conflicting death counts in its own results. The citation discrepancy led us to the tables. It does not explain them.

## A guideline quotes the right number for a broader question

The [2024 critical care guideline](https://pmc.ncbi.nlm.nih.gov/articles/PMC11369928/) cites reference 118 in two sections on antibiotic de-escalation. One asks about community-acquired pneumonia (CAP) in intensive care (ICU). The authors give the pooled adjusted mortality OR of 0.83 and describe it in terms of discontinuation. They recommend using procalcitonin alongside clinical judgement for de-escalation after 5–7 days in ICU CAP (1A).

The [review, Tables 1 and 4](https://pure.rug.nl/ws/files/71631497/Schuetz_et_al_2017_Cochrane_Database_of_Systematic_Reviews.pdf) includes strategies for starting antibiotics, stopping them or both. Its overall statistic cannot isolate a discontinuation effect. Here are the 30-day death counts alongside group sizes and the reported adjusted effects. The group sizes include enrolled participants and may differ from outcome denominators.

| Population | Control deaths / group size | Guided deaths / group size | Adjusted OR (95% CI) |
|---|---:|---:|---|
| All | 336 / 3372 | 286 / 3336 | 0.83 (0.70–0.99) |
| ICU | 273 / 1233 | 229 / 1214 | 0.84 (0.69–1.02) |
| CAP | 206 / 1468 | 175 / 1442 | 0.82 (0.66–1.03) |

The intervals overlap. Differences in nominal significance do not demonstrate effect modification. The deeper problem is that the ICU and CAP rows are two projections of overlapping populations.

[Lean proof](Intersection.lean) counts deaths in the intersection. Given total deaths D, ICU deaths I and CAP deaths C, the sharp integer range is max(0, I + C − D) through min(I, C). This gives 143–206 control and 118–175 guided. Even stipulating 750 participants in the intersection per arm, all 3,712 pairs fit these six death counts and six group sizes. Take 160 control deaths and either 159 or 161 guided deaths. Both allocations satisfy the selected margins. The crude difference in deaths per enrolled person changes sign. No probabilities are assigned to allocations.

These are constructed witnesses for a specified summary. They need not preserve trial strata, adjusted coefficients, missingness, other diagnostic categories or eligibility after day five. They do not recover a causal effect. The guideline discusses other studies and outcomes. This establishes the information lost in moving from the pooled number to the decision, without establishing that changing this citation would change the recommendation. A direct estimate would need the relevant patient intersection, treatment decision time, comparison strategy and trial structure.

## One cohort, three death counts

The [pulmonary embolism study](https://www.mdpi.com/2077-0383/15/8/3141) uses reference 4 for a reduction in mortality with procalcitonin guidance. The DOI leads to the update that reports that result. The linked old edition does not establish statistical significance. The same reference is used for early pulmonary embolism mortality and risk scoring. Neither edition evaluates those questions.

Table 1 reports 439 survivors and 99 deaths. All 15 categorical breakdowns in Table 3 total 538. Thirteen agree with Table 1. The clot locations give 438 survivors and 100 deaths. Associated infections give 436 survivors and 102 deaths. Table 2 also puts the youngest age at 20 and the minimum PESI score at 7. Under the [original PESI, Table 7](https://doi.org/10.1093/eurheartj/ehz405) age in years is the starting score and all additions are nonnegative. The methods specify standard criteria.

Assume the total of 99 deaths and the infection row sizes of 242 and 296 are correct. Minimise the number of event labels changed from the printed 56 and 46 deaths. [Exactly four repairs](Repair.lean) are possible. The difference below is infected minus other, in percentage points. The two-sided Fisher test sums tables no more probable than the observed table conditional on margins.

| Deaths with infection | Deaths without | Difference | Fisher p |
|---:|---:|---:|---:|
| 53 | 46 | 6.36 | 0.0732 |
| 54 | 45 | 7.11 | 0.0438 |
| 55 | 44 | 7.86 | 0.0250 |
| 56 | 43 | 8.61 | 0.0136 |

The direction survives every minimum repair. The conventional 0.05 decision does not. This is our exploratory sensitivity test. Lean checks the direction and the analogous split for an uncorrected Pearson statistic. Python computes Fisher exactly and SciPy independently reproduced the values. These are not four equally likely reconstructions. A transcription error or inconsistent versions of an export could explain the discrepancy. We cannot infer the correct cells, an error in the fitted model or an effect on care.

The publisher HTML and archived XML agree on the counts. Gemini independently flagged the mortality and PESI inconsistencies from the supplied abstract and tables without seeing the arithmetic above. Two AI systems, no human adjudication. The Europe PMC core record and Crossref work record showed no linked correction on this check. This is a private case, outside the participant-duplication queue.

## Search and limits

[Replay](repair.py) verifies the 181 XML hashes in the edition ledger. We found 249 citation occurrences across 176 articles, including 57 occurrences across all 42 mismatched articles. Five other articles had no located passage. Windows up to 350 characters before the marker and 250 from the marker were screened for mortality, survival, death, fatality, died or lethal stems. There were 61 hits in 52 articles.

Gemini Neon labels use shuffled windows without routing labels. S marks explicit significance or numerical evidence of lower mortality (7), R reduction (25), N no increase or no demonstrated difference (4), X a different claim (5) and U unclear or inapplicable (20). These labels prioritise reading. They are not verified frequencies. A shared citation marker, truncated text or multiple uses of one source can mislead the screen. The guideline accounts for two S occurrences of one estimate. The embolism article accounts for the sole S among mismatched references. Both paths were checked against their full contexts.
