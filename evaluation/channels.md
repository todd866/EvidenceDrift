# Which trial results can a machine find?

An evidence system that follows publication links encounters a different mix of results from the registry it started with. In a subset of completed randomised treatment trials with one reported primary test, **36.2%** of trials had p below .05. Among the trials with a linked randomised-trial paper the share rose to **45.8%**.

The p values come from the registry in both calculations. We changed only which trials a reader could find by following a link. We did not establish that the paper reported that particular test or that the intervention helped patients.

[Within the same trial](within_trial.md), which of two results gets a number in the abstract?

## Where the difference enters

We [retrieved](channel_fetch.py) 50,798 completed randomised interventional studies with primary completion in 2018–22 from ClinicalTrials.gov on 29 December 2026 UTC. Of 29,009 treatment trials, 7,838 had posted results. Just 1,736 had one primary measure with one recorded analysis. Of those, 208 lacked a p value, 430 gave inequalities and 14 printed exactly .05. The main comparison retains 1,084 trials with numerical p values strictly on either side.

| Lead sponsor | Linked when p < .05 | Linked when p > .05 | Difference |
|---|---:|---:|---:|
| Industry | 174/281 (61.9%) | 121/341 (35.5%) | +26.4 points |
| Other classes together | 63/111 (56.8%) | 159/351 (45.3%) | +11.5 points |
| Combined | 237/392 (60.5%) | 280/692 (40.5%) | +20.0 points |

The first percentage in the opening paragraph is 392/1,084. The second is 237/517. [An independent SQL count](channel_recount.py) from the same cached fields reproduced the table.

