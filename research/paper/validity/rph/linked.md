# When a registry result link points to a different experiment

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Flinked.md). Please use public evidence only.

Of 48 ClinicalTrials.gov references labelled RESULT with PubMed identifiers in our [459-record screen](first.md), **19 were published before the linked study started**. All 19 precede even the earliest day compatible with the reported start. They cannot be treated as outcome reports of those later enrolments under the recorded dates. This small, selected set of manually classified links differs sharply from automatically derived links. The counts describe references, not 48 independent trials.

## Did anyone publish results before registration?

Twenty-one links across 11 registrations predate both submission and posting. Nineteen fail the start-date check above, including a [2011 paper](https://pubmed.ncbi.nlm.nih.gov/21496800/) on an earlier intervention linked to an [online programme starting in 2015](https://clinicaltrials.gov/study/NCT03343405). The other two fail independent identity checks.

* [NCT00976651](https://clinicaltrials.gov/study/NCT00976651) enrolled 30. Its [linked pilot](https://pubmed.ncbi.nlm.nih.gov/19617207/) reports two groups of 35 and explicitly names **NCT00750100**.
* [NCT01367912](https://clinicaltrials.gov/study/NCT01367912) compares progesterone alone with early or late estradiol. Its [linked paper](https://pubmed.ncbi.nlm.nih.gov/21067858/) compares three estradiol doses in 285 participants. The intervention arms answer a different question.

No candidate in this screen establishes that the registered trial's results were published before posting. Of the 31 studies with a RESULT PMID, ten lose every such link after these checks. A count of studies with at least one candidate from that route falls from 31 to 21. Remaining links are unverified. Other routes can still supply the relevant publication. Incorrect classification of a reference does not establish misconduct.

## Keep separate edges for protocols and results

| Discovery route | Study–paper pairs | Studies | Before start | Before primary completion |
|---|---:|---:|---:|---:|
| RESULT with PMID | 48 | 31 | 19 | 22 |
| DERIVED with PMID | 291 | 185 | 1 | 15 |
| Exact trial ID in Europe PMC title or abstract | 251 | 161 | 1 | 13 |
| Union | 360 | 210 | 20 | 37 |

The one pre-start DERIVED and TEXT match is the same [PRECiSE protocol](https://pubmed.ncbi.nlm.nih.gov/32000803/), which explicitly plans live birth per retrieval. A rule deleting every pre-start reference would erase useful evidence. The [trial](https://clinicaltrials.gov/study/NCT03764865) currently records a March 2021 start. The January 2020 paper predates that recorded date. It cannot independently verify when recruitment began.

Among 13 pre-completion text links we identified eight protocol or design papers. Manual review compared the main outcome concepts, without assuming identical denominators, follow-up or analysis sets.

| PMID | Current trial | Finding |
|---|---|---|
| [22873367](https://pubmed.ncbi.nlm.nih.gov/22873367/) | [inSIGHT](https://clinicaltrials.gov/study/NCT01242852) | Title says ongoing pregnancy. Protocol and registry description both require live birth within 18 months. |
| [26635965](https://pubmed.ncbi.nlm.nih.gov/26635965/) | [Obesity-Fertility](https://clinicaltrials.gov/study/NCT01483612) | Live birth in both |
| [25296654](https://pubmed.ncbi.nlm.nih.gov/25296654/) | [DHEA](https://clinicaltrials.gov/study/NCT01572025) | Oocyte yield and feasibility in the registry. Abstract insufficient for full priority check. |
| [26141305](https://pubmed.ncbi.nlm.nih.gov/26141305/) | [Pergoveris](https://clinicaltrials.gov/study/NCT02047227) | Retrieved oocytes in both |
| [27855085](https://pubmed.ncbi.nlm.nih.gov/27855085/) | [Acupuncture](https://clinicaltrials.gov/study/NCT02491320) | Live birth in both |
| [32456614](https://pubmed.ncbi.nlm.nih.gov/32456614/) | [Lifestyle](https://clinicaltrials.gov/study/NCT02961907) | Clinical pregnancy in registry. Abstract does not settle endpoint hierarchy. |
| [30937394](https://pubmed.ncbi.nlm.nih.gov/30937394/) | [ICSI](https://clinicaltrials.gov/study/NCT03428919) | Ongoing pregnancy resulting in live birth in both |
| [32000803](https://pubmed.ncbi.nlm.nih.gov/32000803/) | [PRECiSE](https://clinicaltrials.gov/study/NCT03764865) | Live birth in both |

A post hoc [description check](linked_titles.py) found six more primary measures mentioning live birth outside the title. Two use it as one way to confirm pregnancy. Counting all six as mentions changes the industry comparison from 1/71 versus 52/388 to 2/71 versus 57/388. A mention alone cannot verify the primary endpoint. Earlier public protocols supply evidence about plans, not original registry versions.

## Scope of the linkage

[Plan](linked_plan.md) · [registry collector](linked_refs.py) · [Europe PMC collector](linked_fetch.py) · [matcher](linked.py) · dated edges. The routes overlap. Each study and literature identifier appears once. First-of-month publication dates were widened to the month and January 1 dates to the year to guard against imputation. A less-than sign means publication strictly earlier than the named milestone. Missing or overlapping intervals remain unresolved. Six RESULT citations without a PMID were outside the planned PMID route. The title and abstract screen misses identifiers mentioned only in full text. No claim of complete ascertainment follows from zero confirmed pre-registration results.

[Five additional condition searches](crosslinks.md) test whether the chronology problem recurs outside the discovery records.
