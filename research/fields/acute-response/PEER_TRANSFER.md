# What reaches an alcohol-treatment guideline and a machine-readable database?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPEER_TRANSFER.md). Please use public evidence only.

## A documented transfer assumption

The [Dutch guideline on alcohol-use disorder, 1 February 2024](https://richtlijnendatabase.nl/richtlijn/stoornissen_in_het_gebruik_van_alcohol_2023/interventies_gericht_op_maatschappelijk_en_persoonlijk_herstel.html) reproduces White's recovery and empowerment results, including both CIs, study counts and sample sizes (593 and 519). [Earlier checks](PEER_SYNTHESIS.md) identify the impossible recovery SD and baseline activation values beneath those estimates. The [ENRICH programme summary](https://www.ncbi.nlm.nih.gov/books/NBK598294/) also reports them as results of its review. These are not additional trials.

Recommendation 4 allows considering certified peer workers alongside established care for patients with alcohol-use disorder. It names WRAP and Herstellen doe je zelf. Recommendation 9 extends the chapter's recommendations to young people, older adults and pregnant patients. The panel expressly assumes transfer from severe mental illness and distinguishes personal recovery from improvement in the alcohol disorder. Its programme sections report no directly relevant substance-use studies identified for these two courses. The general peer-support section also considers evidence in substance use. White alone neither supplies the entire rationale nor establishes a drinking outcome. No recommendation reversal is demonstrated.

### What does using less care mean?

The guideline's active-comparator WRAP example comes from [Cook 2013](https://www.center4healthandsdc.org/uploads/7/1/1/4/71142589/cook_et_al_2013_impact_of_wrap_on_service_use_prj_36_4_250.pdf). Pages 252–255 describe a count of 19 service categories used in the preceding six months and a separate count currently perceived as needed. The former fell from 10.3 to 7.1 versus 9.4 to 7.8. Repeated contacts within a category contribute no extra points. [Lean](PeerClock.lean) exhibits equal reductions in breadth alongside opposite changes in total contacts.

Both groups improved on symptoms and perceived recovery according to an analysis whose numbers are not shown. That cannot exclude a clinically important disadvantage relative to the comparator. Directional one-sided interaction p values for total categories used and needed (.0238 and .0187) remain below .05 if doubled. Three significant subcategory interactions (.0415, .0353, .0395) do not. This distinction leaves the reported overall direction intact. The trial does not establish reduced costs, fewer visits or equivalent safety.

## Separate route into an AI evidence search

[MetaPsy peer support](https://docs.metapsy.org/databases/peer-support/) declares the [standard format](https://docs.metapsy.org/data-preparation/format/), which defines time_weeks as weeks after randomization. [Version 23.0.3](https://doi.org/10.5281/zenodo.7688050) and the [checked repository revision](https://github.com/metapsy-project/data-peer-support-interventions/blob/46236f9ea35edf5415d0f5c8fb4bde014a1ab921/data.csv) had identical CSV bytes in their Git trees. [Python](peer_clock.py) pins the hash and checks nine selected row fingerprints. All 66 rows across 28 study labels satisfy time_weeks ≤ 12. A literal filter therefore selects the entire extract.

| CSV ID | Recorded weeks | Source visit matching the row |
|---|---:|---|
| 4–5 | 8 | [Castelein, T8](https://pure.rug.nl/ws/files/6719354/Castelein_2008_Acta_Psychiatr_Scand.pdf#page=6), eight months, quality of life and confidence |
| 29–31 | 4 | [CORE, Table 8](https://njl-admin.nihr.ac.uk/document/download/2028902#page=72), four months, symptoms, loneliness and recovery |
| 59–60 | 6 | [Salzer, Table 2](https://www.academia.edu/142945559/Effectiveness_of_peer_delivered_Center_for_Independent_Living_supports_for_individuals_with_psychiatric_disabilities_A_randomized_controlled_trial), six months, quality of life and recovery |
| 65–66 | 3 | [van Gestel-Timmermans, Table 2a](https://pure.uvt.nl/ws/portalfiles/portal/1330478/van_Gestel_recovery_15-06-2011.pdf#page=67), three months, quality of life and empowerment |

At least seven of 66 rows (10.6%) match visits beyond 12 weeks even granting 28 days per month. The three-month nominal visit is excluded from that lower bound. Rows are dependent and selected for source availability, so this is neither a field prevalence estimate nor an instruction to multiply all dates by a constant. No claim that a deployed model uses this filter.

### One trial, two clocks and two denominators

[CORE flow diagram](https://njl-admin.nihr.ac.uk/document/download/2028902#page=71) gives 173 and 171 four-month interviews. MetaPsy uses those counts for loneliness, but 218 and 216 for the other two outcomes. The latter match the 12-month administrative follow-up exactly. They exceed interview capacity by 90 if treated as observed responses. These rows use four-month values and supply no explanation of imputation. For the recovery mean difference of 2, holding the printed SDs fixed, the independent-group interval changes from −1.01 to 5.01 to −1.38 to 5.38 using interview counts. Neither is the trial's adjusted analysis. The loneliness source reports medians and IQRs, so matching locations there does not establish raw means.

This is a different visit from White's 18-month extraction. MetaPsy did not carry the SD of 70 into this row. A claim graph should retain outcome, visit, unit, ascertainment, eligible respondents, actual respondents and analysis method independently. The distinction between a linked record and an interview matters even when both belong to the same patient.

[Can the serious mental illness functional subgroup be reproduced?](SMIT.md)

[Do the two guideline estimates survive a change in interval method?](SALZER_REVIEWS.md)

[Which peer services were actually compared?](PEER_VERSIONS.md)
