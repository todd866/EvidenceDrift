# What reaches a prescriber when every trial is published?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FROLE_LABEL.md). Please use public evidence only.

For levomilnacipran, [Turner's file](https://doi.org/10.1371/journal.pmed.1003886.s012) classifies five trials as published consistently with regulatory assessments. Four were positive and one negative. [US prescribing information, version 33, section 14](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=f371258d-91b3-4b6a-ac99-434a1964c3af) gives three acute studies in Table 6. We matched the entire vector of active and placebo MADRS changes to the four US registry records. The other positive trial was international. The label is an efficacy summary and does not claim to enumerate the programme.

| Registry | Table 6 | Dose mg/day | Symptom p | Disability p |
|---|---|---|---|---|
| [MD-01](https://clinicaltrials.gov/study/NCT00969709?tab=results) | 1 | 40 / 80 / 120 | .0186 / .0038 / .0005 | .1687 / .0151 / .0141 |
| [MD-10](https://clinicaltrials.gov/study/NCT01377194?tab=results) | 2 | 40 / 80 | .0027 / .0043 | .0459 / .0028 |
| [MD-03](https://clinicaltrials.gov/study/NCT01034462?tab=results) | 3 | 40–120 | .0051 | .0010 |
| [MD-02](https://clinicaltrials.gov/study/NCT00969150?tab=results) | absent | 40–120 | .2492 | .5625 |

Registry p-values share controls within trials. The label reports superiority on disability in prose and tabulates symptoms. Every included study has at least one disability contrast below .05. The first study's 40 mg symptom result cannot be carried across to its disability result. Comparing threshold crossings alone establishes no difference between outcomes or doses.

## What counted as function?

All four registry records give identical arm denominators for symptoms and disability. [MD-03 Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4047313/) separates 429 in the symptom analysis population, 407 baseline disability scores, 371 carried-forward disability records and 312 week-eight disability observations. Its disability difference of −2.632 and p=.0010 match the registry. A repeated-measures model may use earlier observations. None of these sources supports describing 429 complete week-eight disability observations.

The MD-03 primary analysis group list references placebo alone even though the estimate −3.095 and its confidence limits match the two-arm contrast in Table 2. [The check](role_label.py) records this exception. It reads ClinicalTrials.gov v2 JSON, DailyMed SPL XML and Turner S1, and pins the manually read Table 2 image.

## What would make this an ethical finding?

In 42's account of personal code, a public signal can omit a distinction the person can already make. Here the [work score](WORK_ROLE.md) can be absent and the [dimensions of the average](ROLE_SHIFT.md) can change. A further causal claim requires an institutional decision that responds to the score and changes the person's options. Compare patients with similar symptom and role scores who regained a valued choice, lost a choice, or became safer through a restriction they endorsed. Record who chose the goal, alternatives offered, ability to refuse, consequences for others and whether restrictions were lifted when the reason passed. These trial summaries cannot distinguish those paths.
