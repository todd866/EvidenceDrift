# Which papers carried a warning before retraction?

A journal can issue an expression of concern while it investigates a paper. To see what a reader could have known, we opened a [January 2025 archive of PubMed](https://zenodo.org/records/14616021) and followed the same papers into [February 2026](https://zenodo.org/records/18537780).

**Of 2,027 papers with a concern and no retraction in January, 69 gained a retraction link by February 2026 (3.4%).** Looking in the other direction, the same 69 accounted for **1.35% of the 5,109 papers that gained a retraction link**. A system that watched only papers with an earlier concern would have missed 5,040 of them.

Those numbers measure changes in the index. A publisher can retract a paper over the independence of peer review without finding an error in the data. A concern can also be resolved in the paper's favour, remain open, or go unrecorded.

## What happens in the same journal?

We built a second comparison using current PubMed records. For each paper with a newly indexed concern, we looked for a nearby paper in the same journal and publication year with no concern or retraction recorded by the cutoff. We kept papers that were later retracted eligible as controls. The outcome was a linked retraction notice created in PubMed during the following calendar year.

| Concern window | All eligible papers with a concern | Pairs | Retractions among paired papers with a concern | Retractions among controls | Retractions among unpaired papers with a concern |
|---|---:|---:|---:|---:|---:|
| 2 Jan–31 Dec 2024 | 664 | 467 | 22 (4.7%) | 0 | 5 of 197 |
| 1 Jan–31 Dec 2023 | 359 | 280 | 10 (3.6%) | 1 (0.4%) | 8 of 79 |

No pair had two retractions. In 2024 the 467 pairs spanned 147 journals, with 97 pairs in the largest. Omitting each journal in turn left a difference of 3.13 to 5.95 percentage points. For 2023 the range was 2.87 to 4.95 points. These ranges measure sensitivity to a journal. We did not estimate sampling uncertainty. A journal may investigate many papers together.

### Were the links there at the time?

Current records can acquire links after their creation. We checked the exact notice and paper identifiers in the frozen archives. The January file contained the concern link and no retraction for 659 of the 664 papers, including **all 27** with a subsequent 2025 notice. The [September 2024 file](https://zenodo.org/records/13760352) already contained 19 of those 27 warning links.

The January archive was released on 8 January, eight days after the study cutoff. Restricting the 2024 pairs to warnings confirmed there and controls still free of both links left 462 pairs. Over the longer interval to 9 February 2026, **24 versus 0** gained a retraction link. This check uses today's records to select pairs. The opening comparison uses only the two frozen files, with no such selection.

## Which warnings entered the second registry?

An [earlier audit](warnings.md) started with Retraction Watch. Here we started with PubMed. Of the 664 eligible 2024 papers, 663 had distinct usable DOIs. The [end-2024 Retraction Watch file](https://gitlab.com/crossref/retraction-watch-data/-/tree/7ea070f9a42a41e6eaebad25345659521d5ee9ce) had a qualifying warning for 175 of those papers. None of these 175 gained a PubMed retraction notice during 2025. We followed the other 488 through [eight editions](retraction_archive.txt), including papers still absent at the end.

| Among the 488 missing from the baseline list | Qualifying warning in the December 2026 edition |
|---|---:|
| PubMed retraction notice created in 2025 | 10 of 27 (37.0%) |
| No such notice in 2025 | 19 of 461 (4.1%) |

Searching the earlier registry for any concern date by either original DOI or PMID still found **0 of the 27**. All 27 had DOIs. Two papers in the other group had a concern outside the qualifying list. [Crossref describes](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/) coverage of concerns as less comprehensive than coverage of retractions.

Only eight journals contributed papers to both rows. Within that restricted set, coverage was 3 of 15 versus 3 of 69. The first fraction was higher in two journals, tied in five and lower in one. The pooled difference cannot tell us how much comes from journal mix, indexing delays or the way investigators discover earlier notices.

**Why this matters for an AI audit.** Among those 488 papers, 27 (5.5%) had the outcome. Among the 29 that a later edition would add to the warning list, 10 (34.5%) had it. The prediction rule never changed. Changing which warnings the evaluator could see changed the apparent success rate.

## How the comparison was made

* The [collector](pubmed_collect.py) retrieved 4,272 concern records and a separate search for retraction notices using either date field for 2023–25. The [audit](pubmed_audit.py) checked 29,770 distinct article records including neighbours and reverse references. Current records were collected on 28 December 2026 UTC. Search results can change.
* We used the [NLM notice types and forward links](https://www.nlm.nih.gov/bsd/policy/errata.html) to original PMIDs. One notice can cover several papers. We counted each target once per window. Of 682 targets in the primary window, 18 already had retractions. The remaining 664 were linked from 658 notices. All eligible links and all 27 subsequent retractions had matching reverse links. Each of those 27 had a different retraction notice. The largest journal contributed eight of the 27.
* [Create Date](https://pubmed.ncbi.nlm.nih.gov/help/#crdt) dates the citation. We used the same 365-day window as the previous registry analysis. Switching to [Entry Date](https://pubmed.ncbi.nlm.nih.gov/help/#edat) changed one 2024 pair and left the event counts unchanged. The 2023 comparison then gave 10 versus 1 in 282 pairs. An issue year need not equal either date.
* [Pairing](pubmed_pairs.py) used ascending target PMID and the nearest unused article within four PMID numbers either side, lower first on ties. We required the same NLM journal ID and issue year, the Journal Article type, creation by cutoff and no editorial, erratum or notice type. Of 9,184 requested numbers in the neighbourhoods, 158 were absent and six were book records. The search recovered every target. Neighbours can differ in subject, article design and how intensively the journal checked them.
* The [archive reader](pm_archive.py) verifies the tar header, range and gzip stream of the PMDB comment table. The [member list](pmdb_members.txt) pins version, URL, payload offset, length, basename and hashes of the compressed member and filtered table. We required directed links and ignored entries lacking a linked PMID. Across the two snapshots, eight of the original 2,027 lost a warning link and 21 earlier retraction targets lost their link. We retained baseline membership. Counting reverse links instead gives 69 of 5,111 newly linked targets.
* A second program written by Gemini, with the publication type code and truncated ending repaired, independently reproduced both current-record cohort sizes and all paired cells from the same XML. Both implementations are automated. They cannot adjudicate the reason for a retraction.

The arithmetic is small enough to check formally. [`enrichment_iff`](../lean/WarningCapture.lean#L6) shows that a selected subset has a higher event rate exactly when it captures a higher fraction of events than non-events, given positive denominators. [`feasible_history`](../lean/WarningCapture.lean#L14) constructs each possible earlier composition consistent with fixed totals and no removals. The proofs cover the counting rules. The archives supply the evidence about which history occurred.
