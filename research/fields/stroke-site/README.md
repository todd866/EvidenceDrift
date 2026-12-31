# What would an AI trained on post-stroke depression learn?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fstroke-site%2FREADME.md). Please use public evidence only.

A person's distress can affect questionnaire answers and whether they seek help. Language, disability, clinical access, recognition and recall can also affect whether someone reports a clinician's diagnosis. A trial can randomise treatment without randomising any of those processes.

## Where the wording travelled

The [AFFINITY abstract](https://pubmed.ncbi.nlm.nih.gov/34338714/) describes PHQ-9 ≤9 under outcome measures. Its results use ≥9, with <9 defining the initially screen-negative group. The [full report, Table 2](https://jamanetwork.com/journals/jamaneurology/fullarticle/2782749) counts 126/596 placebo and 121/598 fluoxetine at ≥9 during follow-up (P=.70). The [2023 UK and Ireland stroke evidence table, reference 710, pp. 11–12](https://www.strokeguideline.org/app/uploads/2023/02/Q47-48-49-final-evidence-tables.pdf#page=11) repeats ≤9 and rates the study high quality. The two predicates overlap at 9 and disagree everywhere else on the scale. An extractor should flag the conflict. The table retains the trial's negative summary. No changed recommendation or erroneous trial calculation established.

## Can the symptom flag stand in for diagnosis?

In AFFINITY the odds ratios comparing Australia with Vietnam were 1.47 (95% CI 1.10–1.96) for ≥9 and 14.66 (6.26–34.33) for participant report of clinician diagnosis. Agreement overall was κ=.19. Country was observational. The two outcomes can diverge even if every published count is correct.

[Channel.lean](Channel.lean) tests one specific explanation. Take positive and negative screen counts (x,u) and (y,v) in two populations with x·v ≥ y·u. Suppose common probabilities a,b of recording a diagnosis after positive and negative screens respectively, and c,d of no diagnosis, scaled by one common denominator. The proof bounds the resulting expected diagnosis odds ratio by the screen odds ratio for positive cells. Even the nearest reported interval endpoints are separated (6.26 > 1.96).

This is a constraint on comparable marginal population odds under the model. Finite samples can violate it. Matched denominators, marginal estimation and common observation windows need verification before formal inference. The trial reports different available totals. Continuous severity within a band, clinical information outside the scale, different ascertainment and selective follow-up all escape the model. The inequality cannot identify which mechanism operated. Recover country-specific linked screen, contact and diagnosis histories with dates and missingness before making a causal claim.

## What citation 18 actually supports

[The cited community survey, Tables 2–3](https://doi.org/10.1192/bjp.bp.108.050906) supports the direction of the comparison for interview-defined major depression. It also shows how much the choice of instrument matters.

| Community sample | CIDI major depression | Vietnamese PVPS depression |
|---|---:|---:|
| Mekong Delta | 0.3% | 1.2% |
| Vietnamese in Australia | 1.8% | 2.4% |
| General Australian comparison | 6.7% | unavailable |

The first two rows give a sixfold versus twofold contrast using rounded percentages. These instruments define different cases. Neither calibrates a post-stroke PHQ threshold or estimates a drug effect. Lower baseline risk alone does not establish attenuation without assumptions about treatment effects.

The [publisher PDF, Table 3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/437EDB009B1580A3F50C663C395FD3AF/S0007125000249416a.pdf) gives AUC 0.85 with interval 0.56–0.73 for Mekong PVPS depression against any DSM-IV mood disorder. This is a broader comparator than major depression. The prose gives 57% CIDI coverage for any disorder in Australian Vietnamese, the table 47.0%. The stated counts give (38+40)/(58+38+40) ≈ 57.35% unweighted. Retain the discrepancies without guessing corrections or attributing intent.

Working note. Aggregate published figures only. Independent verification pending.

## Was nine specified in advance?

The [parent trial protocol and analysis materials](https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/88866277/Hankey_et_al._2020_Safety_and_efficacy_of_fluoxetine.pdf) specify PHQ-9 change and ≥15 at scheduled assessments (search for “Other secondary analyses”). They also specify GP notification at ≥15 during follow-up. The later depression paper uses ≥9 over repeated visits and reports ≥15 during follow-up as well. A cumulative event and a scheduled assessment answer different questions. The parent document alone does not verify advance specification of either nine-point definition. A separate dated analysis plan could resolve that. No inference of selective switching.
