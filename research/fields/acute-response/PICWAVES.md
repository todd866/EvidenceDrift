# What became of the patients in the largest depression remission study?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPICWAVES.md). Please use public evidence only.

Partners in Care contributes **54.9% of the statistical weight** in our [reconstruction of the US depression screening review's remission result](SCREENBRIDGE.md) and 83.9% in its general-adult subgroup. The follow-ups give a practice considering this programme three different pieces of information. A benefit was still detectable at 57 months. At nine years neither main three-arm comparison reached significance. Some patients also reported concerns about the social consequences of a psychiatric history.

## What was randomised?

[Wells and colleagues](https://jamanetwork.com/journals/jama/fullarticle/192281) screened 27,332 people and enrolled 1,356 with depressive symptoms, including people without a history of depressive disorder. Clinics received mailed guidelines or a programme supporting medication management or psychotherapy. Both programmes included staff training and support. Patients could choose their treatment. Assignment to a clinic offering medication support does not identify the effect of taking an antidepressant.

| Reconstructed remission odds ratio | With Wells | Without Wells |
|---|---:|---:|
| All populations | 1.58 (1.23–2.02) | 1.68 (1.08–2.59) |
| General adults | 1.52 (1.41–1.63) | 1.56 (0.81–3.00) |

Higher odds favour the programmes. The point estimates barely move. Much of the apparent precision for general adults depends on this one study and on the interval method. Even retaining Wells, the modified Knapp–Hartung interval for general adults spans 0.93–2.49. These are sensitivity analyses using rounded estimates, REML and Knapp–Hartung intervals from [the earlier extraction](../selection/SCREENMIX.md). They cannot recover individual treatment effects.

## What changed over time?

* At [57 months](https://pubmed.ncbi.nlm.nih.gov/15066896/), the combined programmes reduced the estimated proportion with probable depressive disorder by 6.6 percentage points relative to usual care (p = .04). The investigators also reported variation by ethnicity and programme.
* At [nine years, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2614007/), adjusted psychological wellbeing scores were 64.91 under usual care, 60.74 under medication support and 61.87 under therapy support. Higher is better. Overall p values were .11 for wellbeing and .71 for unmet need. The medication-support comparison against usual care was exploratory under the paper's own rule. Its printed t of −2.02 with 42 degrees of freedom allows a two-sided p between .0493 and .0503 under ordinary rounding. The precise side of .05 carries little information here.
* A [second analysis of the same trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC3668788/) found less concern about friends learning of depression under therapy support versus usual care (OR 0.66, 95% CI 0.48–0.90). Medication support versus usual care was associated with more concern about obtaining new insurance if a psychiatrist visit became known (OR 1.68, 1.13–2.51). These are reported concerns in the US setting of that period. They cannot establish insurance denials or quantify overall social harm.

A combined comparison on probable disorder over six months and separate programme comparisons on wellbeing over the preceding month cannot establish a reversal. A [longitudinal model](https://pubmed.ncbi.nlm.nih.gov/18162859/) also explored stressful life events as a pathway. Clinic allocation was randomised. The subsequent life events were observational.

## How many people supplied the whole trajectory?

The nine-year paper reports 805 responses. That gives **74.0%** of 1,088 eligible, **63.4%** of the 1,269 living enrollees to whom results were extrapolated, and **59.4%** of the original 1,356. The authors used weights and nested multiple imputation. They describe different predictors of nonresponse across arms.

Survey completions at baseline, 12, 24 and 57 months and nine years were 1,187, 1,126, 1,159, 991 and 805. The authors explicitly restricted the 57-month survey to 24-month respondents. What can those counts alone establish?

| Assumption | Responded at 57 months and nine years | Responded at all five waves |
|---|---:|---:|
| Only the stated 57-month restriction | 440–805 | 41–805 |
| If nine-year respondents also had to complete 24 months | 637–805 | 238–805 |

The first lower bound is 991 + 805 − 1,356. Everyone in that overlap already completed 24 months. Missing baseline and 12-month surveys can account for at most another 169 and 230 distinct people. The second row uses 1,159 as the common frame for the two late surveys. These are feasible extremes using those margins alone, not estimates of actual overlap. Additional tracing rules could narrow them. Survey completion does not imply every item was answered.

The [Lean proof](PicWaves.lean) checks the lower bounds given the count constraints. The [calculation](picwaves.py) constructs synthetic memberships attaining both extremes, checks the printed statistic and refits the short-term estimates. Inputs are published aggregates transcribed from the linked reports. The useful missing table would link response patterns by arm to a common outcome over time. Even perfect overlap would leave the change of outcome unresolved.
