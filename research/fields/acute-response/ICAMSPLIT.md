# Why a random marker can give p below 0.001 in a breast cancer survival plot

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FICAMSPLIT.md). Please use public evidence only.

Replace the ICAM1 expression labels with random high and low labels, keeping breast cancer subtype fixed. **All 2,000 replacements still gave p below 0.001** in a reconstruction of [Figure 3D](https://pmc-oa-opendata.s3.amazonaws.com/PMC9633300.1/CAS-113-3751-g008.jpg) from a [2022 Cancer Science paper](https://doi.org/10.1111/cas.15532). The figure compares four survival curves. A difference between tumour subtypes alone guarantees a small global p-value here.

The paper interprets higher ICAM1 expression as associated with worse survival. The plotted test cannot isolate that association. This matters independently of the experimental evidence about ICAM1 biology.

## Which question does the test answer?

| Comparison in the reconstruction | Two-sided or omnibus log-rank p |
|---|---:|
| Triple-negative versus remaining cases, ignoring the gene | 0.0000134 |
| Four groups defined jointly by subtype and ICAM1 | 0.0001043 |
| ICAM1 high versus low in triple-negative cases | 0.371 |
| ICAM1 high versus low in remaining cases | 0.476 |
| ICAM1 high versus low, stratifying by subtype | 0.253 |

The last test combines within-subtype scores and variances. It can miss effects that run in opposite directions. The within-subtype results do not rule out a clinically important effect, and we did not test treatment interactions.

## Reconstructing the plot

The caption calls the outcome overall survival. [GSE25055](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE25055) provides distant relapse-free survival. The [original study](https://jamanetwork.com/journals/jama/fullarticle/899864) counts distant metastasis or death. A person can experience the first event and remain alive.

We used all 310 records and 66 composite events. We classified 114 with all three immunohistochemistry fields negative as triple-negative. The remaining 196 include indeterminate and missing receptor results. We averaged the three [GPL96](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL96) ICAM1 probes on the deposited scale and assigned the highest 54 and 96 scores within the respective strata to the high groups, matching the printed sizes.

This recovers all 20 risk-table entries at 0, 2, 4, 6 and 8 years, including **12 of 12 interior entries**. Baseline was imposed and all final counts are zero. It also recovers the displayed p = 0.0001 after rounding. The individual probes recover 2, 2 and 6 interior entries. This was an exploratory search for a matching analysis. It does not identify the original code or establish a mortality effect.

The [checker](icamsplit.py) reads the [GEO matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE25nnn/GSE25055/matrix/GSE25055_series_matrix.txt.gz), checks its hash and verifies the binary comparisons against SciPy. Across the three individual probes and their mean, using the figure sizes, equal halves or the later paper's sizes, all 12 stratified p-values exceeded 0.25.

## Why the result survives replacing the marker

Under the usual unweighted log-rank test, combining groups adds their observed-minus-expected event scores at each event time. Write z for the four scores and V for their covariance under the null. The subtype contrast c selects both triple-negative groups. The subtype statistic is (cᵀz)² / (cᵀVc). The omnibus statistic Q = zᵀV⁺z is at least that large.

For a positive semidefinite V with z in its range, take x satisfying Vx = z. Then Q = xᵀVx. Applying nonnegativity to a x − b c gives the [Lean inequality](IcamSplit.lean) with U = cᵀz and D = cᵀVc. Lean 4.37.1 checks the rational algebra from this quadratic premise. The construction of V, risk-set aggregation, range condition and chi-square calibration are outside the proof.

With the same records and event times, Q is therefore at least 18.95188. Even using three degrees of freedom, the asymptotic p-value is at most **0.000280** for any such refinement. This bound applies to the specified reconstruction. A different endpoint, patient set or test can change it.

In 2,000 seeded random splits preserving both subtype-specific group sizes, 824 gave an omnibus p as small as the reconstructed one or smaller. The stratified test fell below 0.05 in 104 splits. The omnibus null genuinely includes subtype equality. Its rejection is expected. The error is attributing that rejection to the gene.

## How often does this cohort reappear?

[Another paper's Figure 1H](https://pmc-oa-opendata.s3.amazonaws.com/PMC12130730.1/t1.jpg) uses the same accession and marker, again describing [overall survival](https://doi.org/10.3724/abbs.2024237). Its split differs and we did not reproduce its p-value. It adds no independent cohort for this comparison.

The [frozen PMC screen](cohortscan.py) records the 1 January 2027 search for `(GSE25055 OR GSE25065) AND 2011:2026[dp]`. Of 217 indexed hits, 200 were open access. We checked their archived XML. In 185, a paragraph or table row contained an accession. Of these, 114 also contained OS or overall survival somewhere in those blocks across the article and 46 had both in the same block. The screen uses literal spellings and can miss variants or combine adjacent panels. We used archive version 1 except version 2 for PMC10769187.

**46 is a review queue.** For example, [PMC6082578](https://pmc.ncbi.nlm.nih.gov/articles/PMC6082578/) assigns overall survival to a different cohort and relapse-free survival to GSE25055 in one sentence. [A separate nine-gene paper](RELAPSECLOCK.md) reproduces two cohorts' relapse counts under death labels. Neither the screen nor these selected cases estimate the prevalence of errors.
