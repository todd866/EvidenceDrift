# Who recovered and kept working?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FJOB_TIME.md). Please use public evidence only.

[Wang et al., Tables 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2859667/) randomised 604 workers to telephone outreach and care management or usual care. This is a different intervention from drug augmentation. Respondents reported employment and hours. Recovery means QIDS-SR ≤5. Employment means holding any job at follow-up. Neither uninterrupted work nor retention by the original employer follows.

## The same odds ratio answers two questions

[Published Table 3](https://jamanetwork.com/journals/jama/fullarticle/208957) reports employment at six months of 96.1% versus 90.1% (adjusted OR 2.5, p=.007) and at twelve months of 92.6% versus 88.0% (OR 1.7, p=.07). Constraining the effect to be common across visits gives OR 1.7, p=.02. The [abstract](https://pubmed.ncbi.nlm.nih.gov/17895456/) labels pooling. The Results prose places twelve-month percentages next to language of significance. A [clinician summary](https://clinician.nejm.org/treating-depressed-workers-improves-work-productivity-JP200709250000001) explicitly calls twelve-month retention significant. An [Institute for Work & Health review, PDF p 89](https://www.iwh.on.ca/sites/iwh/files/iwh/reports/iwh_sys_review_depression_in_workplace_2011.pdf#page=89) correctly separates the visits. A difference between p values does not establish waning efficacy.

The twelve-month composite advantage of 3.3 effective hours per week (p=.008) is a separate result. It weights hours in the previous week by self-rated performance and assigns zero to people without work. Hours among employed participants alone differed by an adjusted 2.1 (p=.09). The people still employed may differ between arms after treatment. The authors discuss this selection issue.

## What the percentages force

Reported recovery was 18.2% versus 12.6% at six months and 26.2% versus 17.7% at twelve. Treat the four reported rates per arm as margins of one distribution per arm. These are estimates using weighting and multiple imputation. They are not raw patient counts. The arms had 44 and 30 missing twelve-month interviews respectively.

| Joint event | Outreach % | Usual care % | Difference in percentage points |
|---|---:|---:|---:|
| Employed at both visits |88.7–92.6|78.1–88.0|+0.7 to +14.5|
| Employed and recovered at twelve months |18.8–26.2|5.7–17.7|+1.1 to +20.5|
| Employed at both visits and recovered at twelve months |14.9–26.2|0–17.7|−2.8 to +26.2|
| Employed and recovered at both visits |0–18.2|0–12.6|−12.6 to +18.2|

At twelve months only 7.4% in outreach lacked a job. Even putting all of them among the 26.2% recovered leaves 18.8% both employed and recovered. At most 17.7% in usual care could meet both. Add the six-month employment requirement and up to another 3.9 points can drop out of the outreach intersection.

[Python](job_time.py) constructs complete four-event tables attaining each endpoint separately using nested events for maximum overlap and consecutive complements for minimum overlap. [Lean](JobTime.lean) checks that the one-visit advantage survives rounding (at least 0.95 points) and verifies both orderings after adding earlier employment. These sharp bounds use only the four displayed margins. They omit sampling and imputation uncertainty and do not establish a statistically significant joint effect. They cannot identify which individuals benefited causally.

A release of the sixteen cross-classified cells per arm with appropriate disclosure control and uncertainty across imputations would settle the descriptive overlap. Employment spells and reasons for leaving are still needed for continuity. A person moving voluntarily to education and a person dismissed after relapse can both contribute zero effective work hours.

[How robust is a directly reported combined remission result?](LEV_JOINT.md)
