# Did the peer programme prevent hospital admissions?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPEER_WARD.md). Please use public evidence only.

The [MGH Centre summary, Figure 1](https://www.mghcoe.com/benefits-of-peer-support-what-can-the-data-tell-us/) labels the result as hospital readmission in both prose and caption. Its [chart](https://www.mghcoe.com/wp-content/uploads/2020/05/Screen-Shot-2020-05-11-at-10.53.31-AM-768x451.png) correctly names acute care. Those 29% and 38% are the [CORE Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6083437/) percentages for return to any acute service, including crisis resolution teams, crisis houses and acute day care alongside inpatient wards. The evidence supports fewer acute returns. These figures alone cannot establish fewer hospital admissions.

## What would settle the sign?

Count people returning only to non-ward acute services over the year, including all contacts for each person. Someone who later entered a ward belongs in the ward group even if their first contact was at home. Let x be this non-ward-only count in control and y in the programme. Ward risks are (83−x)/216 and (64−y)/218 respectively.

[Lean](PeerWard.lean) proves that the programme has a higher observed ward risk exactly when x exceeds y by at least 20. The only tie has zero ward returns in both arms. Two hypothetical allocations show the boundary.

| Non-ward only, control / programme | Ward, control / programme | Ward risk difference, control minus programme |
|---|---|---:|
|30 / 11|53 / 53|+0.225 percentage points|
|31 / 11|52 / 53|−0.238 percentage points|

The **observed acute totals are identical** across these examples. [Exhaustive check](peer_ward.py) also assigns acute outcome status to all seven missing observations, using randomised denominators 220 and 221. The reversal threshold then ranges from 17 to 24 people in the completed groups. This is an identification check, with no probability assigned to any missing split. Obtain two arm-level counts of people with any ward admission to resolve the observed direction.

## What reached the guideline?

The [Ontario nursing guideline, recommendations 5.1 and 5.2, reference 95](https://rnao.ca/media/6184/download?inline=#page=76) uses CORE under navigation and peer support. The harms passage changes from readmission to hospital readmission. CORE reports 55 acute readmissions among 71 serious adverse events monitored through the four-month interview. These are events, distinct from 147 people returning over one year. The report does not establish all 55 as ward events. Both sections refer to the same safety assessment.

The peer recommendation is conditional with very low certainty. It explicitly reports no evidence for its 30-day readmission endpoint. It cites satisfaction, for which CORE found an adjusted difference of 1.96 (1.03 to 2.89) at four months and 0.98 (−0.50 to 2.46) at eighteen months. There is no demonstrated duplicate pooling or reversal of advice.

The [NIHR summary](https://evidence.nihr.ac.uk/alert/peer-support-may-reduce-readmissions-following-mental-health-crises/) preserves acute care for the main result. Its 13 versus 19 days and rate ratio 0.90 come from the post-hoc exclusion of remaining days in the original episode. The Table 2 total-days ratio is 1.01. Both intervals include one.

[ENRICH Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776565/) directly counts psychiatric inpatient returns (136/287 versus 146/291) after inpatient discharge. That different population and endpoint cannot supply CORE's missing split. A synthesis needs the service setting, index episode, follow-up window, event versus person unit and source trial identifier before combining results.

[All three guideline studies and the later randomised test of Welcome Basket](PEER_PANEL.md)
