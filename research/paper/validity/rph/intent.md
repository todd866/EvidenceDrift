# Who makes live birth the primary endpoint?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fintent.md). Please use public evidence only.

The query includes unrelated records. The [timing audit](first.md) reports both the search frame and the 459 records with reproductive outcome terms.

Across 623 completed randomised records returned by the ClinicalTrials.gov infertility query, industry and other lead sponsors listed live birth at similar frequencies. They differed in the priority assigned to it. Of the 20 industry records naming live birth, one listed it as primary. For other sponsors the corresponding count was 52 of 95.

| Current protocol title screen | Industry | Other |
|---|---:|---:|
| Live birth anywhere in primary or secondary titles | 20/98 (20.4%) | 95/525 (18.1%) |
| Live birth primary | 1/98 (1.0%) | 52/525 (9.9%) |
| Primary title also allowing ongoing or vital pregnancy, delivery or good birth | 14/98 (14.3%) | 84/525 (16.0%) |

The last row is an exploratory sensitivity to changing the question. Ongoing pregnancy can be recorded before birth. The broader measure erases most of the gap while changing what counts as success. For example, [NCT03738618](https://clinicaltrials.gov/study/NCT03738618) uses cumulative ongoing pregnancy. [NCT02305420](https://clinicaltrials.gov/study/NCT02305420) is the sole industry-labelled record matching the primary live-birth rule. Lead sponsor is a registry classification and does not identify all sources of support.

## The earlier association did not replicate on current protocol titles

The first [screen](birth_registry.md) used numerical results. Here the [query](intent_fetch.py) includes completed randomised trials with recorded completion in 2008–2022. Exactly 100 of the 623 IDs were in the previous 166-record sample. All 523 others had no posted results. The two samples therefore differ in ascertainment as well as endpoint source.

The [planned](intent_plan.md) comparison asks whether live birth is also listed among records mentioning clinical pregnancy. In the 523 new records this was **6/19 versus 49/154** (31.6% versus 31.8%). After standardisation to 11 shared strata, retaining 19 industry and 110 other trials, the difference was −5.93 points. The conditional test gave p = 1.00. In the 100 overlapping records it was 5/20 versus 3/12 (25% each) before adjustment. The earlier posted-results gap cannot support a general claim about sponsor preferences across trials.

## Sensitivity of the primary live-birth comparison

| Frame | Industry | Other | Both-sponsor overlap | Standardised difference in points | Conditional p |
|---|---:|---:|---:|---:|---:|
| All | 1/98 | 52/525 | 622/623 | −9.36 | .00186 |
| New records | 1/53 | 47/470 | 485/523 | −9.00 | .05598 |
| First submitted before start month | 0/31 | 24/152 | 130/183 | −12.16 | .05422 |
| Drug or biological intervention | 0/75 | 24/253 | 327/328 | −9.81 | .00261 |
| Reproductive title vocabulary | 1/71 | 52/388 | 458/459 | −12.62 | .00393 |

The full-frame primary comparisons and vocabulary checks are exploratory extensions. The condition search includes peripheral studies, so the last row requires an outcome title naming pregnancy, live birth, oocytes, ovulation, embryos, implantation or fertilisation. Even that screen cannot make all studies comparable. No adjustment for multiple testing was applied.

[Code](intent.py) bins trials by five-year completion period, drug or biological intervention and enrolment below 100, 100–299 or 300 and above. Missing enrolment has its own stratum. Within shared strata the risk differences are weighted by combined stratum sizes. The separate exact test convolves hypergeometric distributions given stratum margins and uses absolute deviation of the industry event count from its expectation. It does not test the weighted estimate directly. Exchangeability within strata is a working reference assumption. Trials can share sponsors and investigators. The test does not adjust for indication, study phase or common research programmes.

## What the registry cannot tell us here

[ClinicalTrials.gov](https://www.clinicaltrials.gov/submit-studies/prs-help/how-submit-results) distinguishes the protocol and results sections. The 623-row extract captures the current primary and secondary measure titles as indicators c and l, with primary specific to live birth. Early indicates submission in a month before the recorded start month. It cannot establish that today's endpoint was there at registration. The two combined clinical pregnancy and miscarriage titles were retained after inspection. Generic delivery and take-home baby labels were excluded from the strict definition.

To distinguish initial design from later revision, compare the first posted version, the last version before enrolment and the results-era record. A current secondary endpoint alone cannot tell us whether birth was demoted, added later or always secondary.

[Registry timing](first.md) checks the search scope, submission and posting dates, and repeated sponsors.
