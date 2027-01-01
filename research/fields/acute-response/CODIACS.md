# What did adding depression treatment to cardiac screening buy?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCODIACS.md). Please use public evidence only.

The CODIACS-QoL trial randomised 1,500 people after acute coronary syndromes. Of 499 assigned to screening with an offer of stepped care for positive screens, 28 agreed to that care. The design had assumed that one in five would receive treatment. This difference matters when interpreting the negative clinical result and the favourable economic report.

## How many people could the added service reach?

The [primary report](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2753260) compared usual care without systematic screening (500), screening with clinician notification (501), and screening with notification and an offer of treatment (499). People with a history of depression or current depression treatment were excluded. At 18 months the investigators found no significant differences in change in quality-adjusted life-years (QALYs) or depression-free days.

In the enhanced arm 38 of 494 screened positive. Of these, 28 agreed to care, choosing medication (4), problem-solving therapy (14) or both (10). Agreement measures neither completion nor the increase in treatment over usual care. In the notification arm 33 screened positive.

The [design paper](https://doi.org/10.1016/j.cct.2019.105826) borrowed an assumed gain of 0.155 QALYs per treated person from cancer care. Its model gave everyone else the same background improvement. The investigators themselves flagged low detection as a threat to power. How large was the effect of that assumption?

| Who gets the assumed extra benefit? | Fraction of enhanced arm | Mean arm gain above background (QALYs) | Chance of rejecting equal means |
|---|---:|---:|---:|
| Design assumption | 20% | 0.0310 | 85% |
| Everyone screening positive | 38/499 | 0.0118 | 19% |
| Everyone agreeing to care | 28/499 | 0.0087 | 12% |

These are scenarios under the same model. The last row amounts to about 3.2 quality-adjusted days per person assigned. The trial tested the whole policy, for which limited reach is a real limitation. It cannot settle the effect of treatment among those accepting it. Those people selected themselves after randomisation.

The calculation assumes independent normal outcomes, common SD 0.17, full follow-up at the assigned sample sizes, and identical means outside the enhanced pathway. The first-stage omnibus F test at 5% needs a gap of about 0.029 QALYs for 80% power. At 475 per arm and the rounded standardised gap of 0.18 the calculation gives 82.5% versus the paper's 84%. The table uses the unrounded design gap and assigned counts. It does not reconstruct imputation or subsequent pairwise tests.

## Which policy looks best on the reported means?

The design proposed a societal analysis including lost productivity, first comparing enhanced care with notification alone. The [economic report](https://doi.org/10.1016/j.genhosppsych.2021.04.001) uses a payer perspective in 2019 US dollars and compares each intervention with no screening. Those comparisons answer a different purchasing question. The paper also swaps the QALY increments between its abstract and Results. Both Results intervals run from −0.01 to +0.02.

| Source | Notification vs usual | Enhanced vs usual | Enhanced vs notification |
|---|---:|---:|---:|
| Mean cost difference, Table 3 | −$1,236 | −$695 | +$541 |
| Abstract QALY difference | +0.003 | +0.004 | +0.001 |
| Results QALY difference | +0.004 | +0.003 | −0.001 |
| Net benefit using abstract | $1,536 | $1,095 | −$441 |
| Net benefit using Results | $1,636 | $995 | −$641 |

Net benefit values each QALY at the economic paper's $100,000 threshold and subtracts incremental cost. The swap reverses the direction of the small incremental health effect at printed precision. Notification alone ranks first either way. Neither comparison gives the probability that adding treatment is worthwhile. That would require joint uncertainty across arms, which the separate intervals do not supply.

Of the $1,236 lower mean cost for notification, $839 came from cardiac and other ambulatory care and $352 from hospital care. Together that is **96.4% outside mental health care**. This uses the imputed overall categories in Table 3. The total difference had a 95% interval of −$2,388 to −$96. The enhanced arm's difference versus usual care had an interval of −$1,694 to +$531. The categories locate the spending difference without explaining its cause.

For an evidence graph, keep three claims separate. The trial tests the population effect of offering screening. The economic analysis values changes in spending across the health system. Neither establishes that stepped care helped the people who took it up. A summary saying simply that depression screening with treatment was cost-effective loses the comparison a service needs when deciding whether to add treatment.

[Calculation](codiacs.py) checks the pinned design and economic manuscripts and uses manually transcribed enrolment and uptake counts from the primary report. All calculations use published aggregates. [Leeds](QOFLEEDS.md) examines a separate question about incentives to record screening in UK general practice.
