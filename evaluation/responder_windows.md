# Did the same patients stay better?

In a trial of digital hypnotherapy for irritable bowel syndrome, 30.9% responded near the end of treatment and 30.4% responded just afterwards. **The published margins are compatible with one person changing status. They are also compatible with 111 people changing status.**

The [trial abstract](https://pubmed.ncbi.nlm.nih.gov/37391055/) gives all three comparisons below. A system that retrieves every number still lacks the one piece of information needed to tell those stories apart.

## Three questions about the same symptom

The trial compared gut-directed hypnotherapy with digital muscle relaxation. Of 378 randomised, 362 entered the efficacy analysis. The [protocol, §9.4.2](https://cdn.clinicaltrials.gov/large-docs/19/NCT04133519/Prot_SAP_000.pdf#page=57) specified two requirements for success four weeks after the course ended. The adjusted test had to give p < .05 and the pooled proportions had to differ by at least ten percentage points. With 181 per arm the second condition requires at least 19 extra responders [`tenPoints`](../lean/ResponderWindow.lean#L40).

| Pain response window | Hypnotherapy | Relaxation | Gap in points | Registry p |
|---|---:|---:|---:|---:|
| Weeks 13–16, primary | 55 (30.4%) | 49 (27.1%) | +3.31 | .5352 |
| Weeks 9–12, still on treatment | 56 (30.9%) | 39 (21.5%) | +9.39 | .0232 |
| Weeks 1–12, weekly rule | 53 (29.3%) | 34 (18.8%) | +10.50 | .0254 |

The [registry](https://clinicaltrials.gov/study/NCT04133519?tab=results) reports primary counts and all three tests. The on-treatment counts are unique integer reconstructions from rounded rates **assuming the same 181 per arm**. Gaps use counts. The first two windows require at least 30% improvement in average pain from baseline. The third requires more than 30% improvement in at least half the treatment weeks, per the registry. It changes the rule as well as the window. The p values are nominal here. We have no joint test of the difference between windows.

The primary result cleared neither bar. The final on-treatment window cleared the statistical bar and fell two responders short of the primary magnitude benchmark. That benchmark applied formally only to the primary window. A 30% improvement for an individual and a ten-point difference between arms answer separate questions.

## What each institution kept

* The [2021 clearance letter and sponsor summary](https://www.accessdata.fda.gov/cdrh_docs/pdf21/K211463.pdf#page=7) record a substantial-equivalence decision and disclose the primary miss. The sponsor describes clinically significant separation during treatment. Clearance preceded the 2023 publication.
* The [patient instructions, p. 17](https://static1.squarespace.com/static/65e66e5fb3414e73f822458e/t/6604201a8429320ad3bd4488/1711546398080/IFU-001-Regulora-Instructions-for-Use-IFUv8.pdf#page=17) give all three pairs of rates and distinguish statistical separation during treatment from the result afterwards.
* [Louisiana Blue policy 00756, p. 15](https://www.lablue.com/-/media/Medical%20Policies/2021/12/12/19/50/Digital%20Health%20Therapies%20for%20Substance%20Abuse%2000756%2020211213_accessible%20pdf.pdf#page=15) reports the primary comparison at p=.54 and calls for further investigation. Its Regulora paragraph gives neither on-treatment comparison. Table 1 lists “No” for the device in the medical necessity column.

These documents give different weight to symptom relief during treatment and persistence afterwards. Their contents alone cannot tell us what determined clearance, coverage or an individual prescription.

## The missing transition table

Assume the same people receive binary labels in weeks 9–12 and 13–16 using a consistent missing-data rule. If a responded early, b late and x both, the four counts are x, a−x, b−x and 181−a−b+x. Each must be nonnegative. This condition is sufficient too [`sharp`](../lean/ResponderWindow.lean#L7).

| Compatible assignment | Both windows, hypnotherapy | Both windows, relaxation | Difference in points |
|---|---:|---:|---:|
| Lowest difference | 0 | 39 | −21.55 |
| Highest difference | 55 | 0 | +30.39 |
| Lowest with nonnegative association in each arm | 18 | 39 | −11.60 |
| Highest with that assumption | 55 | 11 | +24.31 |

Lean verifies every integer difference in each interval is attainable [`persistentGap`](../lean/ResponderWindow.lean#L13), [`associatedGap`](../lean/ResponderWindow.lean#L24). The extra assumption requires observed overlap at least as high as under independence within each arm. It still leaves both signs possible. Between 1 and 111 hypnotherapy participants and between 10 and 88 controls can switch status [`switches`](../lean/ResponderWindow.lean#L35).

These are logical bounds conditional on reconstructed counts. They say nothing about the relative likelihood of the tables. Response in both blocks allows symptoms between assessments. It also differs from an individual causal benefit. The protocol allows missing observations and discusses imputation. If the denominators or labels differ, reconstruct the common cohort first.

**What to publish:** two extra counts, one per arm, of people meeting the rule in both windows, together with the common denominator and treatment of missing diaries. That would determine both transition tables without releasing patient records. [How often do abstracts quantify both outcomes?](within_trial.md)
