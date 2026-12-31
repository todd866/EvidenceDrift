# A citation can lead to two different results

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FEDITION_ROUTES.md). Please use public evidence only.

Working note, 29 December 2026 UTC. The first example turned up during a [ten-study citation audit](ICU_NETWORK.md). The further searches were exploratory. These are conflicts between machine-readable records. Which stage introduced the conflicts is unknown.

## What changes when an agent follows the link?

[Reference 48](https://pmc.ncbi.nlm.nih.gov/articles/PMC9854478/#B48-antibiotics-12-00161) explicitly discusses an updated Cochrane review. In the archived article XML, its year and DOI select the 2017 update. Its PubMed and PMC identifiers select 2012. The same article separately discusses the original at reference 46. A system that merges by PMID would collapse the two editions.

| Procalcitonin-guided therapy for acute respiratory infections | Earlier review | Updated review |
|---|---:|---:|
| DOI suffix | [pub2](https://doi.org/10.1002/14651858.CD007498.pub2) | [pub3](https://doi.org/10.1002/14651858.CD007498.pub3) |
| PubMed | [22972110](https://pubmed.ncbi.nlm.nih.gov/22972110/) | [29025194](https://pubmed.ncbi.nlm.nih.gov/29025194/) |
| PMC | PMC6464976 | PMC6485408 |
| Main analysis | 14 trials, 4,221 participants | 26 trials, 6,708 participants |
| Deaths, guided vs control | 118/2085 vs 134/2126 | 286/3336 vs 336/3372 |
| Adjusted mortality odds ratio | 0.94 (0.71–1.23) | 0.83 (0.70–0.99) |

Both estimates point in the same direction. The updated interval excludes one. The intervals overlap and their difference is not itself a test of a change in effect. The reviews share studies. The adjusted estimates come from published analyses and cannot be derived from the four crude counts.

[Lean](EditionProjection.lean) proves that a property distinguishing two editions cannot be recovered for both from a shared key alone. The case uses the printed upper confidence limits. The proof says nothing about a particular clinical decision or the medical value of dichotomising confidence intervals.

## What the machine sees

The union of the ICU and edition searches contained 865 distinct source/identifier pairs (452 + 418 − 5). We retrieved 524 validated full texts. Of 32,031 labelled references, 519 had a structured Cochrane CD DOI. Of these, 461 reconciled across identifiers, 48 conflicted, six could not be resolved, two were grouped and two ambiguous. The catalogue check preserves ambiguous records.

Restrict to a single DOI ending in CD007498.pub3 with a single printed year of 2017. All 181 qualifying entries, one per paper, contain DOI, PMID and PMCID. In 139 all routes agree. In 42 (23.2%) both biomedical identifiers resolve to the older edition. The PMID and PMCID are closely linked, so counting them as two votes against one DOI would select the earlier review in every discordant case.

| Location of citing paper | Links to earlier edition despite 2017 DOI and year | All eligible |
|---|---:|---:|
| DOI prefix 10.3390 | 31 | 35 |
| Other prefixes | 11 | 146 |

The concentration spans publication years. Prefix is a grouping variable. XML delivery, reference matching, platform, year, journal and source selection may all contribute. No causal attribution to authors or publishers follows. As a comparison, 90 other structured Cochrane references in the same 181 articles yielded 87 concordant, two conflicting and one unresolved. They differ in version history and metadata completeness.

The audit ledger contains the 181 citing PMIDs, reference anchors, competing destination PMIDs, and source XML hashes. The graph columns describe article-level links within this review family. A paper can legitimately cite both versions.

* Of the 42 discordant articles, Europe PMC linked 39 only to the old edition, two only to the new one and one to both. For all 42 the forward references endpoint and reverse citation search agreed. These are two views of the same index.
* We checked Crossref works metadata for those 42. Ten included the update DOI among the recovered family links. Nine of these ten led only to the old edition in Europe PMC. One article deposited the older DOI and had references to both years. In 31 we recovered no structured DOI for this family from Crossref. A missing link does not imply a wrong link.
* An example of direct disagreement is [reference 45](https://doi.org/10.3389/fdgth.2022.997219). Compare the [Crossref deposit](https://api.crossref.org/works/10.3389/fdgth.2022.997219) with the [Europe PMC references](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/36479189/references?format=json&pageSize=1000).

## Check on selection

The discovery query used CITES for both editions and therefore favours papers that an index connected to at least one edition. A [topic search](topic_routes.py) selected records by title, abstract, date and PMC status without using either edition. It returned 347 records, with 302 validated texts, 42 inaccessible and three missing identifiers. Of 34 eligible references, two conflicted. Both were among the two 10.3390 references. The other 32 agreed. Thirty-three of the 34 were also in the discovery frame. This is a sensitivity check with a different composition, not an independent replication. Neither fraction estimates a literature-wide frequency.

## Reuse

[Discovery](icu_editions.py) reads the Europe PMC searches for references 43–52 and CITES:22972110_MED and CITES:29025194_MED. [Routing](edition_routes.py) compares the structured XML fields with MED records retrieved by DOI and PMID, then checks the index and Crossref. Search snapshots and article caches stay on the worker. XML hashes in the ledger identify the source versions. This design misses references without structured DOIs and cannot determine what a human reader saw on a publisher website.

For evidence retrieval, keep the review family, edition and cited claim separate. When year and DOI disagree with biomedical identifiers, return both records and their different findings until the citation context resolves the intended edition. Deduplicate trials after that step.
