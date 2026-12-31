# A five-point drop reported as a risk ratio of 0.95

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fratios.md). Please use public evidence only.

The [Dutch app evaluation, Table 2](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2803028) reports the severe injury undertriage rate falling from 370/1,163 to 267/995. That is a **4.98 percentage point absolute reduction** and a **15.65% relative reduction**. Its crude risk ratio is **0.843**, whereas the published crude column says **0.95**. A reader using the printed crude ratio would infer a relative reduction of only about 5%.

The discrepancy extends to [Supplement 1, eTable 2, pp 3–4](https://pmc-oa-opendata.s3.amazonaws.com/PMC10074221.1/jamanetwopen-e236805-s001.pdf#page=3). There are two outcomes at three levels of aggregation. The regional rows are components of the pooled rows.

| Group and error | Before → after | Crude RR from counts | Published crude estimate (95% CI) | exp(after risk − before risk) | Printed p |
|---|---|---:|---|---:|---:|
| Combined undertriage | 370/1163 → 267/995 | .8435 | .95 (.92–.99) | .9514 | .01 |
| Combined overtriage | 8202/39264 → 8039/39316 | .9788 | 1.00 (.99–1.00) | .9956 | .13 |
| Utrecht undertriage | 163/488 → 109/432 | .7554 | .92 (.87–.98) | .9215 | .006 |
| Utrecht overtriage | 1998/14407 → 1864/14410 | .9327 | .99 (.98–1.00) | .9907 | .02 |
| Brabant undertriage | 207/675 → 158/563 | .9151 | .97 (.93–1.03) | .9743 | .32 |
| Brabant overtriage, reconstructed denominators | 6204/24857 → 6175/24906 | .9934 | 1.00 (.99–1.01) | .9983 | .67 |

**Five rows reproduce directly.** For the sixth, eTable 2 prints 25,325 and 25,311 as denominators. They yield 24.50% and 24.40% instead of the displayed 25.0% and 24.8%, and a two-sided difference test gives p = .79. The national totals less Utrecht give 24,857 and 24,906. Those values recover both published rates, the estimate, both confidence limits and p = .67. They also give 51,001 patients when combined with both severe denominators. The regional overtriage rows are labelled ISS ≥16, in conflict with the definition in the main table. The reconstructed denominators are an inference.

### How we checked the scale

For risks p and q with denominators n and m, use D = q−p and s² = p(1−p)/n + q(1−q)/m. Exponentiating D and D ± 1.96s and testing D/s against a standard normal reproduces **all six** sets of printed crude estimates, endpoints and p values to published precision with that reconciliation. For the first row exp(D) gives 0.9514 (0.9156–0.9887). The conventional unclustered log risk ratio interval gives 0.8435 (0.7386–0.9631). The discrepancy affects interpretation even though both exclude one.

The Methods and footnotes describe modified Poisson regression with robust standard errors. In an unweighted two-group log-link fit with intercept and group indicator, the fitted group means equal the two empirical rates. Changing the covariance estimator cannot change their ratio. A different analytic sample, weighting or model could. The match suggests a transformation worth checking in the analysis code. It cannot establish what code was used.

**What changes in practice?** The raw reduction survives. This discrepancy alone does not overturn the separately reported adjusted estimate of 0.85 (0.76–0.95), and the tables cannot verify that model. A before/after change also includes training, awareness, case mix and other time trends. The exposure was implementation across two systems. Using that estimate for the effect of obeying an individual alert would answer a different question.

[Source text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10074221/) · [Recalculation](judgement.py) · [Checks at published precision](test_discretion.py) · [What the app actually recorded](discretion.md)
