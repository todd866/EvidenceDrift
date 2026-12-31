# When every treatment could lead

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Frank_frame.md). Please use public evidence only.

A [fertility review of randomised trials](https://doi.org/10.1002/uog.29302) reports four columns in [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12488206/#uog29302-tbl-0002) labelled SUCRA. All four sum to 100%. That fits a distribution over who comes first. A SUCRA score also uses how far down the list a treatment falls when it loses.

For k treatments a full set of conventional SUCRA percentages sums to 50k. Every unordered pair contributes one win in every strict ranking. Averaging and dividing by k−1 gives the identity. The same total follows for complementary pairwise P-scores. A first-place probability can be a legitimate measure. Interchanging these quantities changes what the table can answer.

| Outcome | Listed protocols | Required SUCRA sum | Printed sum | Possible mean-rank winners if these are first-place probabilities |
|---|---:|---:|---:|---:|
| Ongoing pregnancy or live birth | 8 | 400% | 100% | 1 |
| Live birth | 6 | 300% | 100% | 1 |
| Clinical pregnancy | 9 | 450% | 100% | 9 |
| Pregnancy loss | 8 | 400% | 100% | 8 |

The last column treats printed probabilities as exact. It asks what the numbers alone imply, ignoring other constraints in the underlying trial network. It cannot identify which statistic the authors calculated. The review itself describes very low to low certainty and calls for more trials.

## How to tell whether the missing ranks matter

For clinical pregnancy the smallest three entries are 0.1%, 0.7% and 0.8%. Even rounding each up by 0.05 percentage points allows at most 0.0175 total on a 0–1 scale. Three treatments must win three comparisons among themselves, so their combined SUCRA is at least 3/(k−1). That requires at least 173 treatments. The article explicitly lists nine. Missing one placebo cannot explain it.

For the alternative interpretation, draw the winner from the published column. Put a chosen protocol second whenever it loses and permute the remaining positions uniformly. If it wins, permute everyone else uniformly. Every such construction preserves the column. All nine choices can lead the clinical-pregnancy ranking under this rule, even the protocol with 0.1% probability of first place. All eight can lead for pregnancy loss. In contrast, the 97.3% and 89.7% leaders in the first two columns cannot be displaced. Their minimum expected wins exceed every rival's maximum. These are logical bounds on missing ranks, without an inference about the best clinical intervention.

[Lean](RankFrame.lean) checks the scaled three-score inequality and the lower and upper win-count arguments, including the inequalities for the uniform construction. [Python](rank_frame.py) reads the numbers, constructs the distributions in expectation and checks exact rational sums. [Tests](test_rank_frame.py) independently enumerate the remaining orderings for a small example.

## Screening denominator

The [query](rank_collect.py) selected Europe PMC records with 2025 first publication dates, open access and PMC indexing, with SUCRA and the phrase network meta-analysis in title or abstract fields. The manifest fixes 418 distinct PMC identifiers and XML digests. All 418 version-one files were retrieved. This selection can include records other than primary reviews and excludes reviews that report rankings only in the body.

* 83 records had SUCRA in an XML table header.
* 38 supplied 82 fully numeric columns under the conservative rectangular parser. It requires a final header cell naming SUCRA, at least three body rows and equal-width unmerged cells. It uses a percent sign or any value over one to select percentage units.
* 24 columns in 14 records failed at least one necessary inequality assuming a complete common network. For every subset size the smallest upper endpoints must collectively support the wins within that subset. Repeat on complementary scores. Include both rounding boundaries at half the last displayed unit.
* The remaining 58 columns survived this check. No conclusion about clinical validity follows. Layout, truncation, selected treatments and outcome pooling can all trigger flags. The following retrospective triage covers every flagged record. No population misconduct or error rate is estimated.

| Triage | PMC identifiers | Reading |
|---|---|---|
| Several outcomes or lists in one column | 12009027, 12012026, 12639917, 12744807 | Reject the single-network parse. |
| Possible omitted groups | 11863833, 12289702, 12702704 | Do not call a complete ranking. The PTSD table has four entries but mean rank 5.9. Six ranks would fit the printed means and scores within rounding. The dementia review lists placebo in text. |
| Small total gaps | 11866277, 12420273, 12530399, 12614381 | Check truncation, ranking simulation and transcription. One three-treatment column totals 149.98%. |
| Substantial discrepancies after reading the tables | 11974604, 12488206, 12665759 | See endpoint checks below. These cases were selected after seeing the results. |

## Two other source checks

[Thrombopoietin receptor agonists](https://pmc.ncbi.nlm.nih.gov/articles/PMC11974604/) list four drugs and placebo. Tables 3 and 4 total 279.7% and 221.5% against 250% each. Reversing the safety direction cannot restore that total. Verify the model's node list and original ranking output.

[Botanical treatments for cognitive impairment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12665759/) split Table 3 across two blocks. Rejoining all 19 entries gives 1,230.1% against 950%. Tables 5 and 7 give 400.1% for six and 400.2% for five against 300% and 250%. In Table 4, reading the same placebo row gives opposite signs for Pycnogenol and Memophenol. The prose describes both as superior on daily living. Resolve outcome coding and contrast orientation before importing either finding.

The detailed table checks extend beyond what the rectangular parser accepted. They are not extra hits added to its denominator. Neither independent adjudication nor downstream guideline uptake has been established.
