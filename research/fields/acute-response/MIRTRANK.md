# Can one treatment effect explain all 17 symptom contrasts?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMIRTRANK.md). Please use public evidence only.

A single number could describe every comparison if each drug contrast changed the same symptom profile by a different amount. The [mirtazapine trial programme](https://pmc.ncbi.nlm.nih.gov/articles/PMC11576391/) gives a mixed answer. **One common profile fits inside the six-week mixed-model uncertainty intervals. It cannot fit the last-observation estimates under the same interval rule.** Widening the intervals further removes the latter finding at a common endpoint.

This tests proportionality of average treatment contrasts. A failure can arise from study populations, side effects, time, missingness, modelling or distinct treatment effects. It does not measure the dimensionality of depression or show how many mechanisms any individual has.

## A test that does not need the missing covariance matrix

Take two comparisons and two symptoms. If the rows are multiples of one profile, the four entries must satisfy ad = bc. Consider the endpoint analysis carrying the last observation forward. The [workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11576391.1/mmc1.xlsx) gives mirtazapine minus comparator in item points. Negative values favour mirtazapine on that item.

| Comparator | Depressed mood | Guilt | Weight loss |
|---|---:|---:|---:|
| SSRIs | +0.1068 | +0.03738 | −0.2368 |
| Placebo | −0.2734 | −0.2604 | −0.07263 |

The relative size of the weight contrast matters even when the sign of the mood contrast is uncertain. Under the 408-estimate rule below, mood and weight give these outward-rounded intervals.

| Comparator | Depressed mood | Weight loss |
|---|---:|---:|
| SSRIs | [−0.047, 0.261] | [−0.318, −0.156] |
| Placebo | [−0.489, −0.058] | [−0.163, 0.018] |

At most, ad reaches 0.007661. At least, bc reaches 0.009048. The determinant is therefore at most −0.001387. Guilt paired with weight gives an upper bound of −0.002134. Both exclude proportionality. By contrast the [calculation](mirtrank.py) gives a single 17-entry vector and four multipliers that fit all 68 six-week mixed-model intervals. Feasibility does not establish that the profile is true.

## How much depends on the testing family?

Use four direct comparator groups, 17 symptoms and six analysis settings (five visits and one carried-forward endpoint). Apply two-sided Bonferroni intervals at 95% family coverage to the 408 estimates using their reported standard errors and t degrees of freedom. Add 0.00005 to each standard error and pad each interval by another 0.00005 for displayed precision. This assumes valid marginal t approximations. Correlations can be arbitrary. The family was chosen during exploration.

All 37,536 two-row, two-item determinants are bounded by the same simultaneous intervals. Five exclude zero. All five involve weight loss and the carried-forward SSRI comparison. Only the two above compare the same analysis setting. A sensitivity check uses 980 as the multiplicity divisor, covering the size of the entire workbook. Only mood paired with weight for the carried-forward SSRI comparison versus placebo at days 21 and 28 still excludes zero. These mix visits and methods, so they bear on a universal profile across settings. **They cannot establish different drug mechanisms at six weeks.**

[Lean 4.37.1 proof](MirtRank.lean) checks rational bounds in thousandths of an item point and the algebra of proportional profiles. Python checks that the statistical intervals lie inside the proof inputs. Lean does not certify the clinical measurements, sampling model or numerical evaluation of the t distribution.

## How many sign changes actually survive uncertainty?

The [earlier enumeration](MIRTWEIGHTS.md) found 2,922 of 6,188 twelve-item sums changed sign between analyses for venlafaxine. Summing the simultaneous lower and upper limits gives conservative intervals for every such sum, including those chosen after seeing the data. The counts below use the 408-estimate family.

| Comparator | Six-week sums excluding zero | Last-observation sums excluding zero |
|---|---:|---:|
| Placebo | 44 | 5,148 |
| SSRIs | 0 | 0 |
| Venlafaxine | 0 | 0 |
| Amitriptyline | 0 | 0 |

Every exclusion favours mirtazapine. **None of the 2,922 sign changes establishes a statistically resolved reversal by this test.** The intervals can be very wide. A directly fitted scale with known covariance may give a more precise answer. These bounds concern sums of separate item coefficients, not the authors' fitted total scores.
