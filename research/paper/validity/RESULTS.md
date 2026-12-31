# What survives a change of measurement?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FRESULTS.md). Please use public evidence only.

[Cross-domain assessment](ASSESSMENT.md) · Reproduction checks

These checks answer different questions. The first two are purposive reproductions using published derived data. We chose them because the underlying records are accessible. They cannot estimate how often medicine is wrong. The [registry frame](FRAME.md) supplies a separate denominator for observability.

## Stroke

Blinded prognosis and matched pairs · Randomised policy comparison · Guideline case report audit

In the [International Stroke Trial](https://pubmed.ncbi.nlm.nih.gov/9174558/), recalculation from [the released data](https://hehta.github.io/RESIDE/reference/IST.html) recovers the main unadjusted comparisons at the precision of the abstract. We compared each randomised factor across both levels of the other, including all heparin doses. We did not reproduce the authors' adjusted model or re-adjudicate events. This analysis does not select on actual treatment or recovery as the masked exercise does.

Aspirin allocation was associated with 12.5 fewer deaths or dependent outcomes per 1,000 at six months. An approximate unadjusted 95% interval runs from 26.1 fewer to 1.1 more. Assigning the 150 unknown outcomes to the most extreme combinations gives 20.3 to 4.9 fewer per 1,000 in this realised sample. That bound concerns missingness alone. It does not remove sampling uncertainty.

Counting recurrent ischaemic stroke alone gives 1.6% versus 2.5%. Taking the union with indeterminate recurrences gives the published 2.8% versus 3.9%. The direction survives either coding. With heparin the expanded definition gives 8.95 fewer such events per 1,000 alongside 8.13 more haemorrhagic strokes per 1,000. Six-month death or dependency was 62.9% in each arm. A model optimising only the intermediate event could rank the interventions differently from one evaluating disability and bleeding. Two records had incomplete day-14 vital ascertainment, one per arm for each contrast. The released binary indicators encode no event for both.

The blinded prognosis study found 58.0% concordance in 193 matched pairs after correcting a treatment exclusion. Every proposed change added a drug combination outside the randomised comparison. The distinction matters when using trials to evaluate AI decisions.

## Antidepressants

We re-pooled Hedges' g and its standard error from [Turner et al., S7 Data](https://doi.org/10.1371/journal.pmed.1003886.s018), using the [authors' random-effects method](https://doi.org/10.1371/journal.pmed.1003886). The four pooled estimates and intervals reproduce the reported values after rounding. The inputs are the authors' extractions, not independent FDA adjudications.

| Dose selection | FDA | Journals | Difference in g |
|---|---:|---:|---:|
| Broad | 0.243 | 0.292 | +0.048 |
| Narrow | 0.329 | 0.331 | +0.002 |

Under broad criteria, restricting 29 FDA trial estimates to the 24 represented in journals moves g to 0.273. The journal pool contains 23 estimates because one combines two trials. For the 22 one-to-one links, FDA and journal estimates are 0.285 and 0.289. The successive shifts reflect changes in which studies contribute, weights, pooling and reporting. Their sizes depend on the order of restriction. They cannot identify intent or apportion causal responsibility. The narrower comparison contains only 12 trials and changes dose selection as well as coverage. It supplies a counterexample to a claim that the journal estimate must always be materially larger.

The [within-drug enumeration](COVERAGE.md) checks every subset of 24 trials and how the interpretation changes when dose eligibility also stays fixed. It includes a source reconciliation of a dose stored as a date.

## Recognising a possible exception

The repeat-treatment pilot produced 20 withhold, four defer and zero repeat decisions under the historical rule. Among the 12 episodes meeting the 90-day functional endpoint, ten were withheld and two deferred. All six discharge-only improvements were withheld. Of six poor outcomes, four were withheld and two deferred. The detailed separate case was withheld. No treatment accuracy or preventability rate follows from these decisions. The pilot lacks untreated comparators and a complete clinical record. A post hoc [framing run](framing.py) removes the historical rule sentence only. One draw per condition cannot separate sampling variability from prompt sensitivity.

## Registry visibility

On 25 December 2026 UTC, the [ClinicalTrials.gov API](https://clinicaltrials.gov/data-api/api) query in [registry.py](registry.py) returned 50,792 unique completed randomised interventional records with primary completion during 2018–22. Pages were cached on the worker. Full cross-tabulation and independent counts use the current record, which can reflect retrospective edits. The source is a single registry. Terminated, ongoing, unregistered and other-registry-only studies are outside the frame.

| Question | Count | Share |
|---|---:|---:|
| Results posted here | 11,692 / 50,792 | 23.0% |
| Results posted here among treatment studies | 7,834 / 29,005 | 27.0% |
| First submitted strictly before recorded start | 26,678 / 50,792 | 52.5% |
| First submitted strictly after recorded start | 22,264 / 50,792 | 43.8% |
| First publicly posted strictly before recorded start | 22,570 / 50,792 | 44.4% |

Submission and start coincided on the same day in 721 records. In 1,128 the date intervals overlapped and one was unknown. Submission after start does not tell us when outcomes became known. Actual enrolment counts on records with results account for 36.4% of summed actual enrolment. Restricting to studies with 1–10,000 participants gives 31.8%. Enrolment sums need not count distinct people.

Results appeared on the registry for 32.2% of records submitted before start and 12.0% submitted after. **Exploratory check.** Restrict to treatment trials with exact reported start dates and positive actual enrolment. Compare within primary completion year, sponsor class, phase and enrolment bands split at 50, 100, 500 and 1,000. Require five or more on each side. Across the 208 overlapping strata (23,169 trials), weighting both groups to the pooled stratum distribution gives 31.3% and 16.3%. Jurisdiction, reporting obligations, study infrastructure and time to publication may differ. This association cannot establish selective concealment of unfavourable results.

Link check in the fixed sample of 200 treatment trials per year. Of 736 without results posted here, 289 carried a RESULT or DERIVED reference with a PubMed ID. Of 264 with posted results, 152 had such a link. These are unweighted sample counts. Only study-level verification can establish whether the relevant primary result is present. The reference fields are neither a comprehensive literature search nor evidence that no paper exists.

Of 988 distinct candidate PubMed IDs all returned a citation and 959 returned an abstract. A stricter proxy requires the literal trial identifier with alphanumeric boundaries in the abstract and a Randomized Controlled Trial publication type on that same citation. It retained 166 of the 736 trials without posted results and 102 of 264 with them. The endpoint screen is restricted to these 268 records and considers only the first currently listed primary outcome. The proxy will miss real reports and can admit secondary analyses. Neither a disagreement with an abstract nor silence in it establishes a change from the original protocol.

## Sources and checks

The worker holds the raw registry pages and public study records privately. The sample digest fixes the annual sample. API pagination used server ordering after the service rejected identifier sorting. The hash selection is order independent. The count returned on page one equals the final unique count. Requerying later can change the frame. The stroke mirror and [antidepressant workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC8769343.1/pmed.1003886.s018.xlsx) have content hashes in the respective checkers. The results concern the released versions.

### Follow-up checks

The [independent PubMed search](RECOVERY.md) recovered every strict pair and added nine trials. Five of the nine had numerical main-outcome comparisons on review. One registration line directed readers to a different study. The [paired framing exercise](FRAMING.md) is complete.

The [randomised policy analysis and Lean proof](RESPONSE.md) separate outcome prediction, the value of a fixed allocation rule, and the unobserved joint responses of individuals.

The [protocol audit](PROTOCOLS.md) distinguishes document dates from uploads and checks endpoint timing, priority and scale in five linked trials.

The [heart failure comparison](HEART_FAILURE.md) yielded no eligible matched pairs after all 403 reports were screened.

The [implant-removal analysis](BACKUP.md) tests how a 10-point safety margin changes when different events are counted and backup equipment is available.

The [masked reader comparison](READING.md) checks 20 trial links and follows [haemorrhage outcomes](RICH.md) from pilot to phase 3.

The [structured outcomes audit](POSTED.md) checks 264 registry postings, 187 intervals and 18 Fisher analyses against reported methods.

The [six-domain retrieval audit](DOMAINS.md) checks what strict filters remove. The completed 135-report decision screen distinguishes observed improvement from evidence that a departure helped.

The stroke policy sensitivity analysis estimates the benefit this study could reliably detect as the fraction of changed decisions varies.

The [escalation comparison](ESCALATION.md) checks all four postings whose comparative interval first appears after the first primary table. A Lean proof distinguishes evidence for changing treatment from evidence for selecting patients.

The [sponsor composition check](SELECTION.md) measures how the distribution of lead sponsors changes when a reader requires posted results.

The [interval and p-value audit](DUALITY.md) found one threshold disagreement in 123 classifiable analyses. A prespecified agreement control yielded a separate discrepancy between published means and the reported test.

The [complete forward screen](ENDPOINTS.md) links 382 readings to 268 trials, with a source check on 15 trial–paper pairs and a comparison of retrieval routes across six medical domains.

The [SSRI and withdrawal audit](SSRI.md) checks the repeat interview used in ANTLER and bounds the effect of alternative definitions on observed relapse counts.

The [PANDA remission analysis](REMISSION.md) bounds disagreement between instruments and contrasts individual classification with stability of the treatment comparison.

## Communicating uncertainty

[Blinded second grading of 240 archived answers](WARNINGS.md) includes a source check and six disagreements about which outcome the caveat addresses.

## Psychiatry

[ECT memory and sertraline remission](PSYCHIATRY.md) · [Withdrawal and relapse](SSRI.md)

[Fluoxetine after stroke](STROKE_MOOD.md) links psychiatric measures to injury and functional endpoints across three randomised trials.

[Psychiatric approval pathways](REGULATION.md) compares selected regulator documents with a 16-contrast follow-up audit.

[Systemic ethics and public safety](SYSTEM_ETHICS.md) distinguishes medication effects from the incremental effect of compulsory care.

[Conversational feedback, occupational exposure and rare outcomes](AI_FEEDBACK.md) separates a synthetic challenge, a model of repeated interaction and the evidence needed for clinical risk.
