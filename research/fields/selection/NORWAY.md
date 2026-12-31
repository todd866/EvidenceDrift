# Does random assignment to therapy change work outcomes?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FNORWAY.md). Please use public evidence only.

A Norwegian [registry follow-up](https://doi.org/10.1017/S003329172500025X) compared Prompt Mental Health Care with usual care. The registry linked 738 people across two sites, 95.3% of the original sample. The authors excluded 22 retirees or permanent disability recipients at baseline from work analyses. These are annual calendar comparisons with changing denominators. The English payroll study defines employment differently.

[Table 2](https://static.cambridge.org/binary/version/id/urn%3Acambridge.org%3Aid%3Abinary%3A20250312095837177-0226%3AS003329172500025X%3AS003329172500025X_tab2.png?pub-status=live) requires occupational income of at least half the national average **and** no listed welfare benefits during the year. The study lacked working hours. A person above the earnings threshold who received qualifying sickness benefits fails this endpoint. A higher-paid person can cross the threshold with fewer hours.

| Year | Therapy | Usual care | Raw gap (points) | Adjusted odds ratio (90% credible interval) |
|---|---:|---:|---:|---:|
|2018|25.5%|26.8%|−1.3|0.93 (0.69–1.27)|
|2019|34.0%|29.1%|+4.9|1.30 (0.96–1.77)|
|2020|28.4%|22.1%|+6.3|1.43 (1.04–2.00)|
|2021|26.8%|21.3%|+5.5|1.38 (1.00–1.90)|
|2022|31.5%|26.8%|+4.7|1.27 (0.94–1.74)|

Annual income also favoured therapy in 2019–22. Its adjusted 2020 difference was NOK 33,800 (90% interval 4,900–63,400). Only 2020 clearly excludes the null on both printed measures. The years reuse participants. Random assignment supports an effect of offering the programme in this setting. It cannot establish that symptom improvement caused the work effect.

## Two reproducible reporting questions

[Enumeration](norway.py) checks every arm-year pair against nearest-tenth rounding, allowing both ties. [Lean](Real.lean) proves the two exclusions without limiting the denominator search.

* Participants reports 170 as 62.4% with six-month symptom data. No integer denominator works. 170/272 is 62.5% and 170/273 is 62.27%. The comparator 98 at 45.0% permits 218. Clarify what the counts refer to and which patients contributed to the mediation model.
* Nine of ten arm-years admit a common denominator for the composite and benefit receipt. In 2022 the intervention composite (150 at 31.5%) requires 476 while receipt (311 at 63.5%) requires 490. Different availability of earnings and benefits could explain this. The composite row alone is arithmetically possible. Avoid subtracting the two percentages as if they necessarily share a base.

For 2020 the two binary margins alone leave the income threshold status of benefit recipients open. Hence the direction of the threshold-only comparison can reverse in hypothetical allocations. This calculation ignores reported income moments and does not dispute the mean-income result.

## What does “77% explained” tell us?

[Table 3](https://static.cambridge.org/binary/version/id/urn%3Acambridge.org%3Aid%3Abinary%3A20250312095837177-0226%3AS003329172500025X%3AS003329172500025X_tab3.png?pub-status=live) gives a 2022 indirect coefficient of 0.20 (0.04–0.39) and total of 0.26 (−0.05–0.58). Their point ratio reproduces 77%. The indirect interval is positive. The total interval includes zero, as in 2019. Holding the indirect point fixed and allowing the total anywhere in its marginal interval gives arbitrarily large positive ratios as the total approaches zero. Lean checks this sensitivity example. It is not a credible interval for the ratio. Joint posterior draws are needed to quantify how often the ratio is unstable. A causal reading additionally needs justification of mediator–outcome confounding and sensitivity to differential symptom follow-up.

The reporting questions concern different parts of the analysis. Neither proves wrongdoing or overturns the registry comparison.

[How much does the economic verdict depend on the missing comparison?](UTILITY.md)
