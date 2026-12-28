# Could the warning have predicted the retraction?

Take the papers with a recent expression of concern at the end of 2024. How many had a retraction recorded for the following year?

**The archived files give 0 of 251. A later edition gives 37 of 317.** All 37 apparent successes came from warnings absent from the original list. The historical dates on those warnings still put them inside the prediction window.

The [independent PubMed comparison](pubmed.md) found 22 retractions among 467 paired papers with warnings and none among their controls. The source a reader searched made a difference.

For **35 of those 37 papers**, one update to the archive added both the concern and the retraction under the paper's DOI. Their published notice dates were a median of **275 days apart**. An AI evaluated on those dates alone could appear to give months of warning using a record that arrived in the same update as the outcome.

## Change one input at a time

We compared editions of [Crossref's Retraction Watch archive](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/). We held the study dates fixed and changed which edition supplied each side of the comparison.

| Where the warnings came from | Retractions in the [end-2025 file](https://gitlab.com/crossref/retraction-watch-data/-/tree/9058a15df2f349de16f19663c1eaeaf52365a311) | Retractions in the [December 2026 file](https://gitlab.com/crossref/retraction-watch-data/-/tree/fd02de51641b7a45082217e496bbc7122b53c9c9) |
|---|---:|---:|
| [End-2024 file](https://gitlab.com/crossref/retraction-watch-data/-/tree/7ea070f9a42a41e6eaebad25345659521d5ee9ce) | 0 / 251 | 0 / 251 |
| December 2026 file, restricted to the same warning dates | 28 / 317 | 37 / 317 |

Replacing the outcome file alone changed nothing for the original 251 papers. Replacing the warning file alone added 28 apparent successes. Using both later files added nine more. All 251 original targets remained. The 66 additions had no matching warning under the same original DOI, warning record ID or available original PubMed ID in the earlier edition.

We counted unique original-paper DOIs with a concern dated **2 January through 31 December 2024**, a 365-day window in a leap year. We excluded papers already dated as retracted by the cutoff in the file supplying the warnings. Excluding such papers in either file gave the same primary result. We then looked for the earliest retraction dated from 1 January through 31 December 2025 in each outcome file. A retraction counts as a historical event even if followed by reinstatement.

## Was the warning available elsewhere?

Yes, in some cases. The later file supplied PubMed identifiers for 227 of 317 notices. We retrieved their current XML and required a matching notice DOI, an expression-of-concern link to the original paper's PMID and a [PubMed entry date](https://pubmed.ncbi.nlm.nih.gov/help/) by the cutoff. Of the 66 added warnings, **29** met all three conditions. Of the 37 followed by retraction, **9** met them. These are lower bounds on matches under this rule. A dated entry does not establish which links a search would have returned at the time.

## Did the two records arrive together?

The [eight initial editions](retraction_archive.txt) put 36 of the 37 first observations in the same interval. Some intervals span six months. We therefore checked [53 full revisions](adjacent_revisions.txt) including 28 direct parent–child pairs. We used record IDs to locate candidate revisions, then compared both complete CSV files by original DOI. A single update can add records for many papers.

| From neither type of notice under that DOI | Papers |
|---|---:|
| Both notices added in one update | 35 |
| Concern alone added | 1 |
| Retraction alone added | 1 |

In 34 of the 35 joint additions, both record IDs and both calendar dates also match the final edition. In one the retraction record later changed. The interval between the two notice dates in the final edition ranged from 35 to 444 days. These are observed changes in the registry, not the dates of decisions by journals. We looked for transitions among the 37 apparent successes. We did not establish first appearance across every edition or rule out prior appearances, removals or a different identifier. This selected set cannot estimate the frequency of joint entry across the database.

## How much depends on the sample?

Two journals supplied 241 of the 251 original targets. One journal accounted for 20 of the 37 later hits. Removing it leaves 17 of 296. Across all single-journal omissions the reconstructed rate ranges from 5.7% to 24.8%. This sensitivity describes the mix of journals in the files. It cannot estimate risk for a typical paper.

| Warning window and cutoff | Archived warnings and outcomes | Both from December 2026 |
|---|---:|---:|
| Prior 365 days, December 2024 | 0 / 251 | 37 / 317 |
| All prior concerns, December 2024 | 11 / 1,602 | 57 / 1,686 |
| Prior 365 days, June 2025 | 0 / 10 | 35 / 66 |
| All prior concerns, June 2025 | 25 / 1,607 | 71 / 1,680 |

The second cutoff uses [30 June 2025](https://gitlab.com/crossref/retraction-watch-data/-/tree/f72f1b56892b8655690eaa1af86933c52857f011) and follow-up through [30 June 2026](https://gitlab.com/crossref/retraction-watch-data/-/tree/6898a2ee67942e560b085fba2eea0fc995875c0a). The windows overlap. Corrections show the same pattern in the 365-day comparison, from 0/4 to 22/47 at the first cutoff and 0/4 to 30/42 at the second. Crossref describes coverage of concerns and corrections as incomplete. These are small, selected comparison groups. Missing follow-up in a file does not establish that a paper remained valid.

## How much history changed?

Even a list restricted to retractions changes when rebuilt later. The [2024 edition](https://gitlab.com/crossref/retraction-watch-data/-/tree/7ea070f9a42a41e6eaebad25345659521d5ee9ce) contained 48,480 distinct valid original DOIs with a retraction dated by year end. The 2026 edition returned 53,942 for the same cutoff. The lists shared 48,386. There were **94 only in the earlier list and 5,556 only in the later one**.

Of the 5,556 additions, 5,475 lacked even a matching record ID or original PMID on an earlier retraction. For 2,783, the later file dates the retraction at least a year before the cutoff. Of these, 1,384 have a health-sciences subject tag. Changes of identifiers, corrections to records and retrospective additions can all affect these counts. A missing DOI cannot tell us when someone first learned of a problem.

## What to store

Keep the version of the evidence a system actually used, including the date it was retrieved. Store the paper and notice identifiers separately. Freeze the warning list before looking up outcomes. Repeat the analysis with subsequent corrections as a separate result.

Even if a flag can only turn on, its published date and its final state leave its earlier visibility underdetermined. The Lean proof [`delayed`](../lean/NoticeHistory.lean#L11) constructs two histories with the same final record and different answers at the cutoff. [`oneBit`](../lean/NoticeHistory.lean#L34) states what a correctly archived flag preserves for that query. The proof does not assign dates to real records.

The [archive reader](retraction_history.py) checks each file against its pinned size and hash. The [warning comparison](warning_replay.py) separates the four combinations of inputs. The [source check](warning_sources.py) tests journal concentration, PubMed links and the order in which notices appear. The [revision check](adjacent_notices.py) compares each selected commit to its direct parent where both were sampled. The [source repository](https://gitlab.com/crossref/retraction-watch-data) supplies the CSV at each commit. A [related check](notice_history.py) compares two Crossref responses only where both supply comparable records.

We chose the comparison after seeing delays in individual records. We wrote down the windows and edition swaps before calculating the warning totals. Independent implementations agreed on the seven historical retraction comparisons and the warning counts across both cutoffs. The PubMed and journal checks were exploratory. Two AI systems contributed to the checks. No person has reviewed this audit.
