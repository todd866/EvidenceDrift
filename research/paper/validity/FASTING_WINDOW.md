# What did the fasting study count?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FFASTING_WINDOW.md). Please use public evidence only.

Working note, 29 December 2026 UTC. The mixed batch was rejected on PMC6314618. My original grade 3 was too strong. Prior checks explained apparent copies as repeat visits and sparse symptoms. They verified demographics and stay lengths. I retain their distinction between visits and people. The calculations below address a separate question and have no adjudicated verdict.

The [paper](https://doi.org/10.1371/journal.pone.0209353) reports 1,311 questionnaire returns. The only integer denominator up to 1,422 that reproduces all 20 self-reported symptom percentages in Table 2 is **1,131**. Gemini independently reached the same number from eight supplied cells. This could be a transposition or an unreported restriction. It does not establish which questionnaires were usable.

[Replay](fasting_window.py) reads S13 on the worker in temporary storage. There are 1,422 stay IDs, 1,375 patient codes, and 1,143 entries with at least one observed fasting day for each of the four symptoms below. Two repeated-code groups disagree on sex. The patient code is only a proxy. Both sheets agree on the counts using more than three positive days, excluding baseline.

| Symptom | Printed | Days 1–21 | One stay per code, all choices | Through blood_f_days |
|---|---:|---:|---:|---:|
| Sleep disturbance | 169 | 291 | 280–288 | 249 |
| Headache | 61 | 84 | 79–83 | 76 |
| Hunger | 77 | 118 | 117 | 101 |
| Muscle pain | 49 | 67 | 66–66 | 62 |

Missing values contribute no positive days. The alternative window uses the workbook field matching the published mean fasting lengths. The precise inclusion mask and possible symptom exclusions are unresolved. Mild self-reports are distinct from clinician-observed adverse events. No inference on serious adverse events or long-term safety follows.

## What later reviews say

Europe PMC CITES:30601864_MED returned 164 records. We selected 47 with PMC IDs and review or meta-analysis wording in title or publication type. In 45 joined full texts, 18 included 1,422 in the same paragraph or table row as a reference to this paper. Three explicitly describe one-year follow-up of 1,422 participants ([2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6471315/), [2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC7833363/), [2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10478605/)).

The study reports enrolment throughout 2016 and follow-up completion dates spanning January 2016 to December 2017. The [registry](https://drks.de/search/en/trial/DRKS00010111) describes selective postal surveys to 11 months after discharge. Those dates and plans do not establish one-year outcome measurements for all participants. The published blood comparisons were at the start and end of fasting. An outcome-specific one-year claim needs a separate denominator and measurement date.

## Other batch observations

The six verdicts were returned to the queue. No control labels or grades were altered. In the insulin study (PMC9506660), the last six cases match cases 11, 21, 31, 41, 51 and 61 over 277/312 fields including blanks. Four treatment codes differ. Dropping the tail changes crude hypoglycemia OR 17.67 to 19.76 and good control OR 2.59 to 2.59. Both remain below .001. In PMC4910981, including August 2008 restores three control ward-months and the printed 486 from 483. In PMC11603672, three studies of 24 explain 72 subject IDs across 1,961 repeated measurements. The oncology case remains in [its own audit](OUTCOME_REUSE.md). All participant scratch files were removed.
