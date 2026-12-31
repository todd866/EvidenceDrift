# How much of the Mayuge treatment gap changed with the interview?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMAYUGE.md). Please use public evidence only.

In a Ugandan depression trial, briefly explaining confidentiality, interviewer independence and the terms of incentives changed the measured advantage of therapy by about **one fifth**. The [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13855055/) reports this experiment alongside a much larger observational association. They answer different questions.

## Three comparisons that look similar

* **Two weeks, Table 6.** Facilitators were visible or nearby for 176 of 258 assessments. The adjusted PHQ-9 advantage for therapy was 16.43 points with them nearby and 6.59 without them. The 9.84-point interaction (95% CI 5.70–13.97) includes a 6.39-point shift in controls and 3.44 in treated participants in opposite directions. Presence was not randomized. Village differences and who was available could matter.
* **Three months, Table 4.** Interviewers now worked independently. Within each arm, participants were randomly assigned a reminder. Treated participants receiving it reported 2.01 points more symptoms, controls 0.24 more. The interaction was 1.77 (95% CI 0.17–3.36, p = .032). The adjusted therapy advantage with the prompt was 7.09 points. Adding the interaction gives about 8.86 without it. The ratio 1.77/8.86 describes the change in the point estimate. It cannot establish which answers were more accurate.
* **Three months, earlier analysis.** The [preprint](https://doi.org/10.64898/2026.07.01.26357066) combined previous facilitator absence and the later prompt in a comparison within the treated arm. The [funding review, Table 2](https://www.happierlivesinstitute.org/report/strongminds-2026-update) compared roughly 9.7 and 5.2 points against a common control, describing a near halving. Only the prompt was randomized. That comparison and the published interaction differ in exposure, controls and adjustment. Applying a universal 50% correction would conflate them.

## Did patients lose the benefit?

The raw therapy advantage fell from 13.27 to 7.78 points. **About 74% of that narrowing came from a lower control mean** (15.05 to 10.97). The therapy mean rose from 1.78 to 3.19. These are changes in the groups observed at each visit. The adjusted estimates in Table 3 are 13.22 and 7.78.

Can changes in who answered explain everything? Use only reported sample sizes, raw means rounded to two decimals and integer PHQ-9 scores from 0 to 27.

| Arm | Assigned | Two weeks | Three months | Possible change in total score among people observed twice |
|---|---:|---:|---:|---:|
| Enhanced usual care | 144 | 129 | 132 | −899 to −169 |
| Group therapy | 148 | 129 | 131 | −230 to +418 |

Controls contributed at least 1,941 points early and at most 1,448 later. At most 12 early respondents could disappear, taking at most 324 points with them. Even if every newcomer scored zero, the repeat respondents' total fell by at least 169. At least seven must have reported fewer symptoms.

In the therapy arm, the means alone allow every repeat respondent to have unchanged scores. For example, 124 repeat respondents could total 230 at both visits, five departing respondents total zero and seven incoming respondents total 188. This is an extreme mathematical example. It need not match other published summaries or actual attendance. A paired transition table would test it directly.

The control change cannot be explained entirely by turnover. The design still cannot partition it into changes in health, reporting and other influences. For a study of durability, preserve the interview conditions across visits and report paired change separately from the changing cross-sectional gap. For the later 100-village evaluation see the [rollout audit](UGANDA_CAPACITY.md).

[Lean](Mayuge.lean) checks the control bound and treatment arithmetic. [Python](mayuge.py) enumerates feasible overlaps and checks the synthetic example. Inputs were transcribed from public aggregates. No individual data were accessed.
