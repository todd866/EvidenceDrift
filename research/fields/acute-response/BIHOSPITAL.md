# Whose survival did the fluoxetine study measure?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBIHOSPITAL.md). Please use public evidence only.

[Bi et al.](https://doi.org/10.1016/j.celrep.2021.109957) report longer survival among ten fluoxetine users in a claims cohort enriched for glioblastoma. The Discussion explains that the records came from **patients who died in hospital**. The Methods measure time from diagnosis to hospital death. [Table S5](https://pmc-oa-opendata.s3.amazonaws.com/PMC8856626.1/NIHMS1753649-supplement-3.pdf#page=41) explicitly labels the endpoint inpatient mortality.

There is a difference between following everyone from diagnosis and selecting people by where they eventually died. Even a perfectly recorded time of death in the second group leaves open what happened to patients who died elsewhere or survived follow-up. Time-dependent prescription modelling addresses when exposure began. Matching age, sex and comorbidity cannot by itself recover the missing trajectories.

## Two estimates from the same ten people

| Source | Fluoxetine | Comparators | Adjusted death HR (95% CI) |
|---|---:|---:|---:|
| Tables S3 and S5, full comparison | 10 | 182 | 0.42 (0.20–0.88) |
| Tables S4 and S6, matched | 10 | 20 | 0.33 (0.13–0.86) |

[Ge et al.](https://doi.org/10.1093/noajnl/vdae181) describe the 192-person contrast in their study table but use the matched estimate in Figure 3A. They discuss selection by insurance and say everyone was under 65. [Tables S3–S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC8856626.1/NIHMS1753649-supplement-3.pdf#page=39) give maximum ages of 71 for fluoxetine, 80 for the full controls and 68 for matched controls. Even the smaller comparison contradicts the stated age restriction.

[Sun et al.](https://doi.org/10.1093/noajnl/vdaf075) use three full-cohort drug comparisons in Figure 3. They flag serious confounding risk. The 56 people exposed to any of the three drugs account for 10 + 13 + 38 = 61 drug memberships. If those columns exhaust the union, **three to five people appear in more than one exposure column**, in addition to reuse of the control pool. This does not imply concurrent prescriptions. Neither review's main text explains how inpatient-death selection affects generalisation.

## Which choice matters more?

We refitted the glioblastoma SSRI subgroup in each review using its plotted log hazard ratios and standard errors. The middle columns keep only the specified fluoxetine comparison from Bi. Other papers stay fixed.

| Review | As plotted | Matched only | Full only | Without Bi, HR (95% CI) |
|---|---:|---:|---:|---:|
| Ge, DerSimonian–Laird | 1.05 | 1.05 | 1.08 | 1.42 (0.58–3.48) |
| Sun, REML | 1.09 | 1.04 | 1.07 | 1.41 (0.56–3.59) |

All eight normal intervals include one. Excluding Bi leaves the same three papers in both reviews (Caudill, Edström and Otto-Meyer). Agreement between the rows is largely shared evidence. Exclusion changes the drug mix too, so this is an influence analysis, not an estimate of selection bias. These data establish neither harm nor benefit from starting fluoxetine.

## What would establish the direction?

[The Lean result](HospitalDeath.lean) considers a fixed survival horizon with equal target arm sizes and equal numbers observed per arm. If the selected groups have a and b survivors and each arm has u unobserved people, the first arm retains a strict lead under **every** completion exactly when a > b + u. If more people are missing than observed per arm, either ordering is possible for the same observations.

This is a counting result. The actual arms are unequal, u is unknown, and a hazard ratio is not a survivor count. The theorem illustrates the missing information without assigning a bias direction. A [US study of primary brain tumours](https://pubmed.ncbi.nlm.nih.gov/35527286/) found place of death varied with marital status and education. Its population cannot supply the missing denominators here.

A useful replication would start with all eligible diagnoses and link vital status across places of death. Compare the same time-dependent model before and after restricting to hospital deaths. Report exclusions, follow-up and the numbers dying elsewhere by exposure history.

[Aggregate checker](bihospital.py) pins the public sources and uses the [previous pooling implementation](ssripool.py). Tables and figures were read manually. No claims records were accessed. The separate [Mendeley methods file](https://doi.org/10.17632/5gww3pgbj3.1) returned HTTP 403, so the extraction pipeline could not be independently checked.
