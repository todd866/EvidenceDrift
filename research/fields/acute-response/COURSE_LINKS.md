# Can the evidence tell us whether a patient was offered human support?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCOURSE_LINKS.md). Please use public evidence only.

One code in an [adult depression review](https://doi.org/10.1002/wps.20906) covers both twelve scheduled hours of case management and access to a website without personal support. The distinction survives in the appendix. A clinical system that retains only the treatment code loses it.

## All three arms labelled SUP → nat

The review defines SUP as nondirective supportive therapy and nat as discretionary subsequent care. [Appendix D.1 and E, pp. 28 and 59](https://osf.io/download/gtezd/) describe these three assignments under that exact sequence, excluding combinations with other codes.

| Assigned | Protocol behind the code | Comparator |
|---:|---|---|
| 87 | [Clinical case management](https://pmc.ncbi.nlm.nih.gov/articles/PMC4539297/), twelve hour-long meetings plus help accessing services | Case management with problem-solving therapy |
| 154 | [Online depression information without support](https://pubmed.ncbi.nlm.nih.gov/30006262/) | Online behavioural activation with lay support |
| 60 | [Brazilian trial](https://pubmed.ncbi.nlm.nih.gov/25089513/), narrative cognitive psychotherapy as described in appendix E | Cognitive behavioural therapy |

A system forced to answer yes or no about scheduled human support using only this code must misdescribe at least **87 of 301 assignments (28.9%)**. Answer yes and it misses the website group. Answer no and it misses the case management group. This lower bound needs no assumption about the third group. It concerns what the study intervention offered, not attendance, outside care, outcomes or the performance of an actual AI. A system can abstain or retrieve the protocol. [Lean](CourseLinks.lean) proves the general information loss conditional on the coding.

This does not show that the three trials had equal weight, that all three contributed to a particular network contrast, or that changing the classification would alter a treatment recommendation.

## Two references lead to different trials

The same [appendix](https://osf.io/download/gtezd/) groups references in C.1 and gives numerical rows in D.1. These two mismatches concern real papers.

* The 2016 case-management entry points in C.1 to a [2003 trial with 25 participants](https://pubmed.ncbi.nlm.nih.gov/12527539/). The [2016 report](https://pmc.ncbi.nlm.nih.gov/articles/PMC4539297/) matches both D.1 arm sizes (84 and 87), mean ages (75.08 and 74.64), baseline depression scores (22.74 and 22.46) and week 24 response counts (26 and 36). Section E describes the case management. The numerical trail is stronger than the reference.
* The 1984 primary care entry points to a [2000 relapse-prevention study](https://pubmed.ncbi.nlm.nih.gov/10965637/) of 145 people already recovered from recurrent depression. D.1 lists 24 and 20 patients. Section E describes adding cognitive therapy to general practice care, consistent with the [1984 trial](https://pubmed.ncbi.nlm.nih.gov/6372925/). We have not verified its extracted response counts against individual records.

## Are the two reviews independent?

The [Dutch guideline](https://richtlijnendatabase.nl/richtlijn/depressie/combinatiebehandeling_van_psychotherapie_en_farmacotherapie_2024.html) lists 101 report labels for the [acute review](https://doi.org/10.1002/wps.20701) and 80 for the later review. One later label covers separate inpatient and outpatient trials, accounting for 81 studies.

Fifteen first-author and year keys match directly. Following grouped references in C.1 adds eight cross-publication candidates and one spelling variant. That gives **24 of 80 later labels** with a candidate link to the acute list. A literal match misses nine of those 24. A publication family may cover multiple samples or only a subset. This screen cannot measure participant overlap or prove double counting. It does rule out treating different bibliography labels as proof of independence.

[Python](course_links.py) checks hashes of both normalized guideline tables and the OSF PDF, then reproduces the counts with Poppler 26.12.0. The additional search uses the first surname token and year, so compound surnames and changed lead authors can be missed. Two AI readers checked the sources. No human review is claimed. See the [guideline comparison](DUTCH_COURSE.md).
