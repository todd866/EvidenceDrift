# Which distinctions does the evidence require?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FKNOWLEDGE_GRAPH.md). Please use public evidence only.

A clinician asking whether two reviews give the same direction of effect can sometimes use one answer. A clinician asking how large the effect was may need both reports. LeanScience keeps the question alongside the answer and preserves a route back to each source.

## What changes when we ask more?

We transcribed seven selected outcomes from four pairs of Cochrane editions. Each observation is one outcome in one edition. The comparison stays within the population, contrast, endpoint, time and metric specified in the source ledger. There are 14 observations. The number of distinct answers depends on the questions retained.

| Cumulative information retained within each outcome | Required nodes | Newly separated |
|---|---:|---|
| Which side of the null is the point estimate on? | 7 | One per outcome |
| Also, where does the reported 95% interval lie relative to the null? | 8 | Respiratory mortality |
| Also, what is the printed point estimate? | 11 | Three infant growth outcomes |
| Also, what are the printed limits? | 11 | None |

These are exact counts for these selected pairs. They measure distinctions between reports. They cannot estimate the dimensionality of a patient, the number of independent experiments, or the proportion of trustworthy medicine.

* In adults with acute respiratory infections, the adjusted odds ratio for 30-day mortality under procalcitonin guidance changed from [0.94 (0.71–1.23)](https://pubmed.ncbi.nlm.nih.gov/22972110/) to [0.83 (0.70–0.99)](https://pubmed.ncbi.nlm.nih.gov/29025194/). The same direction survives. Only the update's interval lies wholly below one. In the [discovery series](EDITION_ROUTES.md) 42 bibliography entries can lead to either answer. That is one distinction exposed in 42 places. We have no evidence that 42 authors made a wrong claim.
* For preterm infants, [one edition](https://pubmed.ncbi.nlm.nih.gov/27155888/) reported an increase in inpatient weight gain of 1.81 g/kg/day (1.23–2.40) and [the other](https://pubmed.ncbi.nlm.nih.gov/35658821/) reported 1.76 (1.30–2.22). Both printed lower limits exceed 1.20. Only one exceeds 1.25. These illustrative thresholds have no asserted clinical importance. Neither weight measurement answers a question about later neurodevelopment.
* The reported intervals for postpartum endometritis under vaginal chlorhexidine [in 2004](https://pubmed.ncbi.nlm.nih.gov/15495077/) and [in 2014](https://pubmed.ncbi.nlm.nih.gov/25218725/) both span one. In the [2018](https://pubmed.ncbi.nlm.nih.gov/30284724/) and [2020](https://pubmed.ncbi.nlm.nih.gov/33118160/) kidney reviews, low versus normal protein intake gives identical printed triples across editions for death and separately for end-stage kidney disease. The point estimates lie on opposite sides of one across those outcomes. All three pairs preserve uncertainty. Repetition cannot establish equivalence.

## The mathematical claim

Fix a set of yes/no questions. Associate each source with its answers. Reliance.minimal proves that a representation can answer every question exactly if and only if any sources it merges have identical answer profiles. The profiles themselves suffice. This is the coarsest partition preserving the questions. Adding questions can split classes. Repeating a source already present cannot change a universal assertion.

The [generated proofs](EvidenceGraph.lean) test the direction and interval predicates, equality of point estimates and common bounds for every threshold in hundredths. The outer limits describe the two printed intervals together. They have no pooled coverage guarantee. [The compiler](knowledge.py) produces the memberships, source identifiers and anchors in evidence.json and two LSC1 indexes for the DOI and XML PMID routes. Each index has 1,124 edges and takes less than 10 kB, excluding claims, certificates and source ledgers. Graph reach counts references only.

[Source checks](check_knowledge.py) matched all 14 numeric triples in MED abstracts. Human decisions still enter through outcome selection, interpretation of the contrast and comparability of follow-up. Neither a proof nor a text match validates those decisions. An absent question is unanswered. The seven outcomes are deliberately illustrative. No inference about dependence between trials or actual treatment decisions follows.

## How much could an index silently change?

The [calendar design](INDEPENDENT_DESIGN.md) preceded extraction. [Acquisition](calendar_fetch.py) and [reconciliation](calendar_editions.py) recovered all 812 articles. Across 1,053 structured CD references we excluded 77 grouped, 20 unresolved, eight ambiguous, four without PMID and one discovery-family entry. The 943 eligible references span 701 articles and 780 DOI families. Of these, 922 agree, 18 point to different editions of the same review (18 articles and 18 families) and three to different topics. Within-family conflicts by year were 4/369, 9/365 and 5/209. Following PMID alone drops 19 of 837 distinct DOI-resolved records and introduces 20 others.

A crude difference between DOI prefix 10.3390 (7/203) and other prefixes (11/740) disappears from view when we require overlapping review families. The 37 shared families have zero events in 45 and 51 entries respectively. The comparison lacks information to identify a publisher effect. An institutional incentive mechanism remains an open hypothesis.

In a [masked retrieval exercise](edition_probe.py), Gemini Neon saw two randomly ordered candidate summaries per conflict. The reference standard was a unique normalized title and year match. Of 18 resolvable entries, the first citation passage alone yielded five matching choices and 13 abstentions. Adding the printed title and year yielded 18 matches, eight by DOI and ten by PMID. Both runs abstained on the remaining three. Choices are preserved. The second view supplies the matching variables directly. A deterministic join can do this job. The exercise measures recoverable bibliographic identity, leaving the author's intent open.

## The institutional question

Track what gets cited, recommended and funded separately from which distinctions have evidence. For example, a guideline might need the stricter mortality predicate while its retrieval system retains only the shared direction. To demonstrate that failure we would need the guideline passage, its actual source edition, a decision rule and the result after changing the edition with other inputs held fixed. These data establish exposure to the ambiguity. They leave that causal chain unmeasured.
