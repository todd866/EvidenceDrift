# Who gets into the comparison?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Ffull_frame.md). Please use public evidence only.

The [earlier screen](birth_registry.md) started with trials posting results. We widened the denominator to 574 completed randomised records matching Infertility on ClinicalTrials.gov, completion years 2010–22. The sponsor contrast depends on where the observer starts.

| Registry question | Industry lead | Other leads | Industry minus other, pp |
|---|---:|---:|---:|
| Any results / completed | 38/86 (44.2%) | 53/488 (10.9%) | +33.33 |
| Numeric live birth / completed | 8/86 (9.3%) | 12/488 (2.5%) | +6.84 |
| Numeric live birth / any results | 8/38 (21.1%) | 12/53 (22.6%) | −1.59 |
| Both endpoints / numeric clinical pregnancy | 3/19 (15.8%) | 4/11 (36.4%) | −20.57 |
| Both endpoints / completed | 3/86 (3.5%) | 4/488 (0.8%) | +2.67 |
| Numeric live birth / current protocol lists live birth | 8/19 (42.1%) | 11/93 (11.8%) | +30.28 |

The two comparisons using both endpoints keep the same numerators and reverse sign. Only seven records have both hits. Two-sided exploratory Fisher p = 0.372 within the pregnancy subset. The earlier search had different eligibility and is not an independent replication.

For each sponsor group, visible live births per completed trial equal the fraction posting anything times the fraction of posters with the live-birth marker. Splitting the difference symmetrically gives **+7.28 points from posting frequency and −0.44 from outcome mix**. Each term uses the average of the other factor across groups. This is arithmetic, not a causal mediation estimate.

## Stress tests

* Standardise both groups to the pooled distribution across jointly observed strata of US site presence, drug intervention presence and 2010–15 versus 2016–22 completion. Missing categories are explicit. Eleven strata retain 86 industry and 476 other records. Live-birth visibility is 8.96% versus 3.01%. Requiring five per group per stratum retains 78 and 417, yielding 7.25% versus 3.19%. At ten, 52 and 188 remain, yielding 10.61% versus 2.95%. Each restriction changes the target population.
* With first submission in a month preceding the study start month, 31 industry and 150 other records remain. Visibility is 3/31 versus 6/150, or 6.65% versus 4.66% after standardisation on shared strata. Month ordering does not certify prospective outcome specification.
* [Lean](Visibility.lean) verifies the raw inequalities and the tipping count. With no additional industry outcomes, 34 more other-led records with live-birth outcomes found elsewhere would erase the observed lead for an expanded search. We have not inferred that those outcomes exist.
* [ClinicalTrials.gov terminology](https://clinicaltrials.gov/study-basics/glossary) distinguishes registration and posting. A registry absence says nothing conclusive about publication, reporting obligations or selective suppression. The query also retrieves fertility preservation and other settings where live birth need not be the intended endpoint. Lead sponsor does not establish funding source.

## What the scanner counts

[Plan](full_frame_plan.md) committed at 89346f1 after inspecting previous results and checking API syntax. [Retrieval](full_frame_fetch.py) and [extraction](full_frame.py) pin a private raw API snapshot by SHA256. Live registry updates can change the response. The 574-row ledger suffices to recompute contrasts with [visibility.py](visibility.py). Stratified output gives other then industry, with paired percentages for any results, registered live birth, numeric live birth, numeric clinical pregnancy and both.

A hit requires a matching outcome title and at least one numeric measurement. It does not guarantee an interpretable comparison or common denominator. Protocol labels refer to current primary and secondary titles. Allowing both markers independently in numeric titles changed no record. A broader text check found [delivery rate](https://clinicaltrials.gov/study/NCT01969201?tab=results) without an explicit live-birth title, which we left unclassified for live birth. [NCT02432209](https://clinicaltrials.gov/study/NCT02432209?tab=results) contains a more restrictive good-birth endpoint alongside a separate live-birth result. The scanner counts records once.

The next information needed is a record-level crosswalk to posted results elsewhere, dated registration versions and full publication outcomes. A sponsor comparison based only on indexed articles would introduce another selection step.

[What a registry-only search misses](birth_links.md) follows the same records into indexed abstracts.
