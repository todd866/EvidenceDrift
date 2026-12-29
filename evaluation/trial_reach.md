# Which trials get heard?

**Follow-up** · [Which guideline passages actually use the trial result?](guideline_use.md)

Draw one trial at random from [1,084 registry results](channels.md). The chance its primary p value falls below .05 is **36%**. Draw one of the 54,832 trial–paper pairs instead, counting each citing paper once per trial, and the chance rises to **72%**.

Those are two different ways a machine could sample the same evidence. The patients and their outcomes did not change between draws. The index gave some trials thousands of chances to be seen and others none.

## Where the mix changes

| At least one qualifying record | Below .05, of 392 | Above .05, of 692 | Share below .05 among trials found |
|---|---:|---:|---:|
| Registry result in this comparison | 392 | 692 | 36.2% |
| Linked randomised trial report | 237 | 280 | 45.8% |
| Outside paper citing a report | 236 | 275 | 46.2% |
| Systematic review or meta-analysis citing a report | 199 | 198 | 50.1% |
| Guideline citing a report | 78 | 51 | 60.5% |

Each row counts each trial once. The last two rows are separate routes. A guideline can cite a trial directly without citing a review. Neither count identifies how a panel made its decision.

All 47,868 citing PubMed records returned metadata. After excluding within-trial links, 47,743 papers contributed 54,832 trial–paper pairs. The 2,423 papers indexed as Systematic Review or Meta-Analysis contributed 2,999 pairs. Including Network Meta-Analysis as an additional label adds one above-threshold trial. Removing the three retracted reviews changes neither trial count. [One of those reviews plots the experimental arm alone](response_plot.md). The 230 papers indexed as Guideline or Practice Guideline contributed 323 pairs. A separate SQL join reproduced the trial and pair counts.

The registry subset has one primary measure with one analysis and a numerical p value on either side of .05. We excluded inequalities and exact .05s. A smaller p value need not mean a benefit. The tested endpoint, the direction of effect and the outcome a patient cares about can all differ. [The original cohort definition](channels.md) also explains which published results the linkage rule misses.

We found 791 qualifying papers for 517 trials. A trial with several papers gets one count per distinct outside paper citing any of them. We removed citations from the trial's own linked papers. The same citing paper can count for several trials. Giving each citing paper one vote split equally among all trials it cites yields **71.2%** below .05. Removing the six most cited trials leaves **64.9%** of the remaining trial–paper pairs below .05.

## Who accounts for the difference?

| Linked trials | Trials below / above .05 | Median citing papers below / above | Total trial–paper pairs below / above |
|---|---:|---:|---:|
| All | 237 / 280 | 42 / 19 | 39,436 / 15,396 |
| Industry lead | 174 / 121 | 69.5 / 22 | 37,046 / 7,673 |
| Other lead | 63 / 159 | 14 / 17 | 2,390 / 7,723 |
| One linked report | 155 / 231 | 29 / 16 | 11,239 / 11,354 |
| Several linked reports | 82 / 49 | 151.5 / 38 | 28,197 / 4,042 |

The sponsor rows split the population one way and the report rows split it another. Industry-led trials account for 94% of the citations on the lower-p side. Outside industry, the crude median runs in the opposite direction. One possible explanation is the mix of diseases, trial sizes and new treatments. Another is differences in how results are disseminated. The counts cannot separate those mechanisms.

**Guidelines show the same split.** Among linked industry trials, 67/174 (38.5%) below .05 and 19/121 (15.7%) above .05 reached a guideline. Among other sponsors the corresponding rates were 11/63 (17.5%) and 32/159 (20.1%). Restricting all sponsors to one linked report shrinks the overall gap from 14.7 to 3.8 percentage points (32/155 versus 39/231). Report count may itself be part of the process we are trying to explain.

**What if we compare trials observed for similar periods?** Among 428 trials first published by 2023, median citation counts in the publication year and following two calendar years were 23 versus 11. We used electronic publication year when available, then print year. These are calendar windows of unequal duration within the first year.

We also compared trials in cells sharing lead sponsor class (industry or other), primary completion year, phase and [enrolment band](channel_selection.py). We kept only cells with trials on both sides and weighted each by its total trial count.

| Eligible comparison | Trials retained below / above | Review reach below / above | Guideline reach below / above |
|---|---:|---:|---:|
| Registry, common cells | 346 / 534 | 51.8% / 28.4% | 20.1% / 7.9% |
| Linked, also same first publication year | 103 / 96 | 89.8% / 79.2% | 37.8% / 28.7% |

Weighting the latter cells by the product of their group counts divided by cell size gives guideline rates of 37.9% and 26.8%. The support is narrow. Even before matching, limiting p to .025–.075 leaves only 65 versus 14 linked trials. These data cannot establish a jump at .05.

