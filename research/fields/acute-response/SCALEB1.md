# One exercise trial changes three NICE comparisons

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSCALEB1.md). Please use public evidence only.

In [NICE NG222 B3, figure 564](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=195), the combination of exercise and sertraline has a change-score SD of **12.55**. In [workbook B1](https://www.nice.org.uk/guidance/ng222/evidence/b1-clinical-evidence-tables-for-review-questions-2.12.2-excel-400716158871), row 336, the same 15-person arm has baseline SD 5.39 and endpoint SD 6.30. For paired observations on the same scale, SD(after − before) cannot exceed 5.39 + 6.30 = **11.69**. This follows by applying the triangle inequality to the centred score vectors. Ordinary rounding cannot close the gap.

There is a second problem. The control mean rises from 29.2 to 30, yet the change column records −1.56. Lower scores indicate improvement. Under the paired interpretation the control group deteriorated.

## What the source actually prints

[Pourmousavi Khoshnab and Nikseresht, 2017](https://www.ijwhr.net/pdf/pdf_IJWHR_184.pdf#page=2) describe four groups of 15 women followed for eight weeks. Table 2 gives pre and post scores. Table 3 gives two numbers per cell. In all four arms the NICE change mean equals the negative of the first number and the NICE SD equals the second multiplied by √15, rounded. This is the arithmetic of converting a standard error to an SD. The source does not establish that those four second numbers are standard errors.

| Group | Table 2 before → after | Table 3 pair | NICE change (SD) | Sensitivity change (SD) |
|---|---|---|---|---|
| Medication | 59.8 → 28.2 | 1.92 ± 1.6 | −1.92 (6.20) | −1.60 (1.92) |
| Exercise | 28.87 → 27.27 | 2.13 ± 1.6 | −2.13 (6.20) | −1.60 (2.13) |
| Both | 29.33 → 24.8 | 4.53 ± 3.24 | −4.53 (12.55) | −4.53 (3.24) |
| Control | 29.2 → 30 | 1.56 ± 0.8 | −1.56 (3.10) | +0.80 (1.56) |

The sensitivity analysis uses endpoint minus baseline and treats the other Table 3 number as an SD. It assumes the medication baseline is 29.8 as in B1. The paper prints 59.8. Medication alone contributes to the statistical cross-check below and enters none of the three plotted contrasts.

**Cross-check against the paper's tests.** The candidate means and SDs give paired two-sided p values .0061, .0114, .000091 and .0670 versus .006, .011, .001 and .068 printed. The combination discrepancy remains. Using pooled within-group variance, 56 residual degrees of freedom and six Bonferroni comparisons gives 1, .00571, .03585, .00571, .03585 and .000000247 in Table 4 order. Five match at displayed precision. The last is below the printed .0001. The abstract names Bonferroni while Table 4 says Tukey. This reconstruction used the published numbers to choose an interpretation. It is an internal consistency check and needs the original paired summaries for confirmation.

## What would change?

The [script](scaleb1.py) reproduces the three published change-score results from the printed inputs. Negative standardized differences favour the first treatment. Intervals are 95%.

| Final B3 figure | Published | Sensitivity |
|---|---:|---:|
| [428, both vs exercise](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=137) | −0.24 [−0.95, 0.48] | −1.04 [−1.81, −0.27] |
| [545, exercise vs no treatment](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=190) | −0.89 [−2.50, 0.72] | −1.43 [−2.07, −0.80] |
| [564, both vs no treatment](https://www.nice.org.uk/guidance/ng222/evidence/b3-forest-plots-for-firstline-treatment-of-more-severe-depression-pdf-400716158873#page=195) | −0.32 [−1.04, 0.40] | −2.04 [−2.94, −1.13] |

Figures 428 and 564 each contain just this trial. Substituting only the candidate SDs suffices for both intervals to exclude zero. Figure 545 also includes Hemat-Far 2012. Neither the mean nor SD substitution alone suffices there. Together they reduce Q from 6.31 to 0.57, narrowing the random-effects interval. With two studies this variance estimate is fragile. The script uses Hedges' g, sampling variance 1/n + 1/m + g²/[2(n+m−3.94)] and DerSimonian–Laird pooling. Figure 563 already favours the combination on endpoint scores. No recommendation change or treatment ranking follows from these reconstructions.

## How we found it

Across 1,541 arm slots in B1, only 81 sets of summary statistics had numeric baseline, endpoint and change means and SDs with the same sample size within an ITT or completer block. Equal sizes cannot guarantee identical patients or raw rather than adjusted estimates. Allowing 0.05 uncertainty per number, 15 sets failed the mean identity and two failed an SD triangle inequality. The second SD flag was Munizza 2006 sertraline (1.69 + 6.30 < 8.30). Allowing 0.5 per field left two mean flags and no SD flags.

The other large mean discrepancy was Khakpoor 2019, row 329. Control scores rose from 19.67 to 21.92 in B1 but [B2 figure 36](https://www.nice.org.uk/guidance/ng222/evidence/b2-forest-plots-for-treatment-of-a-new-episode-of-less-severe-depression-pdf-400716158872#page=15) uses −2.25. Substituting +2.25 moves the two-study CBT estimate from −1.40 to −1.56, with both intervals excluding zero. This is a workbook sensitivity check.

Separate conservative variance checks raised no flags in 291 remission and 124 response comparisons. For remission the test bounds how many observations can lie beyond the cutoff given the endpoint mean and SD. For a 50% response it applies the same one-sided bound to change plus half the baseline score, using the sum of the corresponding SDs as an upper bound. These checks require matching scale labels and assume common samples and simple thresholds. Passing them cannot establish those assumptions. The counts describe screenable records, not the prevalence of errors.
