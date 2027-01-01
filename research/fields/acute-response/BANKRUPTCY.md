# How precise can an association based on 120 bankruptcy records be?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBANKRUPTCY.md). Please use public evidence only.

[Financial Stressors and Suicide, Table 2](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2852122) reports an odds ratio of 1.1 with a 95% interval of 1.0–1.3 for bankruptcy in both the bivariable and adjusted models. Under ordinary unweighted conditional logistic regression for the displayed yes/no indicator, **even the widest interval consistent with rounding requires over four times the available information**.

## Check the counts first

| Bankruptcy recorded | Cases | Controls | Bivariable OR (95% CI) |
|---|---:|---:|---|
| VA health care use, Table 3 | 12 | 34 | 0.9 (0.5–1.7) |
| No VA health care use, Table 4 | 30 | 44 | 1.7 (1.1–2.7) |
| All, Table 2 | 42 | 78 | 1.1 (1.0–1.3) |

The two subgroups sum correctly. The [methods and tables](https://pmc.ncbi.nlm.nih.gov/articles/PMC13409012/) identify missing financial records as excluded from the respective models. The binary rows in Tables 2–4 cover five exposures and 35 model estimates. Only the two pooled bankruptcy entries fail the conservative bound below. They share a row and may have a common explanation. A pass only means this test did not rule out the interval.

## Why a multi-case stratum still has a limit

Unlike the [pregnancy ECT example](APGARINFO.md), this study samples multiple cases and controls within strata. The one-exposed-per-set argument cannot simply be reused.

For a fixed case count in a stratum, conditional logistic regression assigns each possible case subset probability proportional to the product of its members' positive odds weights. The information for a binary exposure coefficient is the variance of the number of exposed cases, summed across independent strata.

Two distinct individuals' case indicators have nonpositive covariance. To check this, remove the two weights and let e[j] be the elementary symmetric sum of order j of the rest, with zeros outside the valid range. For m cases, the cross-product difference of the four joint probabilities has the sign of

    e[m−2] e[m] − e[m−1]² ≤ 0.

The inequality follows by log concavity. Starting from the sequence (1), each new weight w replaces e[j] by e[j] + w e[j−1]. Expanding the new log-concavity difference gives two old nonnegative differences plus a cross term w(e[j]e[j−1] − e[j−2]e[j+1]), nonnegative by decreasing adjacent ratios. Positive weights leave no internal gaps.

Each exposed person's indicator contributes at most 1/4 variance. Thus 120 exposed observations give at most **30** information units. Fitting nuisance coefficients cannot increase efficient information above that diagonal entry. At an interior unpenalised fit the exposed probabilities also sum to 42 by the score equation. Cauchy–Schwarz then tightens the bound to 42 × 78 / 120 = 27.3.

For a conventional model-based log-Wald interval, even outward rounding to 0.95 and 1.35 requires at least (3.92 / log(1.35/0.95))² ≈ **124.44**. [The checker](bankruptcy.py) verifies the conservative contradiction with rational inequalities and checks the five subgroup count splits. The covariance argument above is a mathematical derivation, not a Lean-verified generalisation.

This check assumes the reported interval describes a unit contrast in that binary indicator, with each record used once and ordinary likelihood-based Wald uncertainty. Different coding, weights, repeated records, another variance estimator or a table transcription error require different checks. The model output and variable definition would resolve the discrepancy. It does not establish a corrected effect or invalidate the study's other financial associations.

## Search coverage and false leads

Europe PMC returned 168 records on 1 January 2027 for

    (TITLE_ABS:depression OR TITLE_ABS:antidepressant OR TITLE_ABS:antipsychotic OR TITLE_ABS:psychiatric) AND BODY:"conditional logistic regression" AND BODY:"matched" AND OPEN_ACCESS:y AND FIRST_PDATE:[2023-01-01 TO 2026-12-31]

Two records lacked PMC identifiers. The fixed 166 XML accessions are in the checker. Its optional screen looks for two adjacent counts before an odds ratio and interval. It found 573 candidate cells in 44 tables in 25 papers. The tighter score bound flagged 22 cells in eight papers for inspection. These are **parser flags**, not a prevalence estimate. For example, [Table 3 in a childhood adversity study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11363076/#tab03) puts multiple control columns together, and [an eating disorders study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11802485/) explicitly uses sample weights. The focal audit separately verifies exposure labels, checks all model columns and uses the weaker quarter bound. Unresolved screen hits remain unclassified.

The focal XML SHA-256 is `68649c7ff0af6ae55d39d5aee4a927d9030f76eb845cf2d4f8b17570ae549b72`. [Journal DOI](https://doi.org/10.1001/jamanetworkopen.2026.20981).
