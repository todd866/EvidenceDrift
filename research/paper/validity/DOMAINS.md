# What disappears when a search requires an RCT tag?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FDOMAINS.md). Please use public evidence only.

In the [1,000-trial sample](FRAME.md), 427 trials had at least one PubMed candidate carrying their identifier in a title, abstract or accession. Requiring it in the abstract left 359. Also requiring the Randomized Controlled Trial publication type left 277. Among 736 trials without posted results, coverage fell from 276 to 169. Neither rule verifies which study generated the observations.

The [frozen analysis](DOMAINS_PLAN.md) uses the archived [reverse search](RECOVERY.md). It differs from following the references listed by a registry. The year-weighted decline was **15.1 percentage points** (approximate 95% interval 12.9–17.3) among 29,005 treatment registrations. The decline measures discarded candidates. Some exclusions were useful.

| Derived condition heading | Trials | Any match | Abstract match | Strict | Weighted decline in points (95% interval) |
|---|---:|---:|---:|---:|---:|
| Cardiovascular diseases | 82 | 44 | 41 | 34 | 12.2 (5.2–19.2) |
| Neoplasms | 82 | 46 | 40 | 32 | 17.0 (9.0–25.0) |
| Nervous system diseases | 154 | 59 | 50 | 45 | 8.9 (4.5–13.3) |
| Mental disorders | 90 | 41 | 35 | 27 | 15.6 (8.2–23.0) |
| Digestive system diseases | 46 | 25 | 22 | 18 | 15.4 (5.1–25.8) |
| Respiratory tract diseases | 81 | 39 | 35 | 23 | 20.1 (11.4–28.7) |
| None of the six | 566 | 215 | 173 | 132 | 14.8 (11.9–17.6) |

The [registry fields](domains_fetch.py) supplied at least one derived heading or ancestor for 786 trials. Of 434 in a selected group, 95 entered more than one. A striking classification example is a [gingival trial](https://clinicaltrials.gov/study/NCT03274674) listing blood clot among its conditions. The thrombosis heading places it in cardiovascular diseases. Omitting overlaps does not fix every such problem. These categories describe an index, not a clinical adjudication of specialty.

The [estimator](domains.py) divides the annual-stratum weighted total lost by the weighted size of each group. Taylor linearisation includes nonmembers as zeros and a within-year finite population correction. Approximate marginal normal intervals assume the hash sample behaves like random sampling within year. Indexing and measurement errors remain outside the intervals.

In an additional [exploratory check](domain_sensitivity.py) the largest minus smallest unweighted loss was 10.7 points. We permuted loss indicators among included trials within each year 20,000 times, keeping each trial's complete group membership together. Under this exchangeability assumption, 7,920 permutations produced at least as large a range (plus-one p = 0.396). Restricting to the 339 single-group trials gave 12.6 points (p = 0.534). These data do not resolve differences across fields. They also do not establish equivalence. The analysis cannot isolate publication practices from case mix or indexing.

## Source checks for the two ways to lose a record

The prespecified selection yielded twelve slots and ten distinct trial–article pairs. Checks compare the indexed abstract and registry fields. They do not exhaust each trial's publications or constitute a validation sample for precision.

| Trial and paper | Removed by | Finding |
|---|---|---|
| [NCT03274674](https://pubmed.ncbi.nlm.nih.gov/31912532/) | Identifier location | Randomised dental results. The abstract gives numerical six-month changes while the first registry measure specifies two months. |
| [NCT04053361](https://pubmed.ncbi.nlm.nih.gov/37178136/) | Type | Randomised ablation results, recurrence HR 0.97 (0.49–2.0). Median follow-up of 13 months does not establish the registry's three-month contrast. |
| [NCT04510935](https://pubmed.ncbi.nlm.nih.gov/40772525/) | Location | Review of anaesthetics and cancer biology, selected twice. No primary randomised contrast in the abstract. |
| [NCT02048371](https://pubmed.ncbi.nlm.nih.gov/26266019/) | Type | A pazopanib case motivates a regorafenib study. The two drugs and units of evidence differ. |
| [NCT02102698](https://pubmed.ncbi.nlm.nih.gov/30192018/) | Location | Ecopipam crossover trial selected twice. The 30-day tic-score contrast of −3.2 (−6.1 to −0.3) matches the named endpoint. |
| [NCT06322485](https://pubmed.ncbi.nlm.nih.gov/41631249/) | Type | The fibromyalgia trial reports a post-intervention pain-coping effect that was not sustained. The hand osteoarthritis trial in the same abstract has a different identifier. |
| [NCT03678051](https://pubmed.ncbi.nlm.nih.gov/38145229/) | Type | Secondary analysis by medication status. This cannot stand in for the whole randomised behavioural-treatment contrast. |
| [NCT02944552](https://pubmed.ncbi.nlm.nih.gov/35567757/) | Type | Four-week ALT decreases of 249.2, 273.6 and 180.8 U/L in the two active and control arms. The abstract describes randomisation and superiority. The captured tags include Equivalence Trial and omit Randomized Controlled Trial. |
| [NCT04519437](https://pubmed.ncbi.nlm.nih.gov/34473343/) | Location | Systematic review with multiple accessions, insufficient to attribute a numerical trial result. |
| [NCT04691180](https://pubmed.ncbi.nlm.nih.gov/36147329/) | Type | Phase 1 paper covers multiple registrations. The reported absence of serious events across studies alone cannot recover the trial-specific adverse-event comparison. |

A useful evidence pipeline keeps the broad candidates for review and records what connects each result to the trial. The trial identifier, treatment, population, comparison, endpoint and time all need separate checks. No case here implies misconduct.

Page digests · Paired counts and selected IDs · Permutation results · [Tests](test_domains.py)
