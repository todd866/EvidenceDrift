# How far does an abstract travel?

The [paired outcome screen](within_trial.md) selected 46 trials with 102 indexed reports. On 29 December 2026 UTC, Europe PMC linked 43 of those trials to **1,487 distinct PubMed records** indexed as systematic reviews, meta-analyses or guidelines. There were 1,747 trial–document pairs. Counting papers and counting trials gives different answers even at the first step.

## Where the trail is visible

We prioritised the 11 trials with numerical coverage of just one selected outcome plus the one unresolved trial. We kept both directions of the reporting difference. A document citing multiple reports of the same trial enters once for that trial.

| Stage | Trial–document pairs |
|---|---:|
| Indexed citation link | 208 |
| Full text retrieved and identity checked | 109 |
| At least one matching trial reference by DOI or PMID | 108 |
| Citation located in the document | 106 |
| Citation located in a table row | 28 |

Of the 99 pairs without a verified copy, 85 lacked a PMC identifier and 14 had no usable copy through our retrieval routes. One trial accounts for 151 of the 208 links. This is a targeted audit with substantial concentration and uneven access.

**Eleven of the 109** accessible pairs included references to more than one report of the same trial. A review can legitimately use one publication for design and another for long-term follow-up. To establish duplicated weight, we need the analysis rows, overlap in participants and time windows, and the rule the synthesis used for dependent estimates. These eleven are candidates for that test.

The [citation search](endpoint_links.py) combines report identifiers before querying. [Path tracing](endpoint_paths.py) checks full-text identities, separates bibliographic matches from in-text locations and keeps unmatched documents in the denominator. The [table reader](evidence_slots.py) separately counts printed entries, distinct reference pointers and trial labels in three-column JATS evidence inventories. Reusing one reference in two design categories can be legitimate. It can also send the reader to the wrong paper. Confirm the design against the original methods.

## A different kind of repetition

In a [separate surgical trial](../findings/ST-195.md), 99 populated laboratory rows reduce to 31 profiles. Every one appears under both treatment assignments. The primary handling result survives because it uses a different column. This is why the audit follows a particular measurement into a particular result. A paper-level warning alone cannot tell a reviewer which evidence remains usable.
