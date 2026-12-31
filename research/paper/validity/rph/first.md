# Was the endpoint public before the trial started?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Ffirst.md). Please use public evidence only.

Only **129 of 459** records with reproductive outcome terms had a recorded first public posting strictly before the recorded start. **111 were first posted after primary completion**, including 102 whose initial submission also came after that milestone. These are registry dates. Another public protocol or registry could predate them.

The original [623-record search](intent.md) returned unrelated records including a [peripheral IV dressing study](https://clinicaltrials.gov/study/NCT04569474). It should not be described as 623 confirmed infertility trials. The narrower screen uses the reproductive vocabulary fixed in the previous audit. It can still include peripheral studies and exclude relevant ones.

## Three dates that answer different questions

The [registry glossary](https://clinicaltrials.gov/study-basics/glossary) distinguishes initial submission, the submission that first met quality criteria, and public posting. Primary completion refers to finishing primary outcome data collection. It need not coincide with publication or formal analysis.

| Reproductive screen | Before start | During | After primary completion | Ambiguous |
|---|---:|---:|---:|---:|
| First submission | 157 | 116 | 102 | 84 |
| First qualifying submission | 138 | 138 | 111 | 72 |
| First public posting | 129 | 145 | 111 | 74 |
| Public posting, actual date flag only | 56 | 34 | 49 | 4 |

A month spans its first through last day. Classification requires strictly separated intervals. Ties, overlaps and unresolved boundaries stay ambiguous. Estimates are included in the first three rows. The last row restricts the posting flag only. The full search has 177 before, 202 during, 156 after and 88 ambiguous public postings.

Two examples show why submission and posting dates differ. [NCT02412904](https://clinicaltrials.gov/study/NCT02412904) was submitted in November 2013 before its January 2014 start. The first qualifying submission was in April 2015, after primary completion in December 2014. [NCT03208972](https://clinicaltrials.gov/study/NCT03208972) was submitted in May 2014, started in October 2014, reached primary completion in November 2015 and first met submission criteria in July 2017. The reason for these intervals is unknown.

## Does one sponsor account for the gap?

Current live-birth primary titles occurred in 1/71 industry and 52/388 other records in the reproductive screen. There were 31 and 201 distinct normalised lead names respectively, with at most 20 and 21 trials per name. Giving each lead equal weight within its class gives 3.23% versus 14.35%. Dropping any one name leaves an industry-minus-other difference of −13.40 to −11.39 percentage points. Across the full 623 the corresponding range is −9.91 to −8.40. Name matching cannot resolve ultimate ownership.

Among the 129 posted before start, the figures are 0/22 and 20/107. Only 19 industry and 53 other trials have common support in the [previous strata](intent.md). The standardised difference is −16.73 points with conditional p = .099. This subset is small and the groups differ in purpose. These figures describe **current** titles.

## What the dates cannot establish

Of the 129 early records, 125 had a last posting after primary completion. Four were ambiguous. A later update can change recruitment status alone. Of 88 records in the full search with identical first and last posting dates, none was demonstrably posted before start. No initial endpoint was confirmed from version text. The history service denied the worker access and the bulk history sources checked require approval. The frequency and direction of endpoint switching therefore remain unknown.

[Plan](first_plan.md) · [public API collector](first_fetch.py) · [date and sponsor checks](first.py) · study-level replay. The sponsor integer groups case-folded names with whitespace collapsed. The extract retains both the original search and the reproductive flag. The additional QC-date analysis followed inspection of timing discrepancies.

[Publication timeline](linked.md) checks external protocols and tests whether linked results belong to the study.
