# Who reached psychiatric care after a positive depression screen?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FHK_ROUTE.md). Please use public evidence only.

In a [Hong Kong primary care cohort, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4445136/), 97 people with positive depression screens reported consulting a psychiatrist or psychiatric clinic during follow-up. **42 of the 97 had gone unrecognised as depressed by the study doctor at baseline. At least 15 of those 42 reported contact at multiple follow-ups.** The published table never directly counts these repeat reporters.

This changes how we read a large difference in rates. Among screen-positive people with service data, 45% of those recognised and 13% of those unrecognised reported psychiatric contact at least once. Yet the second group accounted for 43% of all affirmative respondents. A service that followed only the recognised group would miss a substantial part of the subsequent workload. We cannot count visits from these data.

## Three looks at the same population

Doctors were blinded to the initial survey. Of those consenting to follow-up, 539 had PHQ-9 scores of 10 or more. Each wave asked about the preceding three months. The cumulative column counts anyone reporting contact at least once. The windows leave a gap. Missing responses and negative responses both contribute zero affirmative reports.

| Baseline doctor assessment among screen positives | Week 12 | Week 26 | Week 52 | Ever reported | At least two waves | Week 52 and earlier |
|---|---:|---:|---:|---:|---:|---:|
| Depression recognised | 18 | 27 | 42 | 54 | 17–33 | 15–33 |
| Depression unrecognised | 21 | 16 | 34 | 42 | 15–29 | 13–29 |
| All, using total row alone | 40 | 44 | 77 | 97 | 32–64 | 24–64 |

The last two columns are sharp ranges for each row separately. Assume stable person identifiers and that the cumulative count is the union of the three waves, as the footnote implies. The unrecognised group generated 71 affirmative reports from 42 people. Each repeat reporter contributes one or two extra reports. Thus 29 extras require at least 15 and at most 29 repeat reporters. Also, only eight of the 42 lacked a week 52 report. At least 13 of the 21 week 12 reporters must appear at week 52.

Each total exceeds the two strata combined by one, including the cumulative total. If the strata are fixed disjoint subsets of the total, one residual person must have reported at every wave. Under that additional assumption the overall ranges tighten to **33–63** and **29–63**, respectively. The cause of the discrepancy is unknown. Neither subgroup bound requires assigning the residual person.

## Did recognition improve recovery?

[Table 3 and the remission analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC4445136/) give different answers depending on what we ask. Recognised participants began with higher mean PHQ-9 scores (14.9 versus 13.3). Mean within-person changes at one year were −8.8 versus −8.1 (p = 0.313). The authors found no association between recognition and remission. Mental health quality of life on the SF-12 improved more in the recognised group (+16.8 versus +10.7, p < 0.001), which started substantially worse.

Recognition was observational. Severity, previous care, follow-up losses and room for improvement complicate both comparisons. A positive screen cannot establish a missed diagnosis. A later report cannot establish a new referral, continuous treatment, or even that depression prompted the consultation. These tables do not link each person's service history to their recovery.

A [German randomised trial](https://pubmed.ncbi.nlm.nih.gov/38432236/) tested a narrower action. Giving screening feedback to the GP, to both GP and patient, or to neither produced no statistically significant difference in six-month PHQ-9 change (global p = 0.13). This leaves open the effects of specific care following recognition.

For an audit of a clinical alert, link the initial assessment to prior care, the action actually taken, and subsequent function and symptoms in the same people. Otherwise an increase in recognition can be counted as a success while its value to patients remains unknown.

## Verification

[Lean 4.36.0](HkRoute.lean) proves the excess identity and both subgroup inequalities for every compatible seven-cell table. [Python](hk_route.py) enumerates 994 and 518 compatible tables respectively, verifies attainability of each endpoint and optionally checks the counts against the original PMC4445136 JATS XML. These are possible aggregate histories, with no probability assigned to them. Both checks passed on the linked files. See also [how similar prevalence can conceal different patient lists](PAIRED_SCREEN.md).
