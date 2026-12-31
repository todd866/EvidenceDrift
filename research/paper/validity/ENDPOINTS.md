# What did the abstract actually compare?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FENDPOINTS.md). Please use public evidence only.

A reader following registry references found a candidate numerical primary result in **79 of 1,000 sampled treatment trials**. In one checked example the numbers compared hospitals recruiting participants. They could answer a feasibility question, but could not tell a patient which treatment worked better.

We sampled 200 trials per year from [29,005 completed treatment trials](FRAME.md). Following registry references to a PubMed abstract containing the identifier and indexed as a randomised trial retained 268 trials and 382 papers. We sent each pair separately to Gemini 4 Neon on Hetzner. It saw the current first primary measure, timing, identifying fields, article title, abstract and indexing metadata. We withheld registry results status and other reader judgments. The [aggregation plan](ENDPOINT_PLAN.md) followed a [pilot](READING.md) during accrual. This is an exploratory search evaluation. We did not verify original registration or exhaust the literature.

## Retrieval

| Reading | Papers | Trials with at least one such reading |
|---|---:|---:|
| Exact | 79 | 79 |
| Partial | 144 | 138 with partial and no exact |
| Different analysis | 139 | — |
| Unclear | 20 | — |

All 79 exact readings had an abstract substring of at most 40 words containing a digit. This guard verifies transcription and could also accept a sample size. Among trials with one listed primary measure 63/175 received an exact label, compared with 16/93 with several. Registry postings were present for 38/79 exact labels. The other 41 illustrate the cost of restricting retrieval to postings.

Year weighting estimates that this route found an exact label for **7.90%** of the frame (approximate 95% interval 6.26–9.54%). Allow partial evidence and it reaches 21.67% (19.15–24.18%). Counting either an exact label or any [posted comparative primary interval](POSTED.md) gives 13.39% (11.32–15.47%). These intervals measure sampling variation alone. The 732 trials outside this route contribute zero to retrieval yield. Their publication and clinical status are unresolved. The [reverse search](RECOVERY.md) recovered additional trials.

Of 56 trials with multiple papers, selecting one uniformly per trial gives an expected 9.89 exact labels. Selecting by title and abstract term overlap gives 15. Reading every linked abstract gives 24. The last step gains 16.1 percentage points over term overlap (paired trial bootstrap 95% interval 7.1–26.8). The ranking target is the model's label. Extra papers also create more opportunities for false matches.

## Source checks

The selection fixed four trials per set. One trial appeared twice, leaving 11 trials and 15 unique paper links including the four term-based choices. We read the current registered fields and indexed abstracts with model decisions visible. This check measures neither sensitivity nor specificity. Original labels remain in the ledger.

### Four exact readings

* [Huntington disease](https://clinicaltrials.gov/study/NCT04102579). The [paper](https://pubmed.ncbi.nlm.nih.gov/37210099/) matches the baseline average and the average at weeks 10 and 12. Chorea scores changed by −4.6 versus −1.4.
* [Multiple sclerosis](https://clinicaltrials.gov/study/NCT05242133). The [96-week relapse rates](https://pubmed.ncbi.nlm.nih.gov/39217809/) were 0.05 versus 0.11. The report describes a per-protocol analysis including time contributed by withdrawn participants. The short registry field cannot certify that population.
* [Distal radius fractures](https://clinicaltrials.gov/study/NCT03868696). The [six-month feasibility trial](https://pubmed.ncbi.nlm.nih.gov/37890981/) recruited 48 of 120 eligible people. Rates of 0.3 and 1.8 per week refer to sites. Retain the numerical feasibility endpoint and exclude it from any treatment comparison.
* [BROCADE3](https://clinicaltrials.gov/study/NCT02163694?tab=results). At the same April 2019 cutoff the [paper](https://pubmed.ncbi.nlm.nih.gov/32861273/) reports progression-free survival of 14.5 versus 12.6 months, HR 0.71 (0.57–0.88). The registry gives 14.6 versus 12.6, HR 0.728 (0.590–0.900). Both give 337 and 172 participants. The hazard ratios differ beyond ordinary rounding. Different stratification, censoring or data versions remain possible. The direction agrees. A matched endpoint does not guarantee the same estimate.

### Four partial readings

* [Paediatric diarrhoea](https://clinicaltrials.gov/study/NCT03005821). The [article](https://pubmed.ncbi.nlm.nih.gov/33407547/) describes the duration comparison qualitatively. The numerical day-three frequency ratio answers a different question from days until resolution within 14 days.
* [Regional anaesthesia](https://clinicaltrials.gov/study/NCT04871061). The registered pain assessments are five and twenty minutes after the respective interventions. The [abstract](https://pubmed.ncbi.nlm.nih.gov/37715173/) gives a positioning p-value without the required timed arm scores.
* [Orthodontic anchorage](https://clinicaltrials.gov/study/NCT02644811). The [abstract](https://pubmed.ncbi.nlm.nih.gov/30477773/) gives 2.4 mm loss for one group during closure. The other group's 1.2 mm refers to the preceding phase. Lack of significance during closure does not supply a zero.
* [Bone density](https://clinicaltrials.gov/study/NCT02426840). At 48 weeks the [raw median changes](https://pubmed.ncbi.nlm.nih.gov/34125899/) were +0.07 versus +0.09 g/cm², while median z-score changes were +0.4 versus +0.1. A reader accepting two arm summaries could promote this label. The reported between-group p = 0.02 refers to z-scores. Preserve both scales and distinguish paired summaries from an estimated treatment contrast.

### Four exact readings missed by term overlap

| Trial | Numerical report | What the search selected instead |
|---|---|---|
| [BROCADE3](https://clinicaltrials.gov/study/NCT02163694) | [509 participants](https://pubmed.ncbi.nlm.nih.gov/32861273/) as above | [First-line subset](https://pubmed.ncbi.nlm.nih.gov/34243076/) of 413 with medians of 16.6 and 13.1 months |
| [Maternal depression](https://clinicaltrials.gov/study/NCT02658994) | [36-month PHQ-9](https://pubmed.ncbi.nlm.nih.gov/32828167/) standardised difference −0.13 (−0.33 to 0.07) | [Protocol](https://pubmed.ncbi.nlm.nih.gov/27608926/) describing planned follow-up |
| [Sleep apnoea](https://clinicaltrials.gov/study/NCT03765294) | [Night five](https://pubmed.ncbi.nlm.nih.gov/33305817/) apnoea–hypopnoea index difference 0.74 events/hour (90% interval −1.43 to 2.92) | [Further analyses](https://pubmed.ncbi.nlm.nih.gov/35306405/) including event counts and duration |
| [Atopic dermatitis](https://clinicaltrials.gov/study/NCT03745651) | [Study 2 at week eight](https://pubmed.ncbi.nlm.nih.gov/33957195/) success proportions 39.0% and 51.3% versus 7.6% | [Adolescents pooled across studies](https://pubmed.ncbi.nlm.nih.gov/38698175/), with 50.6% versus 14.0% for one dose comparison |

The useful unit for a clinical system is a contrast attached to a population, comparator, scale and time. A correct trial identifier and a literal numerical passage can still leave any of those unresolved.

[Scoring](endpoint_summary.py) · [Ledger builder](endpoint_ledger.py) · [Tests](test_endpoint_summary.py) · [Sponsor mix](SELECTION.md)
