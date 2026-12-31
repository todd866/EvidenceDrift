# Can missing records explain the regression?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fdeletion.md). Please use public evidence only.

A [trauma ICU readmission study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11617833/) reports 212 readmissions among 5,529 patients. It says significant univariable differences informed the multivariable analysis. That makes the unadjusted comparisons relevant to model selection.

For vasopressor use, Table 3 gives 180 exposed readmissions and 2,449 exposed non-readmissions. Taking the headings literally gives an odds ratio of (180 × 2868)/(32 × 2449) = **6.587**. Table 4 labels **1.612 (1.160–2.241)** unadjusted. A changed analysis population is one possible explanation worth testing.

## A bound that survives dropping records

Several percentages suggest another denominator. For example, 180 at 80.4% requires 224 cases when rounded to one decimal. The same denominator fits 77 at 34.4% and 52 at 23.2%. Other entries, including 79 at 37.3%, fit 212. The alternative split 224/5,305 is a sensitivity check. Its provenance is unknown.

For ordinary unweighted binary logistic regression with intercept and one binary predictor, conventional log-odds variance is the sum of the reciprocals of the four positive cells. Deletion cannot lower it. Even ignoring both non-readmission cells, at most 180 exposed and 44 unexposed readmissions give a floor of 1/180 + 1/44 = 0.0282828. Under a symmetric log-Wald 95% interval, taking the widest printed limits consistent with rounding gives at most [log(2.2415/1.1595)/(2 × 1.95996398)]² ≈ 0.0282762. Including the other two cells raises the floor to 0.0290413 under the alternative split and 0.0375626 under the printed split.

**Deleting incomplete records alone cannot reproduce this interval under either split.** [Lean](Deletion.lean) proves the integer inequality for every retained positive case pair. [Python](uir.py) calculates the outward bound and separately searches the four cells. This result depends on the interval method and exposure coding. Other explanations include different source counts, covariate adjustment, weighting, another variance estimator or a column label error. The paper does not specify enough to choose among them.

## Which comparisons change?

All eight binary predictors with matched event counts and unadjusted estimates in Tables 1, 3 and 4 were checked. Sex is printed as percentages without paired counts. The reanalysis assumes every other patient is unexposed and uses a two-sided log-Wald test. The five rows above the line of p = 0.05 in the published unadjusted column all fall below 0.001 in that reconstruction.

| Predictor | Reconstructed OR | Printed OR | Printed p | Minimum deletions to match OR and CI |
|---|---:|---:|---:|---:|
| Admission SBP below 90 | 1.948 | 1.286 | .165 | 98 |
| Massive transfusion protocol | 2.414 | 1.543 | .111 | 1,633 |
| Hypertension | 1.955 | 1.084 | .636 | 550 |
| Diabetes | 2.085 | 1.196 | .336 | 1,239 |
| Cerebrovascular disease | 2.399 | 1.662 | .062 | 1,789 |
| Cervical spine operation | 7.956 | 6.315 | <.001 | 1,467 |
| Vasopressor use | 6.587 | 1.612 | .004 | Impossible |
| Renal replacement | 5.221 | 3.927 | <.001 | 1,631 |

Minimum deletions are separate per row, with the printed split, z = 1.96 and three-decimal rounding. They allow arbitrary selective deletion. They do not identify actual omissions or establish one common subset. Adjusted estimates cannot be reconstructed from these margins. Obtain the analytic cohort count, event definition, model formula, per-predictor missingness, variance method and unrounded output before inferring a change to discharge decisions.

## How the case surfaced

The [screen](cap_screen.py) replays a frozen, purposively assembled 116-paper collection. Gemini's table review independently highlighted the mismatch in this paper. This is a retrospective check with shared sources and prior knowledge of the candidate. It cannot estimate sensitivity or prevalence.

The parser requires a direct n heading, aligned cells and at least three distinct positive counts agreeing with the stated denominator. Only 39 papers qualified. For 1,804 count-like entries, 1,609 fit the header, 119 could fit a smaller denominator, 26 fit with a full last-place allowance, and 50 needed inspection. Of those, 29 fit after allowing a trailing decimal zero to be formatting, six were other statistics, two referred to whole-cohort shares and two were compatible with row shares. These are conservative exclusions.

Eleven cells in seven papers remained for review, identified below by XML table order. Each is inconsistent with a simple unweighted column percentage even allowing smaller denominators and one last-place unit. Row eligibility, table rendering and unreported conventions still need source-level checks.

| PMC ID | Table | Candidate entries |
|---|---:|---|
| 10274512 | 2 | Care home, 28 (2.3) |
| 10971025 | 4 | Death within 48 h, 24 (10.0) |
| 11617833 | 3 | Vasopressor use, 180 (80.4) and renal replacement, 20 (8.9) |
| 11656868 | 1 | On-call anaesthesiologist, 17 (48.9) |
| 13588819 | 2, 5 | AC, transverse, care-dependent at home, other hospital |
| 13849478 | 1 | Admission AKI, 1 (1.8) |
| 6351116 | 1 | Mitts ordered, 8 (18.4) |
