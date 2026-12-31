# Holding the recipients of a decision fixed

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FOVERLAP_PLAN.md). Please use public evidence only.

Exploratory purposive panel. Baseline schemas, missing counts, several aggregate results and previous IST studies known. No trial estimates for the joint cells inspected before this plan. No search for an optimal subgroup. No prevalence claim about papers.

For each dataset retain the exact denominator of each of eight binary profiles in both arms. Compare the information in event totals, each one-factor event breakdown, every pairwise event breakdown, then the observed cell counts. Bound the arm 1 minus arm 0 crude event proportion exactly. Main outcome is both strict signs compatible on a common support of at least ten records per arm per profile. Show all positive denominators and at least 25 as sensitivities. Count all three two-factor collapses separately under their one-factor summaries. Report frequencies of profile contrasts opposite to the aggregate. Compare minimum movement and widths. Preserve ties and cases where marginals suffice. Follow-up and censoring stay outside the count experiment.

* colon, etype 2, Lev+5FU vs Obs, recorded death, age >=65, sex=1, obstruction.
* pbc, trt 1 vs 2 only, recorded death, age >=50, bilirubin >=2, hepatomegaly.
* veteran, trt 2 vs 1, death, age >=60, Karnofsky >=60, prior code 10.
* cgd0, treat 1 vs 0, first infection recorded, age >=12, inherit=1, propylac=1.
* udca, trt 1 vs 0, death or transplant date present, stage=1, bilirubin >=2, risk score >=5, omit missing.
* gbsg, hormone 1 vs 0, recurrence or death, meno=1, nodes >=4, size >=30.
* retinopathy, treated vs untreated eye, vision loss, juvenile, risk >=10, age >=30. Paired eye data, no independence assumed.
* IST, aspirin Y vs N, ID14 death, age >=75, sex F, consciousness other than F. Separately inspect six-month death/dependency among known outcomes.

Use integer programming checked against a direct alternating shift solution for the last missing interaction and exhaustive small cases. Examine cohorts independently, count IST once. Data processed in memory, only publish group summaries.
