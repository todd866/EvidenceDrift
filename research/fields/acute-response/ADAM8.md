# Which way does the liver cancer association run?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FADAM8.md). Please use public evidence only.

A [15 December 2026 retraction](https://doi.org/10.3389/pore.2026.1612664) raised image concerns in Figures 4A and 5. A separate problem is visible without looking at any image. [Zhang et al.](https://por.hu/2013/19/1/0079/0079a.pdf#page=5) describe a positive association between high ADAM8 expression and elevated serum alpha-fetoprotein (AFP). Their Table 1 gives the following counts.

| AFP (ng/mL) | Low ADAM8 | High ADAM8 | High share |
|---|---:|---:|---:|
| ≤400 | 3 | 14 | 82.4% |
| >400 | 42 | 46 | 52.3% |

At the printed cut point, the high-expression share **falls by 30.1 percentage points** as AFP rises. Both row totals agree with the labels. An association test can detect a difference while losing the clinically relevant sign. The counts cannot settle which direction is biologically correct. Swapped labels or transcription errors could account for this.

## What survives a check of the rest of the table?

All ten binary splits sum to 105, including 45 low and 60 high. **Eight of ten** disagree with their printed subgroup sizes. For example the methods and labels give 55 men and 50 women, while the cells give 48 and 57. The stage labels give 32 and 73, the cells 40 and 65. Only grade and AFP reconcile. Recomputing ordinary uncorrected Pearson chi-square tests from the cells preserves **all ten** published decisions at 0.05 despite different p-values.

Table 2 has **9 of 18** hazard ratio entries where the 95% interval and p-value disagree about exclusion of 1 under matched two-sided inference at 5%. For example, adjusted stage has CI 0.723–1.812 and p=0.012. Different test procedures can disagree. Neither ADAM8 row trips this check. These diagnostics cannot reconstruct a patient-level survival model.

[Checker](adam8.py) reads the archived PDF, checks its SHA-256 and extracts the two tables with Poppler. The denominator counts entries, including unadjusted and adjusted estimates from the same sample.

## Where did the sign go next?

A [2023 paper in Cancers](https://pmc.ncbi.nlm.nih.gov/articles/PMC10297143/) links elevated ADAM8 to increased AFP in its discussion of liver cancer, citing references 28 and 29 together. This predates the retraction. Reference 28 contains the reversal above. [Reference 29](https://pubmed.ncbi.nlm.nih.gov/22878099/) also reports 105 cases, the same first-author institution, five shared author names and the same six associations in the same order. Its abstract gives 54.3% high expression versus 57.1% in reference 28. Recruitment dates and patient overlap require reconciliation before treating these as independent replications. Joint citation alone establishes neither statistical double counting nor which source supplied the direction.

The evidence graph needs separate entries for a test of association, its direction at a specified threshold, the identity of the cohort and the later sentence. Removing a retracted citation alone would leave the sentence in place. No change in a guideline or patient outcome has been demonstrated.