**What qualifies as linked?** A registry RESULT or DERIVED reference must supply a PubMed identifier. For the stricter rule used above the retrieved paper must be indexed as a randomised controlled trial and name that registration as its only NCT identifier in the abstract and accession fields combined. We exclude protocol titles, protocol publication types and retracted publications. A secondary analysis can pass. A main paper without an identifier can fail. [ClinicalTrials.gov describes its publication links](https://www.clinicaltrials.gov/study-basics/how-to-read-study-results). The screen is conditional on registration, posting, analysis format, reference capture and indexing.

### Does the difference survive controls?

* [Standardising](channel_conditioning.py) over shared sponsor class (industry versus other), phase and enrolment bands retained 1,039 trials and gave a 20.4-point difference. Adding primary completion year retained 880 and gave 21.6 points. The finest comparison added registration timing, masking, intervention model and registry test type. It retained only 320 and gave 21.4 points. These adjustments were exploratory.
* Background references with a PMID, a check on recording practices, went the other way (49/392 versus 101/692, −2.1 points). Restricting to tests marked superiority gave a strict linkage gap of 17.1 points. Including unambiguous inequalities gave 17.7 points.
* Splits at .01 and .10 also gave gaps of 17.6 and 18.7 points. Within [.025, .075] the .05 comparison shrank to 65/107 versus 14/27 (+8.9 points). With the looser PMID rule it was −2.1 points in that window. We cannot distinguish a threshold effect from a smooth association, reporting conventions or linkage quality.

The registry records associations between available fields. The dates of publication and posting need not reflect which analysis came first. Nothing here identifies an editor's decision, a sponsor's motives, or the sign or clinical importance of a treatment effect.

### How wrong would the links need to be?

With denominators fixed, removing 79 links from the lower-p group or recovering 139 links in the higher-p group would each erase the contrast. For a combination of *f* false links below .05 and *m* missed links above it, the exact threshold is **692f + 392m ≥ 54,244**. Lean verifies [`eraseGap`](../lean/EvidenceChannels.lean#L49) and [`oneWayThresholds`](../lean/EvidenceChannels.lean#L55). The calculation is a sensitivity bound. It does not estimate the actual number of mistakes.

## Which channel favours which sponsor?

The following comparison returns to all 29,009 treatment trials. We found 28,887 trial–PMID links covering 26,865 distinct PMIDs. PubMed returned 26,861. The four missing records do not qualify for the stricter rule. Some 1,341 PMIDs were linked to multiple trials.

We [compared](channel_selection.py) industry and other lead sponsors in 1,246 cells containing both groups. We used the same weights for both groups, proportional to each cell's combined trial count. Matching retained 6,510 of 7,851 industry trials and 17,415 of 21,158 others. It included year, phase, actual enrolment band, submission timing relative to recruitment, intervention model and masking. Enrolment bands were missing or zero, 1–49, 50–99, 100–249, 250–499 and 500 or more.

| Route | Standardised industry | Standardised other | Gap in points |
|---|---:|---:|---:|
| Registry results | 41.94% | 20.68% | +21.26 |
| Any RESULT or DERIVED PMID | 36.07% | 47.55% | −11.48 |
| Stricter linked paper | 24.97% | 32.61% | −7.64 |
| Posting or any candidate PMID | 57.59% | 55.72% | +1.87 |
| Posting or stricter paper | 51.96% | 43.79% | +8.17 |
| Posting and stricter paper | 14.96% | 9.51% | +5.45 |

The crude stricter-paper gap was only −0.10 points. Matching changes the population and its weights. Requiring at least five trials per group in every retained cell gave −8.04 points. Background links also differed by sponsor (−13.40 points). Administrative and indexing practices are plausible contributors.

Suppose a reader picks **one** route at random for each trial. With a 35% chance of selecting the registry and otherwise looking for any candidate PMID, the expected gap favours other sponsors. At 36% it favours industry. Lean checks [`channelSwitch`](../lean/EvidenceChannels.lean#L41) over rounding ranges. This policy is hypothetical. Searching both sources gives the union row instead.

Even if we accept every results posting, qualifying only some candidate-only papers as informative leaves the standardised industry-minus-other gap anywhere from **−13.77 to +36.90 points** within the two routes. The endpoints are 41.9440 − 55.7154 and 57.5877 − 20.6838. [`gapRange`](../lean/EvidenceChannels.lean#L14) proves attainability on a common integer grid of masses. [`unavoidableError`](../lean/EvidenceChannels.lean#L28) gives the worst-case error floor of 25.34 points for a single estimate from those route totals alone. The grid model permits splitting mass. In an actual weighted cohort attainable interior values depend on individual weights. The endpoints require no splitting. Reading the papers can narrow the interval.

## How many primary results are available to choose from?

Of the 7,838 posted trials, 3,995 had no analysis entry under a primary measure. They may still report group data. Of 1,596 with at least two [classifiable primary analyses](channel_primary.py), 537 had reported p values both above and below .05. In 340 the split occurred within one primary measure.

We [retrieved the group identifiers again](channel_groups.py) for those 340. In 275 trials at least one pair compared different groups. In 105 at least one pair used the same group identifiers. These sets overlap. Requiring the same named method left 93, requiring two superiority tests left 57, and requiring exactly two distinct group identifiers left **43**.

A method name and two arm identifiers still leave population, time, covariates and analysis version unresolved. [PANAMO](panamo.md) shows how one of those 43 reached a regulatory decision. These counts measure recorded alternatives, including legitimate sensitivity analyses. They cannot tell us how many unpublished specifications were tried.

## Timing and checks

The earlier registry snapshot held 50,792 records. Eight entered and two left. Among 29,005 earlier treatment trials one left and five entered. We retrieved the departed trial by ID and preserved the earlier posting indicators for a sensitivity check. Among 29,004 common treatment trials two posting flags changed. The earlier population with refreshed references gave a matched posting gap of +21.21 points and stricter-link gap of −7.64.

The comparison plan followed an earlier 1,000-trial pilot. The p-value analysis was specified after seeing broad channel differences and before collecting the primary analyses. The group-ID follow-up, trial-mix adjustments to the p contrast, and PANAMO case selection followed inspection. The API records change. The trial population and posting fields are current observations at retrieval, not historical protocol versions.

Codex ran the analysis. Gemini independently checked the aggregate calculations and interpretation from supplied counts. Both rely on the same extracted fields. No human adjudication of the links has been recorded.
