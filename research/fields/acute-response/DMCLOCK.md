# Did the prostate cancer survival advantage last beyond five years?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDMCLOCK.md). Please use public evidence only.

**The ordering of the published estimates reverses.** In the high-risk subgroup of [Kollmeier et al.](https://doi.org/10.1016/j.ijrobp.2009.12.006), statin users were 3.2 percentage points ahead at five years and 6.1 points behind at eight years for distant metastasis-free survival (DMFS). Rounding cannot explain that change. Sampling variation, censoring and differences in the patient groups remain possible explanations.

## Follow the same cohort through time

The [primary Results, pages 714–715, Distant metastasis-free survival](https://www.academia.edu/10622811/Improved_Biochemical_Outcomes_With_Statin_Use_in_Patients_With_High_Risk_Localized_Prostate_Cancer_Treated_With_Radiotherapy) give these Kaplan–Meier estimates. Each pair lists statin users first. High-risk patients are a subset of the full cohort.

| Population | Five years | Eight years | Eight-year estimate divided by five-year estimate |
|---|---|---|---|
| All risk groups | 96% vs 94% | 89% vs 90% | 92.71% vs 95.74% |
| High risk | 88.4% vs 85.2% | 71.7% vs 77.8% | 81.11% vs 91.31% |

The ratios describe the part of each estimated survival curve between years five and eight. The patients still at risk can differ between groups. These ratios do not estimate the effect of starting or stopping a statin at year five. The [primary study](https://pubmed.ncbi.nlm.nih.gov/20452139/) reports an overall log-rank p of 0.51 for DMFS. A crossing of point estimates does not establish a statistically significant change in treatment effect.

[Lean 4.37.1](DmClock.lean) checks arbitrary rational values within half a unit of the last displayed decimal in the high-risk row. The statin estimate must be higher at five years and lower at eight. The late conditional difference must favour the comparison group by more than 9.9 percentage points. These are bounds on rounding alone. They do not propagate sampling uncertainty.

## What entered the review?

[Shokr et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12570484/#Tab3) report a significant pooled DMFS odds ratio. Their Methods prioritise the available horizon closest to five years. There is a sound reason to preselect a common horizon. The problem for reuse is what is left of the trajectory and its uncertainty once it becomes four counts.

| Review row | Statin | Comparison | Reconstructed weight |
|---|---:|---:|---:|
| Kollmeier | 367/382 | 1,221/1,299 | 66.6% |
| [Cuaron](https://pubmed.ncbi.nlm.nih.gov/25500364/) | 265/273 | 452/481 | 33.4% |

The two cohorts share an institution and overlapping calendar years. The first studied conformal radiotherapy during 1995–2007. The second studied brachytherapy with or without supplemental external radiation during 1998–2010. We found no basis to count them as duplicates. Patient overlap cannot be resolved from the aggregate reports.

Inverse-variance DerSimonian–Laird pooling reproduces **1.732 (95% CI 1.092–2.746)**. Multiplying the first study's printed five-year rates by its original arm sizes and rounding gives exactly 367 and 1,221. That match does not establish how the authors obtained the counts. The primary paper reports 133 distant recurrences across follow-up. Complementing the review counts gives 93, which cannot represent all recurrences over that longer period.

## How much can the printed rates support?

The [checker](dmclock.py) holds Cuaron fixed and enumerates integer fractions rounding to 96% and 94% at the original group sizes. There are four possible numerators in the first arm and thirteen in the second. In eight of the 52 combinations the reconstructed pooled interval includes one. For example, 365 and 1,227 give 1.503 (0.926–2.439). The combinations are not equally probable draws. This is a precision check on a hypothetical conversion to counts.

Replacing only the first row with corresponding fractions for the eight-year rates makes all 39 such intervals include one. This deliberately changes one horizon. It is **not** a pooled eight-year result. The Cuaron abstract reports eight-year DMFS by clinical risk, which does not identify the two statin-specific estimates at that horizon.

Censoring means a Kaplan–Meier percentage need not equal any integer fraction with the original denominator. Its uncertainty depends on when events and withdrawals occurred. A defensible time-specific synthesis needs comparable horizons, numbers at risk and survival estimates with their sampling errors. Until those are available, the reproducible result is the review's arithmetic and the primary cohort's change of ordering. Neither establishes that statins prevent distant metastases.

The same review's [progression-free survival result](PFSMIX.md) depends on a different cohort and endpoint.
