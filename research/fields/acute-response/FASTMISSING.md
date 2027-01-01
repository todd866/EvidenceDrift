# Who was seen but missing from the five-year swelling comparison?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FFASTMISSING.md). Please use public evidence only.

**At least 66 people had a clinician assessment without a recorded answer to the primary patient question.** This follows from the five-year counts in the [FAST-Forward nodal paper, pp. 3–4](https://api.repository.cam.ac.uk/server/api/core/bitstreams/cadb4ac1-01ec-4e74-aa1e-efd1310ed258/content#page=3). The exact overlap is unpublished in those tables. Clinicians and patients assessed different things.

Our [two-year check](FASTARMS.md) found that changing score spacing cannot move a fixed category threshold. Here we keep that threshold fixed and vary which outcomes are available.

| Five-year counts | 40 Gy in 15 fractions | 26 Gy in 5 fractions |
|---|---:|---:|
| Randomised | 182 | 183 |
| Clinician assessment | 143 | 146 |
| Patient form returned | 108 | 121 |
| Swelling answer available | 107 | 116 |
| Moderate or marked swelling | 11 | 13 |
| Minimum clinician assessments without a swelling answer | 36 | 30 |

Even if every respondent with an answer also had a clinical assessment, subtraction leaves 36 and 30. Any respondent outside that overlap increases the corresponding gap. This counts people with a recorded clinical assessment, without assuming anyone who died could have completed a form. The paper includes forms regardless of exact timing. These counts alone cannot establish eligibility at a common date or why answers were missing.

## Six missing answers on returned forms

The [primary comparison, Table 2](https://api.repository.cam.ac.uk/server/api/core/bitstreams/cadb4ac1-01ec-4e74-aa1e-efd1310ed258/content#page=6), estimates 0.93 percentage points more swelling with the short course. The reported 90% interval is −6 to +8 points, below the 10-point non-inferiority margin at the upper end. We obtain −5.90 to +7.75 with an unpooled Wald interval and −6.14 to +7.85 with Newcombe's combination of Wilson limits. Both round to the published interval. We do not know which implementation the authors used.

Across every completion of the one absent answer on 40 Gy and five on 26 Gy, the **point difference** ranges from −0.37 to +4.69 points. The **upper confidence limit** can cross 10. With no extra control case it takes three of five short-course cases (10.007 Wald, 10.067 Newcombe). With one extra control case it takes four of five. Losing the ability to exclude a margin does not establish harm.

## Sensitivity to a larger gap

Separately, suppose all primary respondents had clinician assessments and we recovered the remaining 36 and 30 reports. This is the minimum gap scenario. Do not add the six blanks on top. With four additional control cases, eight short-course cases suffice to reach the margin with either upper limit. Seventeen are needed for the point estimate itself.

We held observed data fixed and summed independent binomial probabilities over every missing case count. Each cell gives the percentage of hypothetical completions where the upper limit reaches 10 points. The assumed risks apply only to missing responses.

| Assumed risk control / short course | Six blanks, either method | Minimum gap, Wald | Minimum gap, Newcombe |
|---|---:|---:|---:|
| 10% / 10% | 0.78% | 2.27% | 3.10% |
| 10% / 20% | 5.28% | 29.74% | 32.88% |
| 10% / 30% | 14.99% | 71.48% | 72.93% |
| 20% / 20% | 4.77% | 7.33% | 7.56% |

These are stress tests. The paper does not establish differential risks of that size. The intervals describe each hypothetical complete table and do not account for uncertainty about the missingness mechanism. The authors acknowledge dropout and report corroborating longitudinal and time-to-event analyses. Earlier swelling and swelling present at five years are different outcomes.

Separately, the [abstract](https://pubmed.ncbi.nlm.nih.gov/40379410/) gives P = 0.49 and Table 2 gives 0.41. An uncorrected one-sided pooled comparison gives 0.41175. Neither number decides whether the upper limit excludes 10 points.

[Aggregate checker](fastmissing.py) verifies the PDF hash and text counts. Figure 1 returns were read visually. [Lean 4.37.1](FastMissing.lean) checks the overlap bound, its attainability from the marginal counts and the point-estimate inequality for the six blanks. Interval and scenario calculations are in Python.
