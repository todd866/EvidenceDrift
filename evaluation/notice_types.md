# How a retraction can look like an erratum

A [PubMed notice](https://pubmed.ncbi.nlm.nih.gov/42880987/) retracts a paper on predicting hospital admission in dialysis patients with COVID-19. Open the [notice record in Crossref](https://api.crossref.org/works/10.1016/j.compbiomed.2026.111990). Two links point to the [same paper](https://pubmed.ncbi.nlm.nih.gov/37672928/). The publisher calls the update an erratum. Retraction Watch calls it a retraction. A reader who stops at one of these fields can get a different answer from a reader who sees both.

We checked 940 pairs of health science records where PubMed classified the notice as a retraction, linked it to the paper and matched both DOIs. Of 176 notices with DOI prefix `10.1016`, **173 carried a publisher erratum link to that paper**. Among 764 notices with other prefixes we found zero such links. Excluding the five journals that prompted the comparison left 160 of 163 in the first group.

## What an evidence service would find

We applied four lookup rules to the same 940 pairs. Each cell counts original papers that would trigger an alert. The two article lookups need only the paper DOI.

| Where the lookup starts and which retraction links it accepts | 10.1016 (176) | Other (764) | All (940) |
|---|---:|---:|---:|
| Notice, publisher link to the paper | 1 | 709 | 710 |
| Notice, publisher or Retraction Watch link to the paper | 173 | 760 | 933 |
| Paper, publisher link under `updated-by` | 171 | 710 | 881 |
| Paper, publisher or Retraction Watch link under `updated-by` | 176 | 760 | 936 |

In the last row all 936 alerts pointed to the expected notice or to the paper itself. For the other four pairs, [the DOI registry](https://doi.org/ra/10.26355/eurrev_202112_27447) identified mEDRA as the registration agency for all eight DOIs. Crossref returned neither side. A missing record needs another source. PubMed already had the connection in these four cases.

A robust lookup keeps each assertion, its source, direction and partner DOI. It can flag the article for inspection even when it cannot yet identify the notice. Four papers under `10.1016` that lacked both a publisher retraction link in our two-sided check and a `RETRACTED:` title had `REMOVED:` titles. Preserve those different labels. Automatically treating every erratum as a retraction would also pick up routine corrections.

## How far the pattern extends

We used the [24 December 2026 Retraction Watch edition](https://gitlab.com/crossref/retraction-watch-data/-/tree/fd02de51641b7a45082217e496bbc7122b53c9c9) and notice dates from 1 January through 24 December 2026. Of 3,466 retraction rows, 353 shared a DOI across the two sides and 35 lacked a usable DOI. Collapsing one repeated pair left 3,077 articles and 2,884 separate notices. A single notice can cover several articles. Six notice records and five original records were absent from the Crossref responses. We retained their pairs in the denominators.

| Test on those same retraction pairs | 10.1016 (646) | Other (2,431) |
|---|---:|---:|
| Publisher calls the link from notice to paper an erratum | 640 | 0 |
| Same pair also has a Retraction Watch retraction link | 635 | 0 |
| Notice title begins with “Retraction” and publisher link says erratum | 617 | 0 |
| Publisher retraction from notice to paper | 2 | 2,141 |
| Allow either direction for that pair | 3 | 2,142 |
| Also allow publisher retraction links from a paper to itself | 630 | 2,144 |
| Also allow an original title starting with “RETRACTED:” | 631 | 2,335 |

The last two rows measure alerts on a paper. They cannot establish the role of a particular notice. Across 24 separate-DOI **correction** pairs selected the same way, the final rule flagged 11 targets. Ten of those 11 also had a retraction somewhere in the registry. One paper can have a correction and a retraction, and treating these corrections as clean negative controls would make a good article alert look like an error.

The registry marked 1,199 pairs as health science. The PubMed subset above required both matching DOIs, the notice publication type and a directed `RetractionOf` link. It is a subset with unusually good documentation. Retraction Watch supplies both the sampling frame and some [Crossref links](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/). Counting those links measures retrieval. It cannot independently validate the registry. The publication systems can share upstream information.

We selected the prefix after seeing examples in finance and medical computing. Removing FRL, IRFA, IREF, RIBAF and Computers in Biology and Medicine left 608 publisher erratum links in 614 pairs across all fields. The prefix groups records that can share a publishing workflow. The contrast does not estimate the prevalence of unreliable research, show that a clinical system missed a warning, or date when an alert became visible. These are current records checked on 28 December 2026 UTC.

## Can the citation be trusted?

An alert can also point to the wrong version. We checked a separate batch of 374 withdrawn meeting abstracts in *Annals of Oncology*. All had a publisher retraction link pointing to themselves. Six had citations in Crossref, with 12 links in all. The reference text named another venue in nine cases, supported the meeting abstract in one and gave too little information in two.

For example, [reference 17](https://api.crossref.org/works/10.53941/tai.2026.100018) gives [arXiv 2506.11129](https://arxiv.org/abs/2506.11129). The linked DOI identifies [abstract 20P](https://www.sciencedirect.com/science/article/abs/pii/S0923753425013778), withdrawn because it was not presented. The withdrawal gives no reason to discard the arXiv paper. By contrast, [reference 128](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2025.1697008/full#B128) supplies the meeting number 23P, journal, volume 36 and page S216. A similar title alone would leave the version in doubt.

| Who supplied the DOI in Crossref | Another venue | Abstract supported | Unresolved |
|---|---:|---:|---:|
| Publisher | 4 | 1 | 1 |
| Crossref | 5 | 0 | 1 |

This is a small check of deposited references. The venue conflicts call for reading the citation in context. They do not establish which version the writer read or how it influenced a conclusion.

## Audit trail

The [frame](notice_frame.py) checks the [edition digest](retraction_archive.txt). The [collector](notice_collect.py) retrieves both ends of each pair. The [report](notice_report.py) checks the MED batches and applies the [lookup rules](notice_types.py). The optional MED download is separate from offline analysis.

For the [version check](reference_venues.py), the [journal query](https://api.crossref.org/journals/0923-7534/works?filter=from-index-date:2026-12-18,until-index-date:2026-12-28,update-type:retraction&rows=1000&select=DOI,title,issued,created,deposited,indexed,update-to,is-referenced-by-count,link) defines the abstract sample. The second Crossref works response contains the 12 citing DOIs in `FRAME` with fields `DOI,title,reference`. The replay checks the abstract identifiers, title status, self-links, citation counts, reference keys and target DOIs. Live records can change. An index date tells when the database processed an item, which can be long after the event.
