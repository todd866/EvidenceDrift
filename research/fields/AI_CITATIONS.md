# When faster symptom improvement becomes faster remission

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2FAI_CITATIONS.md). Please use public evidence only.

[Responsible and innovative AI for mental health care](https://doi.org/10.1038/s44277-026-00068-x),
paragraph 38 in the archived [PMC XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC13493768.1/PMC13493768.1.xml),
attributes “a faster time to remission” to AID-ME, reference 44.
The reference exists. Both PMID and DOI resolve to the correct trial.
The outcome changes in transit.

* The [plan](https://assets-eu.researchsquare.com/files/rs-4587945/v1/527225be51ecf7eab766c104.pdf)
  measures time from treatment start to the first assessment meeting remission,
  with censoring for people who never meet it.
* The [preprint](https://assets-eu.researchsquare.com/files/rs-4587945/v1/e4f34137-2495-4bbf-b7e7-bdb2a9b33d64.pdf)
  says the planned Cox analysis was replaced after no controls remitted.
  The replacement divides improvement in MADRS score by weeks in treatment.
* The [journal abstract](https://pubmed.ncbi.nlm.nih.gov/40875536/) gives the same
  1.26 versus 0.37 for speed of improvement. It separately reports remission
  at exit. The full final article and any additional time analysis remain
  unverified. Those two reported results do not establish the citing claim.
  A valid analysis of first events could change this assessment.

[Lean](aidme/Timing.lean) checks an example at weeks 4, 8 and 12. Starting
at 25, both 10 → 9 → 8 and 19 → 13 → 8 end with the same remission and
average slope. Their first observed remissions occur eight weeks apart.
A third trajectory 17 → 10 → 14 crosses between them and leaves remission.
These are synthetic trajectories, not inferred trial records. Even without a
relapse, the first two cannot be distinguished by their endpoints. The
reversal example permits relapse and makes no claim about actual controls.

## Comparisons that preserve distinctions

[This review](https://doi.org/10.1016/j.xjmad.2026.100181) describes PETRUSHKA's
preferences and prescribing support together, reports AID-ME remission in
analyzed participants and restricts its interpretation to supervised care.
It still leaves the incremental contribution of drug ranking open.
[This paper](https://doi.org/10.1177/02698811221116928) explicitly separates
PReDicT's anxiety signal from its inconclusive depression result.

## Coverage

The snapshot records Europe PMC citation links retrieved
2026-12-30 UTC. Each line gives seed PMID, citing ID, PMCID if present and
retrieval status. The last line totals by seed. No author search was used.

| Trial | Links | Direct paragraph links | XML without direct paragraph link | No XML retrieved |
|---|---:|---:|---:|---:|
| PReDicT | 40 | 23 | 3 | 14 |
| AID-ME | 11 | 7 | 1 | 3 |
| PETRUSHKA | 11 | 3 | 0 | 8 |

There were 60 distinct records, including three preprints. Two records
cited two seeds each. Of 36 distinct PMC identifiers, 35 supplied version-one
XML. Four links need manual inspection for ranges, tables or other formats.
[Retrieval](ai_citations.py) detects links. [Source checks](check_timing.py)
bind the flagged wording and its antecedents to three file hashes.
The examples were selected after screening. The 33 paragraph links are
neither 33 independent studies nor a denominator for an error rate.
Independent review is pending.