## How much can the choice of controls change the result?

Only **20 pairs** could be made without replacement under our tightest rule. We required the same sponsor class and phase, at least one shared direct registry MeSH condition, first publication years within one year and actual enrolments within a factor of two. The rule excludes trials that lack the fields needed for comparison. Sharing a term need not mean sharing an indication or comparator.

We calculated the smallest and largest number of lower-p wins across **all** ways to make the maximum number of eligible pairs. A win means strictly more distinct citing papers. Ties count for neither trial.

| Eligibility | Pairs | Any citation wins | Review wins | Guideline wins |
|---|---:|---:|---:|---:|
| Tightest | 20 | 14–15 | 11–13 | 3–4 |
| Enrolment within fourfold | 32 | 23–25 | 17–22 | 7–10 |
| Allow different phases | 31 | 19–21 | 17–19 | 7–8 |
| Both changes | 48 | 29–35 | 24–31 | 12–17 |

Guideline counts often tie at zero. In the tightest comparison the excess of guideline wins over losses ranges from just two to three.

This is an interval over analyst choices. Sampling error and unmeasured differences remain. Even perfect agreement across those choices would say little about the hundreds of trials left unmatched.

[The matching code](trial_matching.py) gives each eligible pair a base score of twice the smaller group size plus one, then adds or subtracts a point for the outcome being optimised. Lean proves that [`cardinalityFirst`](../lean/TrialReach.lean#L9) always prioritises pair count and [`secondaryOrder`](../lean/TrialReach.lean#L19) orders equally large sets by the chosen contrast. The minimum excess of wins over losses for general citations was eight in the tightest comparison. [`survivesReversals`](../lean/TrialReach.lean#L26) shows that reversing three pairs cannot erase it with eligibility fixed. [The tests](../tests/test_trial_reach.py) compare the solver against exhaustive enumeration on all 64 possible three-by-two eligibility graphs. The proofs cover the scoring rule. They do not validate the data or the matching assumptions.

## What did the guideline take from the trial?

**How many uses would settle the direction?** Suppose we want to know which group of linked trials more often had a randomised result used in at least one of these guidelines. Each trial gets one vote. At most 51 of 280 higher-p trials qualify via this route. Confirming **44 of the 78** lower-p candidates would suffice even if all 51 on the other side qualified. With 43, the direction could still reverse. With all registry trials as denominators the corresponding threshold is 29. This is a property of the denominator, even with the same 129 leads.

Lean's [`robustUse`](../lean/TrialReach.lean#L34) proves the exact condition when all counts between confirmed uses and candidate totals are possible independently. Outside the observed links, we have no such upper bound. We have not established the direction of actual use.

We obtained 195 of 230 guideline texts. Nineteen lacked a PMC identifier and 16 could not be retrieved and validated. Across 299 report–guideline links in those texts, 285 resolved to a unique reference by PMID or DOI. Fourteen had conflicting or ambiguous identifiers. We found 274 in-text links, 257 of them explicit and 17 inferred from reference ranges. These links reached **68 lower-p and 41 higher-p trials** after deduplication. A paragraph can discuss the disease without using the trial result.

* [A sports medicine statement, reference 49](https://pmc.ncbi.nlm.nih.gov/articles/PMC7588409/) cites an oestrogen trial for an upper estimate of how common amenorrhoea is among athletes. The [trial's opening paragraph](https://pmc.ncbi.nlm.nih.gov/articles/PMC6686188/) gives the same 66% figure and cites [a 1993 paper](https://pubmed.ncbi.nlm.nih.gov/8350697/). The randomised comparison concerned bone density. Counting this citation as uptake of that treatment result would be an error.
* [A critical-care guideline, reference 125](https://pmc.ncbi.nlm.nih.gov/articles/PMC7101866/) discusses the [ROSE trial](https://pubmed.ncbi.nlm.nih.gov/31112383/) in its rationale for neuromuscular blockade. It contrasts the randomised finding with earlier pooled evidence. This passage uses the trial result. The passage alone cannot establish how the recommendation would read without it.

Two AI systems independently classified these two examples from the source passages. No human verification is claimed. We chose these examples to illustrate different uses. They do not estimate how often each occurs.

## Audit trail

The four trial-level indicators, single-report check and common-support comparisons were specified before collecting citations. Citation weighting, trimming, sponsor splits, time windows, disease matching and passage examples are exploratory. We used the [PubMed cited-in index](https://www.ncbi.nlm.nih.gov/books/NBK3827/) and publication types on 29 December 2026. A missing edge can reflect indexing, publication timing or a failed registry link. Journals and guidelines outside PubMed can be missed.

[Trial counts and weighting](trial_reach.py) · [Control choices](trial_matching.py) · [Guideline passages](trial_guidance.py) · [Other forms of evidence selection](channels.md)
