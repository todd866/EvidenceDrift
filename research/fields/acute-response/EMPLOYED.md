# A trial about functioning had more power to detect symptom change

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEMPLOYED.md). Please use public evidence only.

Study 3151A1-4415 followed employed adults with major depression for 12 weeks on desvenlafaxine 50 mg/day or placebo. The [registry](https://clinicaltrials.gov/study/NCT00824291?tab=results) names functional outcome in its official title. The [sponsor synopsis, pp. 4–5](https://benmeg.com/archives/rxarchives.org/desvenlafaxine%20%28Pristiq%29/3151A1-4415_online.pdf#page=4) required a significant primary symptom result followed by a significant disability result to declare functional efficacy. It estimated about 90% power for the former and 62% for the desired disability difference before multiplicity adjustment, less afterwards. These are the sponsor's design calculations. They do not give the probability that treatment works.

## What changes the conclusion?

Adjusted advantage over placebo at week 12 in scale points, with reported p in parentheses. HAM-D-17 measures depressive symptoms. The Sheehan Disability Scale (SDS) asks about disruption at work, socially and at home.

Population and outcome | Last observation carried forward | Observed cases | Repeated measures
---|---:|---:|---:
Full treated group, symptoms | 2.12 (.002) | 2.01 (.006) | 2.00 (.005)
Full treated group, disability | 1.33 (.067) | 1.44 (.060) | 1.38 (.061)
Baseline HAM-D ≥20, symptoms | 2.58 (.002) | 2.17 (.019) | 2.27 (.010)
Baseline HAM-D ≥20, disability | 2.06 (.017) | 2.04 (.029) | 2.06 (.019)

The three methods agree within each population. For the full group, the registry's disability interval runs from −0.09 to 2.76 points. It allows little difference or some benefit. The synopsis calls the evidence very strong in its results discussion while explicitly acknowledging the missed threshold in its conclusion. The [trial article](https://pubmed.ncbi.nlm.nih.gov/21869698/) discloses the miss and uses more tentative language.

The predefined higher-severity analysis retained 310 of 427 treated participants (208/285 and 102/142). Its nominal results cannot establish a treatment-by-severity interaction or rescue the full-group claim. The analyses overlap. Counting them as independent votes would exaggerate precision. The synopsis reports ten further randomisations in error with no treatment, explaining the registry's 437 enrolled. Only 338 completed (231/285 and 107/142). More placebo patients withdrew proportionally, unlike the pattern for very early departures in [309](METHODS.md). The time windows differ.

## What a clinical evidence system must preserve

The [eight-study pooled analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC6676643/) lists 4415 and reports favourable categorical shifts in individual SDS domains at week eight. It adds other cohorts and asks a different question. It shares a source trial with the 12-week total-score estimate. Even improvement in each domain across a group leaves open whether the same people improved across domains.

A decision about job retention requires actual employment follow-up. A decision about simultaneous relief and restored function requires linked outcomes in the same people, including after stopping. Neither follows from the two adjusted means. This study enrolled people already working at least 20 hours a week and cannot answer whether starting treatment helps unemployed people return to work.

[Registry check](employed.py) verifies participant flow and the two full-group carried-forward estimates and p-values. Other estimates are transcribed from the synopsis. [Lean](Employed.lean) checks the nominal gate on those inputs and gives a general four-cell construction preserving two binary marginal counts while changing joint recovery. The construction is illustrative. No patient records were reconstructed.

Pending independent review.

[What happens when the same patients are linked across outcomes?](LINKED.md)
