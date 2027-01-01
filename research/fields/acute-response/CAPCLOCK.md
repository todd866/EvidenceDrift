# What does the long-term odds ratio measure?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCAPCLOCK.md). Please use public evidence only.

[Figure 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC13603272.1/behavsci-16-01498-g004.webp) of a [school prevention review](https://doi.org/10.3390/bs16091498) pools two estimates. The source reports describe one as a comparison at seven years and the other as a change per year. The arithmetic reproduces. The published information does not establish a common time scale for the two inputs.

| Forest plot row | Source contrast matching the point estimate |
|---|---|
| Newton 2022, OR 0.12, weight 34.2% | [CAP trial](https://pubmed.ncbi.nlm.nih.gov/34823025/), ACTRN12612000026820. At seven years, Climate Schools alone versus control for binge drinking, holding baseline levels constant. The trial also had PreVenture and combined arms. |
| Teesson 2024, OR 0.69, weight 65.8% | [CSC trial](https://pubmed.ncbi.nlm.nih.gov/38670742/), ACTRN12613000723785. Climate Schools Combined (substance use and mental health) versus control, comparing year-by-year growth in odds of heavy episodic drinking. |

The second trial reported baseline imbalances and **no detectable group difference in predicted drinking probability at 72 months**. It also found no significant long-term differences in anxiety or depression. Slower growth and a similar final level can coexist when groups start apart. The authors explicitly cautioned about attrition. The review also describes its long-term result as uncertain.

## A check that needs no new observations

Take the displayed log odds ratios and standard errors, (−2.12, 0.988) and (−0.371, 0.085). Leave the seven-year contrast alone. Express the annual log slope and its standard error in units of k years by multiplying both by k. Divide elapsed time in years by k. This preserves the slope's test statistic and every fitted value of an affine log-odds trajectory. Feed the new coefficient and SE directly into the same two-row calculation to see whether it respects that invariance.

| Unit of the second coefficient | Mechanical pooled OR (95% CI) | Newton weight |
|---|---|---:|
| Month | 0.43 (0.06–3.17) | 38.8% |
| Year, as printed | 0.38 (0.07–1.93) | 34.2% |
| Two years | 0.34 (0.10–1.09) | 25.1% |
| Three years | 0.31 (0.19–0.50) | 6.2% |

Only the annual row reconstructs the publication. The others are deliberate stress tests of passing a slope directly into an endpoint pool. **None supplies a corrected treatment effect.** The weight changes because the within-study variance scales with k squared and the estimated heterogeneity changes too. Even the decision about whether the interval includes one depends on the chosen unit.

## What would resolve it?

For an affine contrast D(t) = b + mt, a slope m leaves the endpoint unrestricted when b is unknown. Even six times the slope gives the change from baseline. A final contrast also needs the baseline term. Its uncertainty generally requires the covariance of the two coefficients. For marginal risk, obtain arm-specific standardized predictions and their joint uncertainty at a comparable visit. If those quantities cannot be aligned, present the trials separately.

[Lean](CapClock.lean) proves the unrestricted endpoint, impossibility of a slope-only decoder and invariance under paired changes of slope and time on a rational grid. Checked with Lean 4.34.1 and Std. The proof concerns the illustrative affine model. It establishes no empirical fact about the trials. The [numerical replay](capclock.py) uses two-study DerSimonian–Laird weights with a normal interval and includes optional source checks.

The source assignment uses the trial abstracts and displayed estimates. We lack the reviewers’ extraction worksheet and fitted models. A documented transformation or a distinct endpoint contrast matching the plotted value could change the diagnosis. The discrepancy concerns the review's long-term sensitivity analysis. The [shorter-term analyses](CAPDRINK.md) use different rows.
