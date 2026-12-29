# Do different checks catch the same papers?

We started with a year of meta-analysis records chosen independently of warning lists. **Twelve papers matched retraction records. The interval screen raised zero flags on those papers.** Eight had no interval the parser could read. The other four passed the checks available for their extracted numbers.

An error detector can be right about every inequality it checks and miss the reason a paper fails. The converse matters too. [Two reviews with conflicting numbers](endpoint_history.md) retain their stated conclusions when we reconstruct the forest plots. One conclusion is sensitive to a routine modelling choice.

A [separate follow-up](notice_roles.md) added all ten screener streams, checked 25 reciprocal notice links and found two withdrawn letters linked as retractions of the papers they discuss.

## What the lists measure

| Papers in the 2025 indexing cohort | Records | Readable interval | Also a nearby p value | Any interval flag |
|---|---:|---:|---:|---:|
| All | 22,581 | 5,122 | 2,271 | 395 |
| Matched a Retraction Watch retraction | 12 | 4 | 3 | 0 |
| Matched an expression of concern | 1 | 0 | 0 | 0 |
| Cited a paper in our Duped snapshot | 47 | 10 | 8 | 1 |
| Cited at least two such papers | 6 | 1 | 1 | 0 |
| Cited a paper in a separate set of 940 retracted articles | 32 | 4 | 0 | 0 |
| Cited at least two of those articles | 3 | 1 | 0 | 0 |

Rows overlap. We count each review once per row. None of the 3,651 [Duped sources](duped.md) was itself in the indexing cohort. The sole flag among citing reviews concerned the midpoint of an interval. We have no evidence tying that number to a disputed photograph. The [940 originals](notice_types.md) are a separate, selected sample. We did not require notices to precede citations.

The [join](signal_map.py) compares original identifiers in the 24 December 2026 [Retraction Watch archive](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/) with DOI or PMID, setting contradictory links aside. The [Duped graph](duped_forward.py) and [retraction graph](cited_trials.py) link PubMed IDs to citing papers. Confirming reuse requires locating an affected measurement inside a downstream comparison. [One such reconstruction](pcos_homa.md) shows why.

## What gets lost in automation?

The [collector](review_frame.py) used Europe PMC on 29 December 2026 UTC. The search was `SRC:MED AND FIRST_IDATE:[2025-01-01 TO 2025-12-31] AND PUB_TYPE:"Meta-Analysis"`. This is first indexing date. Publication dates can differ. The annual cursor stopped six records short. Disjoint weekly ID queries, split again above 1,000 hits, recovered all six by individual lookup. We checked source, dates and uniqueness. Two records lacked abstracts.

The [interval parser](interval_claims.py) needs an explicit metric with an equals sign or colon and a labelled 95% interval. It extracted 18,442 occurrences (18,366 distinct within papers), including 7,631 with adjacent p values. Of 584 flagged occurrences, some triggered several checks. Lean 4.36 verified **633 integer inequalities** after allowing for printed precision.

* In 124 of 5,122 papers a parsed estimate falls outside its limits or the limits run backwards. A lost minus sign or a misread separator can do this.
* In 78 of 2,271 papers an interval and a nearby p value fall on opposing sides of the usual two-sided decision rule. A p value can belong to heterogeneity or another test. Three papers also triggered an order check.
* The broader count of 395 includes conditional warnings about asymmetry and small p values under normal approximations. Asymmetric intervals can be correct.

The arithmetic is conditional on the extracted tokens. The parser does not establish which test belongs to which endpoint. **395/5,122 is a screening yield.** It cannot estimate the proportion of unsound reviews. There is no independently adjudicated random sample of negative results here.

## Adding another warning source

Keep the object being challenged, its edition, locator, discovery date, first public notice and supporting material separate. A [Problematic Paper Screener](https://research-signals.com/2024/06/20/problematic-paper-screener/) phrase match belongs to a passage. A [PubPeer](https://pubpeer.com/) discussion can contain an objection, a reply or a resolution. Neither feed was included in these counts. Two reports of the same panel count once as evidence about that panel. For a claim about earlier warning, freeze what was visible on the decision date before consulting later outcomes.

For replay, the ordered PMID and abstract digest manifest has SHA-256 `29df477e654169baec720a40309e31c17796b245f99b53adc2ef86e552be62cc`. The generated Lean file has SHA-256 `6fe05b23cd73a4c03b4248acd189008e1d29e204ef56b3cc19d6d515879aca52`. The two graph inputs have SHA-256 `06f48f0b9dfbf7a9dae59e6ead2c86026e52fe46e9618d2d9bff3d41f9a93136` and `ecbc93875a7d1145cd136193d046a9cc85615c9631aab7c68e6ee7b483544b2e`, respectively. Live indexing can change.
