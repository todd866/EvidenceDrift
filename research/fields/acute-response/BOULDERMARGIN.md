# How much worse could bouldering therapy be at one year?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBOULDERMARGIN.md). Please use public evidence only.

The [depression trial](https://doi.org/10.1111/bjc.12347) accepted bouldering psychotherapy (BPT) as noninferior to group cognitive behavioural therapy (CBT) at one year. The confidence interval allowed BPT to be **2.58 MADRS points worse**. The authors allowed 3.00. Where did those last 0.42 points of clearance come from?

## A short-term contrast became a long-term standard

The [protocol](https://pmc.ncbi.nlm.nih.gov/articles/PMC6525374/) specified two standardized MADRS margins (0.20 and 0.34) and a supplementary margin based on the trial's own CBT advantage over home exercise, capped at five points. The paper used the standardized margins immediately after therapy. At one year it used the supplementary margin alone. The ten-week CBT advantage over exercise was 2.99 points (95% CI 0.10 to 5.88), rounded to 3.00. The choice of procedure was disclosed. Its numerical value came from the sample.

At ten weeks the arithmetic matters. Write gains as baseline minus later severity, so larger is better. Comparing BPT minus CBT against minus the entire CBT advantage over exercise amounts at the point-estimate level to asking whether BPT beats exercise. CBT cancels when the cap is inactive and the margin is unrounded. At one year CBT no longer cancels. The test imports a ten-week treatment difference into a one-year decision.

## Two readings of the same evidence

| One-year analysis | BPT minus CBT gain | Lower 95% bound | Clears fixed −3? |
|---|---:|---:|---|
| Paper, imputed | 0.67 | −2.58 | Yes |
| Observed cases, normal approximation | 1.71 | −2.17 | Yes |

If the intended standard is the underlying early CBT advantage, we need uncertainty in both differences. Add the early CBT minus exercise gain to the late BPT minus CBT gain and compare the sum with zero. Using observed BPT and CBT records plus the published exercise summary gives **4.53 points, approximate lower bound −0.03**. This narrowly misses zero. It cannot establish inferiority. The fixed and estimated standards answer different questions.

The [two-arm file](https://doi.org/10.5281/zenodo.5645184) supplies 68 BPT and 55 CBT outcomes at one year. The early CBT gain averaged 5.82. We use the paper's exercise gain of 3.00 (SD 8.97) and [exercise arm size of 77](https://pmc.ncbi.nlm.nih.gov/articles/PMC7066840/). For the variance, sum the four mean variances and subtract twice the covariance of the two CBT means. We estimate that covariance as the paired sample covariance times 53 overlapping observations divided by 68 × 55, giving 0.441 squared points.

Using the paper's imputed estimates instead, the approximate lower bound crosses zero at covariance 0.686. It is −0.25 at 0.441 and +0.12 at 0.8. The imputed covariance is unknown. Separately, holding the published interval width fixed, reducing the 11 missing BPT gains and increasing the 22 missing CBT gains by about one point each relative to imputation consumes the 0.42 clearance. This is a tipping calculation, with no evidence that the missing values shifted that way.

The [calculation](bouldermargin.py) assumes independent people, ignores therapy group clustering and treats the published exercise imputation as fixed. The joint calculation targets the uncapped contrast, without modelling selection at the five-point cap. Mixing observed cases and an imputed arm, rounding and normal approximations make the sign near zero particularly fragile. A full reanalysis needs joint three-arm data and the imputation model. The ten-week standardized tests remain separate. A review should preserve the time horizon and origin of the margin when summarizing this trial.
