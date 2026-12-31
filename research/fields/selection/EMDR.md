# Did the adolescents improve after treatment?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FEMDR.md). Please use public evidence only.

The [group EMDR paper](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2025.1691529/full) surfaced in the [citation screen](BIB25.md). The following checks stand independently of how the references were produced. Checked against publisher HTML and PMC12812551 version 1.

## What an abstract extractor would record

The abstract reports significant reductions in PTSD, anxiety and depression. The limitations explicitly state that post-intervention outcomes are absent. Table 4 compares groups without identifying a pre/post change. Some passages describe participation and experiences after intervention. The report therefore leaves the timing unresolved. If the stated limitations are accurate, any observed baseline can be followed by improvement, stability or deterioration without changing any baseline entry. A between-group contrast could address efficacy under an appropriate allocation and timing design. The labels alone establish neither.

Keep the paper in a review's screening log with outcome timing unresolved. Withhold any change estimate pending clarification of the allocation, assessment dates, group counts and actual outcomes by arm. This is missing information about efficacy. Coding a zero treatment effect would also introduce information the paper cannot supply.

## How many participants?

* The abstract and sampling section specify 120 participants aged 13–14. Table 2 labels groups of 62 and 58 but gives a caption total of 200. Female and male counts add to 100 in each group. Both mean ages are 15.5.
* Table 6 labels 62 observations. With three predictors and an intercept, ordinary full-rank regression gives 58 residual degrees of freedom. The printed F(3,116) instead fits 120 observations. Indeed 3 × 38.7 / (116 + 3 × 38.7) ≈ .5002, so the F statistic and R² agree for that larger sample.

## Could Tables 5 and 6 describe the same fit?

With identical complete cases, variables and ordinary least squares with intercept, standardize X and y. Residual orthogonality gives fitted sum of squares equal to fitted values dotted with y. Dividing by the total sum of squares yields R² = βᵀr, where r contains correlations with resilience.

| Predictor | Table 5 r | Table 6 standardized β |
|---|---:|---:|
| Total PTSD | −.64 | −.46 |
| Anxiety | −.57 | −.29 |
| Depression | −.59 | −.21 |

The printed dot product is .5836. Allowing ±.005 on every entry, the minimum is .455 × .635 + .285 × .565 + .205 × .585 = .569875. The largest value allowed by R² = .50 is .505. [Lean](Real.lean) checks incompatibility for any common rational refinement of the rounding grid in EmDr.incompatibleFit and checks the degrees of freedom in EmDr.dfMismatch. The regression identity is a premise. The proof does not certify data extraction or which sample the authors used.

Different samples, pairwise missingness, different scoring or a transcription error could explain the discrepancy. Rerunning Table 6 on all 120 would explain its degrees of freedom and remove the basis for using Table 5 to check that fit. It would leave the outcome timing question open.

## Forward audit on 2026-12-30

Europe PMC [41561982](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/41561982/citations?format=json) returned zero citing papers. [41568282](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/41568282/citations?format=json), the stroke CBT paper, returned [one](https://doi.org/10.3389/fneur.2026.1791414). The Discussion cites it alongside another source (62–63) for a general psychosocial interpretation of stroke recovery. No treatment estimate was pooled there. Index coverage and lag preclude ruling out downstream use elsewhere.
