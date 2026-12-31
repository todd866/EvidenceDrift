# Whose benefit makes military telecare worth funding?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Ftelecare%2FREADME.md). Please use public evidence only.

A service member can miss less work because they recovered, because tasks changed, or because they work while unwell. A commander may also care about readiness, and a health service about expenditure. A day on duty does not distinguish these states. Which value is credited can determine a funding decision even when nobody changes the clinical data.

## What the trials assigned

The [UK cluster trial, pp. 1 and 3–4](https://kcmhr.org/pdf/2017_Rona_b.pdf) assigned 434 platoons covering 10,190 personnel to the same assessment with either tailored or general advice. Of 5,577 assessed in the tailored arm, 1,958 declined to view that advice. Follow-up covered 63% versus 62% of allocated personnel. Adjusted odds ratios were 0.91 (95% CI 0.71–1.16) for depression or anxiety and 0.92 (0.78–1.08) for seeking support. Neither establishes a clear advantage. Both arms completed the questionnaire, so the comparison cannot estimate the effect of asking versus never asking.

[US STEPS-UP, Tables 2–3](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2527390) randomized 666 primary care patients to stepped collaborative telecare or usual integrated care. Twelve-month between-arm changes favoured telecare on depression symptoms (SCL-20 difference −0.26, 95% CI −0.41 to −0.11) and mental functioning (SF-12 mental component +3.17, 0.91 to 5.42). Physical functioning was uncertain (+0.14, −1.29 to 1.57). The intervention bundled nurse management, medication and psychosocial treatment. The trials neither isolate the active component nor compare sustained care directly with advice in one population.

## What a downstream reader inherits

The [economic analysis](https://www.ajmc.com/view/costeffectiveness-of-collaborative-care-for-depression-and-ptsd-in-military-personnel) analysed 629 people. Its 0.02 incremental QALYs (95% CI −0.001 to 0.03) were derived from SF-6D utilities. Three 28-day retrospective reports of health-related absence at months 3, 6 and 12 were extrapolated across the intervals and valued using salary plus benefits. Estimated gain was three fewer days (difference −3.0, CI −13.1 to 7.0) worth $1,255 (reported cost difference −$1,255, CI −$3,961 to $1,451). Neither interval excludes zero. This valuation gives different dollar weights to identical absences by differently paid staff. It does not directly measure operational capability.

| Published scenario | Dollars per additional QALY | Below $100,000? |
|---|---:|---|
| Base including work | 49,346 | Yes |
| Excluding productivity | 112,081 | No |
| Half the caseload | 110,089 | No |

[Our calculations](check.py) hold incremental QALYs positive and fixed. Crediting fraction w of the reported productivity offset gives 112081 − 62735w dollars per QALY. At $100,000 the crossover is 19.26% of the offset. At $50,000 it is 98.96%. Separately, interpolating per-person fixed costs inversely with relative volume v through the published full and half volume scenarios gives −11397 + 60743/v. At $100,000 the crossover is 54.53% of original volume. [Lean](Value.lean) checks the discrete boundaries. These are sensitivity calculations on rounded point estimates. Varying staffing or uptake could change effectiveness too.

The authors give 58% probability of cost-effectiveness at $100,000 and 46% at $50,000. A probability below half can coexist with positive expected net benefit. The [AHRQ Integration Academy news summary](https://integrationacademy.ahrq.gov/news-and-events/news/new-research-findings-collaborative-care) passes on the affirmative cost-effectiveness conclusion without those qualifications. It is a news item. There is no evidence here of a changed clinical guideline or a resulting procurement decision. An AI extracting a yes/no answer would lose the conditions that move the decision.

## An additional effect-label discrepancy

The [indexed abstract](https://pubmed.ncbi.nlm.nih.gov/27294447/) calls the twelve-month 50% symptom response estimates relative risks. Table 2 labels them OR. The table's odds ratios and interval endpoints round to the abstract figures using half-up rounding.

| Outcome | Responders | Abstract RR | Table OR | Crude RR possible from counts and rounded percentages |
|---|---|---:|---:|---:|
| PTSD | 73 (25%) vs 49 (17%) | 1.6 | 1.62 | 1.405–1.537 |
| Depression | 86 (30%) vs 59 (21%) | 1.7 | 1.65 | 1.377–1.483 |

Enumerating integer denominators up to each randomized arm size, allowing half a percentage point either way, excludes both abstract labels as rounded crude risk ratios. Adjusted risks need not equal crude risks. The abstract and table use different effect names and the numerical match suggests a labeling error. This does not negate the continuous symptom differences. The economic analysis uses utility scores, so no propagation of the ratio discrepancy into the cost result is established.

[Audit of 92 depression economic estimates](PERSPECTIVES.md)
