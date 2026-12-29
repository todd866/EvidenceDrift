# Reconstructing the profile experiment

We used a purposive panel of public teaching and research datasets. The three binary definitions per dataset and main support threshold were fixed before calculating the joint contrasts. The investigators here had already seen some trial totals, baseline frequencies and earlier analyses. This is an exploratory reanalysis. The published trial tables themselves were not graded. The experiment asks what a particular set of summaries can convey.

| Dataset and comparison | Three binary splits | Recorded event, first arm versus second |
|---|---|---|
| [Colon cancer](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/colon.html), levamisole with 5-FU vs observation | Age ≥65, male, obstruction | Death, 123/304 vs 168/315. Use only death rows, exclude levamisole alone. |
| [PBC](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/pbc.html), D-penicillamine vs placebo | Age ≥50, bilirubin ≥2, hepatomegaly | Death, 65/158 vs 60/154. Exclude nonrandomised records. Transplant alone does not count. |
| [Veterans' lung cancer](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/veteran.html), treatment 2 vs 1 | Age ≥60, Karnofsky ≥60, prior code 10 | Death, 64/68 vs 64/69 |
| [CGD](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/cgd.html), interferon vs placebo | Age ≥12, inheritance code 1, prophylaxis code 1 | First serious infection recorded, 14/63 vs 30/65. Use the one-row-per-person cgd0 version. |
| [UDCA](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/udca.html), ursodeoxycholic acid vs placebo | Stage code 1, bilirubin ≥2, risk score ≥5 | Death or transplant date, 12/85 vs 16/84. One missing risk score excluded. |
| [Breast cancer](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/gbsg.html), hormone code 1 vs 0 | Menopause code 1, ≥4 positive nodes, tumour size ≥30 mm | Recurrence or death, 94/246 vs 205/440. The released data retain 686/720. |
| [Retinopathy](https://stat.ethz.ch/R-manual/R-devel/library/survival/html/retinopathy.html), treated vs untreated eye | Juvenile diagnosis, risk ≥10, age at diabetes diagnosis ≥30 | Vision loss, 54/197 vs 101/197. Each person contributes one eye per arm. |
| [International Stroke Trial](https://hehta.github.io/RESIDE/reference/IST.html), aspirin allocation vs no aspirin allocation | Age ≥75, female, less than fully alert | Death by day 14, 872/9,720 vs 909/9,715. Includes all heparin allocations. |

The first seven exposures and indicators are used as coded in the [Rdatasets](https://vincentarelbundock.github.io/Rdatasets/) survival extracts. Cutoffs use the numbers on the supplied scales. The calculations reconstruct event counts during available observation. Censoring without a recorded event contributes zero events, even when later status is unknown. Follow-up duration, time to event and censoring indicators are not held fixed. The paired-eye exercise retains denominators in each arm but no cross-eye outcome constraints. Treatment codes and selections in released datasets need not recover a randomised intention-to-treat comparison. We make no efficacy estimates.

## Checks

[The loader](profile_data.py) verifies file hashes and aggregates records in memory. The stroke check reads the pinned RESIDE object in R. The analysis uses Python with SciPy and NumPy. No participant files are stored in the repository.

[The solver](profile_loss.py) retains all exact joint baseline sizes. For each arm the unknowns are integer event counts from zero to cell size. Each released event count imposes a sum constraint. Giving the totals for the all-ones cell of every subset up to order r, including the empty subset, determines every margin up to that order by subtraction. We minimise and maximise each unknown separately, checking the returned integer witnesses against the capacities and constraints. The lower difference uses the first arm's minimum and the second arm's maximum. The upper difference exchanges them.

For the highest omitted interaction, [the direct construction](profile_corners.py) agreed with independent integer optimisation in both arms for all eight datasets and the later stroke endpoint. For each extreme table we recalculated every retained marginal. [Tests](../tests/test_profile_loss.py) enumerate all event tables under two small capacity vectors, group them by identical summaries and compare the true ranges with the algorithm. In a sparse table an empty cell alone forces a zero shift.

The reporting-depth sweep, sensitivity caps, explicit alternative completions, chance benchmark and weighting comparisons followed the first analysis. Lean checks algebraic implications. The source coding and returned counts remain empirical inputs. A second AI reviewed the design and flagged missing-value conventions, censoring and structural zeros. It did not independently reproduce the full dataset analysis.

[Results](profiles.md) · [Stroke details](stroke_profiles.md)
