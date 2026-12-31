# Can the admission model and its reported sample be reconstructed?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLIDZ_MODEL.md). Please use public evidence only.

The [publisher PDF text](https://psychiatryonline.org/doi/pdf/10.1176/ajp.155.9.1254?download=true#page=4) and [another transcription](https://www.academia.edu/85072874/Factual_Sources_of_Psychiatric_Patients_Perceptions_of_Coercion_in_the_Hospital_Admission_Process) agree on the key Table 1 race percentages and Table 3 entries. These may share a source. Original page images and statistical output remain outstanding.

## Which patient characteristics can be recovered?

Table 1 divides the 171 adjudicated admissions into 117 in Pennsylvania and 54 in Virginia. [Python](lidz_model.py) enumerates every possible nonempty denominator up to each site size and every integer numerator, pooling observed counts across sites. Missingness may differ arbitrarily between sites and variables. Each row is tested separately. Entries below are the largest feasible combined denominators.

| Table 1 subgroup | PA % | VA % | Combined % | Direct rounding | Allow ±0.1 percentage point |
|---|---:|---:|---:|---:|---:|
| White race |37.6|70.8|52.6|none|none|
| Female |49.6|62.9|53.8|none|171|
| Lower or working class |82.0|65.9|70.9|none|none|
| Involuntary |35.9|27.8|33.3|171|171|
| Schizophrenia |17.9|21.2|18.9|169|169|
| Affective disorders |61.5|23.1|49.7|169|169|
| Comorbid substance abuse |67.9|26.0|43.4|none|none|

The race percentages repeat the full cohort row even though Pennsylvania's share rises from 237/433 to 117/171. With complete observations the printed subgroup site percentages imply about 48.1% combined. Even permitting arbitrary missing counts fails under ordinary pooling. A misplaced row, weights, adjusted percentages or transcription could change the interpretation. The legal-status row reproduces 42 and 15, also the site counts in the [force reconstruction](LIDZ_PRESSURE.md). Equal counts cannot establish identical people.

## Does Table 3 fit ordinary least squares?

The authors describe least squares. Suppose an intercept, same-sample standardisation, ordinary model-based standard errors and residual degrees of freedom d. For a predictor with standardised coefficient b, regress it on the remaining predictors to get auxiliary fit A. The usual coefficient variance formula gives

    t²(1 − R²) = d b²(1 − A) ≤ d b².

Residualising the predictor cannot add variation. Use R² up to .4335 and increase each absolute beta by .0005. Compare with the smallest absolute t consistent with rounding. [Lean](LidzModel.lean) checks the resulting integer inequality for the race row, conditional on the variance bound.

| Predictor | Printed beta | Printed t | Maximum absolute t at d=157 | Two-sided p from printed t |
|---|---:|---:|---:|---:|
| Force |−.402|−5.59|6.701|9.82 × 10⁻⁸|
| Negative symbolic pressures |−.294|−4.07|4.903|.0000743|
| Race |.188|3.19|3.1381|.001718|
| Positive symbolic pressures |−.013|−.21|.225|.834|

Only the race row violates the bound. It requires at least 162 residual degrees of freedom even with favourable rounding. Reading .433 as adjusted R² with four slopes replaces d by 161 in the bound and still fails. A different standardisation sample, nonstandard errors or a misprinted df warrant checking. Four slopes with an intercept and 157 residual df imply 162 observations, compared with the 171 selected cases. Missing cases could explain that difference alone.

Separately, Table 3 marks the first three rows at p < .0001. The printed race statistic fails that threshold even if the beta is ignored. Its nominal p remains below .05. Ten demographic or clinical variables were screened and the authors report the association in Pennsylvania alone on site-specific refitting. No stable demographic inference or explanation for site differences follows from this audit. The force and negative-pressure rows pass these necessary checks, which do not validate the underlying classifications.

[Can patients change their accounts while the group looks stable?](ADMISSION_FLOWS.md)
