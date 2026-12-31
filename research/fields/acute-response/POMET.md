# When does counting unpaid care change the funding decision?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPOMET.md). Please use public evidence only.

[Positive Memory Training for depression in schizophrenia](https://pmc.ncbi.nlm.nih.gov/articles/PMC9565889/) compared training plus usual care with usual care over nine months (48 versus 46 participants). This is a separate trial from [PoNDER](PONDER_COST.md). It puts a value on care outside services and reports a sensitivity analysis for extreme costs. Both choices change the sign of an economic decision at £20,000 per quality-adjusted life year (QALY).

## Where did the money go?

During the trial, Table 3 reports unadjusted mean health and social care costs of £5694 versus £5560. Add £2124 versus £2667 of informal care and £176 versus £95 of lost productivity. The £134 premium becomes a £328 saving. The informal care term alone crosses zero. Its difference has a wide interval (−£2702 to £1616). These were patient-reported resources valued in 2016/17 pounds. They cannot establish which relatives provided care, what was displaced or whether lower use meant less need.

## Reconstruct the decision without dividing by a near-zero outcome

Incremental net monetary benefit equals the value per QALY times the adjusted QALY difference minus adjusted extra cost. Positive favours training. Table 4 and [supplement S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC9565889.1/ijerph-19-11985-s001.zip) give the inputs.

| Analysis | Extra cost | QALY difference | Net at £20k | Net at £30k |
|---|---:|---:|---:|---:|
| Health and social care | £270 | −.0177 | −£624 | −£801 |
| Societal | −£458 | −.0175 | +£108 | −£67 |
| Health and social care, outliers adjusted | £2038 | −.0175 | −£2388 | −£2563 |
| Societal, outliers adjusted | £1310 | −.0178 | −£1666 | −£1844 |

A higher valuation of health makes the estimated health loss more consequential. The base societal estimate crosses zero near £26,171 per QALY. Both main cost and outcome intervals include zero. These are point decisions under uncertainty. A joint distribution is needed for probabilities. The raw category breakdown cannot isolate the contribution of each category to the adjusted regression.

The authors identified ten participants with extreme cost items. All but one outlying cost was in usual care. In S5 the usual-care non-mental-health inpatient mean falls from £1433 to £188 while the intervention mean stays at £201. This accounts for £1245 of the £1802 shift in the unadjusted societal difference. Informal care means stay fixed. The paper mentions a £39,717 inpatient cost. Whether rare admissions are genuine recurring costs for the target population matters more here than how many decimals an analyst keeps. Establish the resource records and adjustment rule before preferring either scenario.

## Five contrasts in four rows

[Table 3 in the journal PDF](https://centaur.reading.ac.uk/107380/1/ijerph-19-11985.pdf#page=8) uses intervention minus usual care between arms and extrapolated pretrial minus during trial within arms. [Python](pomet.py) checks all 43 rows in four directions allowing £1.50 for rounding of three quantities.

| Row and contrast | From means | Printed |
|---|---:|---:|
| Mental health inpatient, usual care over time | 850 − 0 = 850 | −850 |
| Other community care, pretrial | 279 − 244 = 35 | −35 |
| Occupational therapy, during trial | 4 − 98 = −94 | 50 |
| Informal care, pretrial | 1568 − 4521 = −2953 | −3053 |
| Informal care, usual care over time | 4521 − 2667 = 1854 | 1954 |

Both informal care discrepancies would resolve with £4621 in place of £4521. This is a candidate transcription explanation, not a correction to the source. No adjusted estimate was changed.

S6 prints negative ratios of £110,162 and £74,857 per QALY in magnitude. The respective rounded cost and QALY pairs permit only approximately £116,097–116,819 and £73,361–73,831 if these are ratios of the displayed point estimates. [Lean](Pomet.lean) checks the separating inequalities and the base societal decision reversal under rounding. Both main ratios pass. Python fetches and verifies the XML and supplement hashes. The S6 numbers were read visually from PDF page 5. An alternative estimator or reporting error needs clarification. These inconsistencies do not explain away the sensitivity to outliers, which is visible in costs alone.

[How often does perspective change a depression funding decision across 53 articles?](DEPRESSION_PERSPECTIVE.md)
