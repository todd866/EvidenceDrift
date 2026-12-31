# Does the pooled cortisol difference survive a source check?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FCORTISOLSEM.md). Please use public evidence only.

[Jiang et al.](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2025.1563819/full) report higher cortisol versus healthy controls (p = .048). This review appeared in our [denominator check](DENOM25.md). A separate error in the synthesis changes that statistical conclusion.

## Trace to the primary table

[Inder et al., 1997](https://doi.org/10.1016/S0006-3223%2897%2900301-6), [full text, Table 1](https://www.academia.edu/83664138/Arginine_Vasopressin_Is_Associated_with_Hypercortisolemia_and_Suicide_Attempts_in_Depression), explicitly reports means with standard errors. Jiang Table 1 puts the same errors in SD columns. For each group, SD = SEM × √n.

| Group | n | Mean | SEM | Recovered SD |
|---|---:|---:|---:|---:|
| Attempt | 7 | 331 | 90 | 238.12 |
| No attempt | 38 | 243 | 27 | 166.44 |
| Healthy | 11 | 239 | 37 | 122.72 |

Taking the errors literally as SDs reproduces **both** published Inder effects and all four confidence limits to the displayed precision. Against healthy controls 1.47 [0.40, 2.55] becomes 0.53 [−0.44, 1.49]. Against other depressed participants 2.10 [1.18, 3.02] becomes 0.49 [−0.32, 1.31]. This rules out a simple heading error as a sufficient explanation under the reconstructed analysis.

## One change at a time

[Reconstruction](cortisolsem.py) of [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC12076087.1/fpsyt-16-1563819-g003.jpg) and [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12076087.1/fpsyt-16-1563819-g002.jpg). Infer other variances from printed 95% widths divided by 3.92 and squared. Use pooled within-group SD for Cohen's d, variance 1/n₁ + 1/n₂ + d²/[2(n₁+n₂−2)], DerSimonian–Laird heterogeneity re-estimated each time and normal intervals. This is a close reconstruction, without the authors' code or full precision data. All seven reconstructed healthy-control weights are within 0.04 percentage points of print.

| Comparator | Published | Reconstructed | Replace Inder only | Omit Inder |
|---|---|---|---|---|
| Healthy | .350 [.003, .696] | .350 [.004, .697] | .285 [−.031, .602] | .266 [−.076, .608] |
| Depressed | .108 [−.151, .367] | .109 [−.150, .368] | .042 [−.194, .277] | .021 [−.222, .264] |

The reconstructed healthy comparison moves from p = .0473 to .0771. The positive point estimate remains. Allowing ±.005 on each of the other six printed effects and each CI endpoint, the numerical enclosure gives |Z| ≤ 1.861 after correction. For fixed effects the heterogeneity expression is fractional linear in each weight separately, so its extrema occur at weight-box vertices. Bound squared pair differences at each vertex, then enclose the pooled statistic over 1,000 subintervals of the resulting heterogeneity range. This floating-point sensitivity check holds the primary table inputs fixed and assumes the same estimator.

## Scope

Table 1 combines ideation, attempts and death, different tissues and time windows. A healthy comparator also changes depression status. Even a stable group difference would leave prospective individual prediction unresolved. Neither comparison establishes the absence of an association. The review's own hair study is separate.

The 2014 and 2017 Wang entries share a mean and spread (529.58, 165.6) under different group labels. Only the 2017 row contributes to Figure 3. Overlap remains unverified and no rows were removed for suspected duplication. [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/40370593/citations?format=json) listed seven citing records at the check. No downstream decision change is inferred from that count.

The [clinical sample audit](CORTISOLROC.md) checks threshold counts and consistency of the reported rank statistics.
