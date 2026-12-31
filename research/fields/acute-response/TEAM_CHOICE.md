# When the clinical team and the model disagree about depression treatment

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTEAM_CHOICE.md). Please use public evidence only.

A Dutch trial came close to testing a question raised by [our dose audit](DOSE_PATH.md). Can clinicians recognise who will do better on which treatment? A team of four or five clinicians discussed cases and recommended cognitive therapy (CT) or interpersonal psychotherapy (IPT) before randomisation. Treatment allocation then created a comparison between patients who did and did not receive the team's choice.

[Van Bronswijk et al.](https://pubmed.ncbi.nlm.nih.gov/33049433/) found no overall symptom advantage for receiving the team's choice. For people the team steered toward IPT, the reported symptom comparison actually favoured CT. Matching a statistical recommendation was associated with better symptom scores. Neither method demonstrated a dropout advantage. This is evidence against assuming that clinical intuition always helps. It tests one team process and two therapies.

## The selection effect runs the other way

In the [article](https://dspace.library.uu.nl/bitstream/handle/1874/419675/1_s2.0_S0165032720328329_main.pdf?sequence=1), §3.1 describes people with a recorded recommendation as more likely to have recurrent depression. Table 1 puts 26 recurrent cases in one recommendation column and 22 in the other. Together those are **48 of 107 (44.9%)**. The other percentage in §3.1, 63.4%, fits exactly one count among the 41 without a record.

| Recommendation status | Recurrent | Other | Total |
|---|---:|---:|---:|
| Specific CT or IPT recommendation | 48 | 59 | 107 |
| No record | 26 | 15 | 41 |

The difference is **−18.55 percentage points**. Pearson χ² = 4.0821 on one degree of freedom, p = 0.0433, reproducing the published statistic and rounded p. This calculation uses 148 observations. The printed test labels n = 107. Three further people had a record but no preference. Even assigning all three recurrent depression and including them with the 107 preserves the direction.

Among the 148 compared, 64.9% of recurrent cases and 79.7% of other cases had a specific recommendation recorded. We cannot tell why records were missing. The difference describes selection into this analysis. It does not establish that teams found recurrent cases harder or that differential coverage changed the treatment comparison.

## Two more checks on the labels

* Section 2.3 gives 55 CT and 52 IPT alongside the recommendations. Each of five independent row calculations (sex, partner, employment, recurrence and other comorbidity) implies 53 CT and 54 IPT under the recommendation headings. Education counts sum to 53 and 54 too. The 55/52 split could describe treatments received. A cross-tabulation of allocation against recommendation would distinguish these quantities. The five rows describe the same participants.
* Weighting the two columns by 53 and 54 yields means of 39.61 years, 23.59 on work and social impairment and 11.95 for cognitive problems. These match the first values in §3.1 within rounding, assuming complete rows. The latter two exceed the comparison values of 20.4 and 9.6, despite prose describing lower scores. Age agrees with the prose.

These checks concern reporting. We have not re-estimated the treatment effects from individual records or established misconduct.

## Would handing the choice to the model help?

Of 151 randomised patients, 107 had a specific team choice and only 95 had both that choice and a post-treatment model recommendation (§2.5). The team committed before randomisation. Researchers built the models after trial completion and used internal cross-validation (§2.4). The trial randomised therapy. It did not randomise clinics to use a model or a team.

A [related external validation](https://pubmed.ncbi.nlm.nih.gov/32964809/) built models in two trials and transferred each to the other. Within-study standardised differences favouring a match were 0.57 and 0.20. Across trials they were 0.16 and 0.27, neither statistically significant. Both estimates still favour matching. This tests the broader method with refitted models and reuses the 151-person cohort. It gives no independent comparison against the original team.

A sharper test would freeze the model before enrolling a new cohort, record both recommendations and abstentions, then randomise therapy. Under equal randomisation with complete outcomes, give each rule twice the observed outcome when treatment matches and zero otherwise. In the difference between rules, agreements cancel. Each disagreement contributes twice the observed outcome with a sign determined by which rule matched. Average over everyone for the population comparison. Report disagreement frequency, uncertainty, functional outcomes and a fallback for abstentions. Unequal allocation needs probability weighting. This identity alone cannot fix missing outcomes or retrospective model selection.

[Lean 4.36.0](TeamChoice.lean) checks the rounding constraints, direction under all three abstentions and the equivalent signed-score cancellation identity. [Python](team_choice.py) checks the other rows and reconstructs the test from printed aggregates. Run `lean TeamChoice.lean` and `python3 team_choice.py` here. Source locations are §§2.3–2.5, §3.1 and Table 1, pp. 151–152, [doi:10.1016/j.jad.2020.09.135](https://doi.org/10.1016/j.jad.2020.09.135).
