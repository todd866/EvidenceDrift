# When the results paper predates the trial

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcrosslinks.md). Please use public evidence only.

In 195 of 1,405 registrations, every PMID labelled RESULT predates the recorded trial start. For 71 of those 195, an automatic link supplies a later paper worth checking. A search restricted to the results field can therefore retrieve background literature and miss the trial report in the same record.

[COLCOVID](https://clinicaltrials.gov/study/NCT04328480) illustrates both errors. Its RESULT link is a [16 March 2020 commentary](https://pubmed.ncbi.nlm.nih.gov/32192578/) on cytokine storm. The trial began on 17 April. The automatic DERIVED link goes to the [randomised trial report](https://pubmed.ncbi.nlm.nih.gov/34964849/), which names the registration. This example was selected after inspection.

## Replication

The [plan](crosslinks_plan.md) specified five overlapping ClinicalTrials.gov searches for completed randomised studies with a RESULT reference and completion in 2008–2022. Search labels are unvalidated. The 1,477 hits yielded 1,448 registrations, none shared with the [623 discovery records](linked.md). Of these, 43 lacked a RESULT PMID. The table counts only RESULT links with PMIDs.

| Search | Early links / links | Affected trials / trials | All links early |
|---|---:|---:|---:|
| Hypertension | 278/731 | 57/249 | 44 |
| Depression | 248/817 | 53/317 | 37 |
| Type 2 diabetes | 271/1,197 | 56/476 | 43 |
| Breast cancer | 252/724 | 45/265 | 34 |
| COVID-19 | 263/374 | 55/125 | 46 |
| Deduplicated | 1,267/3,765 | 257/1,405 | 195 |

The 1,267 links concern 1,242 distinct papers out of 3,576. Weighting each trial equally reduces the early fraction from 33.7% to 16.3%. Excluding trials with more than five links leaves 323/1,940 early links across 170 of 1,258 trials. Requiring a difference of at least two calendar years leaves 1,004 early links.

The two planned extremes illustrate why counting links matters. [One registration](https://clinicaltrials.gov/study/NCT02748330) had 57 early links including a [1990 paper](https://pubmed.ncbi.nlm.nih.gov/2203564/). A [2013 trial](https://clinicaltrials.gov/study/NCT02263352) linked only to a [1970 paper](https://pubmed.ncbi.nlm.nih.gov/5275715/).

Among 575 registrations with automatic links, only one of 2,062 pairs (1,750 papers) was early, a [protocol](https://pubmed.ncbi.nlm.nih.gov/30121611/) for [NCT03404882](https://clinicaltrials.gov/study/NCT03404882). Among 561 registrations with both routes, 90 had early links on RESULT alone, one on both and zero on DERIVED alone. No pair carried both labels. These routes have different selection mechanisms. Timing cannot establish which retrieves more genuine outcome reports.

## How to use this check

The [registry definition](https://www.clinicaltrials.gov/policy/protocol-definitions) asks whether the reference reports results from this study. Preserve the original field and flag chronologically impossible outcome attribution for review. Keep the paper available as possible background or protocol. Verify the trial identity, population, intervention and reported outcomes before counting a later candidate.

The [collector](crosslinks_fetch.py) retrieved Europe PMC MED records for 5,313 of 5,319 PMIDs. The [checker](crosslinks.py) uses [date windows](linked.py), widening first-day publication dates to a month and January 1 to a year. Missing or overlapping dates stay in denominators as unknown (15 RESULT, six DERIVED). [Lean](LinkRole.lean) proves that outcome chronology is impossible exactly when the latest possible publication precedes the earliest possible start, conditional on those windows. Metadata errors remain possible. The 5,827 pairs establish neither misconduct nor downstream use in clinical guidance.
