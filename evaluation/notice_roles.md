# When a retraction notice gets flagged for citing the paper it retracts

A [retraction notice](https://pubmed.ncbi.nlm.nih.gov/38108851/) names [the study it retracts](https://pubmed.ncbi.nlm.nih.gov/36862956/). In a May 2026 export of the Problematic Paper Screener, the notice appears on two lists. One marks its DOI as annulled. The other flags it for citing that study. A reader who counts two independent warnings against a research paper has already made two mistakes.

**13,216 of the 31,843 DOIs on both lists were separate notice DOIs whose only flagged references were the articles they retracted.** That is 41.5% of the overlap. The denominator matters. This is a test of what happens when someone combines two lists. It says nothing about how often the screener is wrong overall or how its maintainers interpret the lists.

## What the reference is doing

We used the [Berlin workshop archive, version 1](https://doi.org/10.5281/zenodo.20177252) assembled by Abalkina, Richardson and Hosseini (CC BY 4.0). Its May 13 snapshot includes ten screener exports and the Retraction Watch database. Our [comparison](notice_citations.py) collapses repeated links, preserves multiple targets and separates each notice DOI from the original DOI. A shared DOI cannot qualify.

| Step | Distinct citing DOIs |
|---|---:|
| Feet of Clay, 1,204,944 rows | 1,200,069 |
| Also on the annulled list | 31,843 |
| Also a notice with a flagged reference to at least one of its own targets | 13,412 |
| Every flagged reference is a target of that notice | 13,216 |
| At least one target and another or unresolved reference | 196 |

Only the flagged references are visible here. The last two rows partition the 13,412. None of these notices was also indexed as an original under that DOI in the May retraction records. Repeating the join on the archive's processed export reproduced the full set of 13,216 DOIs. The two files share a source.

The pattern is concentrated. Prefix `10.1155` accounted for 11,743 of the 13,216. Excluding that prefix leaves **1,473 of 16,548 (8.9%)**. This sensitivity check was chosen after inspecting the counts. Prefixes track registration practices imperfectly. Applying the headline percentage to another collection would be a mistake.

## Did the other records agree?

We [selected 100 notice DOIs](notice_sample.py) by sorting the SHA-256 of a fixed prefix and each DOI, before retrieving the corresponding records. Ninety-four carried prefix `10.1155`. On 29 December 2026, Crossref contained publisher-supplied retraction links to all the expected targets for **96 of 100**. For the other four we found only Retraction Watch links. We did not count those as corroboration. Europe PMC returned 56 exact MED matches. All 56 had a notice publication type. These services can share upstream metadata.

The safe operation is to keep the citation and record its role. For a search for downstream reliance, set aside just the notice-to-target references. That leaves 18,627 records for further review. We cannot assume they used a disputed result.

[Lean](../lean/NoticeRoles.lean) read 31,843 typed rows and independently counted the residuals. [`preserveOther`](../lean/NoticeRoles.lean#L13) keeps unrelated and unresolved edges. [`emptyExactly`](../lean/NoticeRoles.lean#L17) characterises an empty residual. [`anyRemaining`](../lean/NoticeRoles.lean#L27) proves that holding the number of flagged references fixed at *n* permits every residual count from zero to *n*. Counting more precisely cannot recover a role that was discarded.

Python assigns roles from the registry. Lean checks the resulting representation. The 91,457-byte role file has SHA-256 `78c38e61b4f5ded66c4dc6e834062c3662360a49553805b98e05321d8f086288`. The [archive checksum](notice_citations.py) pins the input.

## Which document was withdrawn?

We also checked the [22,581 meta-analysis records](signal_map.md), of which 22,537 had a usable DOI. These are snapshots at different dates. The following counts describe database labels.

| Source | Records in cohort | Interval parser could read | Interval flags |
|---|---:|---:|---:|
| May screener, Feet of Clay | 763 | 186 | 18 |
| May screener, annulled | 16 | 4 | 0 |
| May screener, concerning | 8 | 1 | 0 |
| May screener, tortured phrases | 1 | 0 | 0 |
| December 24 Retraction Watch retractions | 12 | 4 | 0 |
| December 29 MED retracted publication tag | 25 | 7 | 0 |

Six other screener streams had no DOI matches. All 16 annulled and all 12 registry matches carried the MED tag, with seven common to all three. The [pair check](notice_targets.py) verified reciprocal PubMed links for all 25. Crossref identified 21 pairs as retractions and four as errata in both directions. Even reciprocal links can be ambiguous.

* A [kidney stone review](https://pubmed.ncbi.nlm.nih.gov/40349787/) is linked to a [withdrawn letter about the review](https://pubmed.ncbi.nlm.nih.gov/40419226/). [Crossref](https://api.crossref.org/works/10.1016/j.urology.2025.05.003) names the same letter twice with different dates. The May annulled list contains the review alone. Neither DOI matched an original in the December registry.
* A separate [telehealth study](https://pubmed.ncbi.nlm.nih.gov/40383203/) has a similar link to [another withdrawn letter](https://pubmed.ncbi.nlm.nih.gov/40517821/). The [letter's Crossref record](https://api.crossref.org/works/10.1016/j.urology.2025.06.022) has two retraction targets. The publisher names the study. Retraction Watch record 68089 names the letter itself. The May annulled list includes both. Feet of Clay lists the study as the letter's problematic reference.

We found the second example by [searching MED titles](notice_target_fetch.py) for “withdrawn” plus letter, comment, response or reply. Among 115 matches, six had a reciprocal retraction link. Two titles matched the exact pattern of a withdrawn letter naming the linked paper after normalising punctuation and case. Both were in *Urology*. This search followed the first example, so it is exploratory. The telehealth study is outside the meta-analysis cohort.

These records establish a disagreement about the target. They cannot settle the journals' final disposition of the studies or tell us which system copied which field. Keep both objects visible until the scope is resolved.

Two AI systems reviewed the examples. Codex checked the source records and ran the comparisons. Gemini assessed transcribed records and reviewed the counting logic. It did not independently download the archive. No human verification has been recorded.
