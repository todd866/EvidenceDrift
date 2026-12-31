# Can these depression scores have the reported spread?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSCORE_RANGE.md). Please use public evidence only.

Two entries in the [Metapsy psychotherapy database](https://github.com/metapsy-project/data-depression-psyctr/tree/92cb46fb5aef1fa6ead13850d7887c3dc598d80d) produce very different standardised effects from their source tables. Substituting both tables moves a broad descriptive average only slightly. Both changes favour therapy.

## What could be checked?

The [paired test](RATER_CHECK.md) needs a baseline spread, an endpoint spread and a change spread or equivalent paired statistic for the same participants. Neither side of any of the 900 rows has all three SD fields populated. This is a limit of the extraction, not a finding that the underlying reports omit them.

A bounded questionnaire gives a second test. For raw scores from zero to U with sample mean m, sample SD s and count n, each score obeys x² ≤ Ux. Summing and centring gives

    (n − 1)s² ≤ n m(U − m).

We allowed both the SD and mean half a point of rounding error, even when more digits were printed. We used an upper limit of 63 for BDI-I/II, 30 for EPDS, 27 for PHQ-9, 60 for CES-D, 21 for HADS-D and 52 for HDRS-17. These are screening assumptions about conventional raw totals. Transformed scores, fitted estimates or a different version require checking against the report.

Of 480 study IDs, 381 contributed 603 rows with eligible summaries. **Six of 1,172 baseline cells and six of 1,194 endpoint cells** violate the relaxed bound under those assumptions. The twelve cells span seven study IDs. A cell is one arm at one time on one instrument. Shared controls can recur. This is neither a random sample of the literature nor an estimate of wrongdoing.

## Two source checks

**Caregiver support.** [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10411320/) reports four-month CES-D results. The six values survive in the extraction, but their positions change.

| Source | Intervention mean | SD | n | Control mean | SD | n |
|---|---:|---:|---:|---:|---:|---:|
| Published table | 7.06 | 5.96 | 51 | 9.63 | 6.71 | 35 |
| Database | 7.06 | 9.63 | 5.96 | 6.71 | 51 | 35 |

The second row reproduces the stored Hedges g of −0.007. Using the first gives +0.406. These are unadjusted endpoint contrasts using the table headings. They do not replace the trial's adjusted analysis.

**Student depression.** [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9575794/) labels the post-treatment BDI-II values as means and SDs. It reports 12.91 ± 5.70 (34 participants) and 44.39 ± 5.56 (33). Multiplying the SDs by √n as one would for standard errors gives 33.2364 and 31.9398, matching the database's 33.24 and 31.94. Neither is feasible at the reported mean for this scale.

Using the unrounded products reproduces the deposited **g = 0.954326893404** to twelve decimals. Using the source labels gives **g = 5.525**. This extreme result needs independent scrutiny. The calculation identifies the numerical transformation, without establishing why it was made or validating the underlying measurements.

## Consequences and remaining checks

Holding all other estimates fixed, average endpoint effects within study ID and then equally across the 420 IDs with mean/SD outcomes (810 rows). The average increases from **0.798614 to 0.810481**. This is a sensitivity calculation across mixed populations and comparators, not a refitted meta-analysis. An individual contrast can be unusable while this summary barely moves. A range check will also miss errors that leave plausible spreads.

Nine flagged cells in five other IDs remain unresolved. In one, the [positive memory trial, Table 2](https://www.keeskorrelboom.nl/6197.pdf#page=5) also displays a baseline mean of 0.6 with SD 10.3 in the accessible text. Inspect the typeset original and any corrections before locating the error. We made no substitutions for these nine.

[Python screen](score_range.py) takes the [pinned CSV](https://raw.githubusercontent.com/metapsy-project/data-depression-psyctr/92cb46fb5aef1fa6ead13850d7887c3dc598d80d/data.csv) from Metapsy ([ODC-By](https://opendatacommons.org/licenses/by/1.0/)) and prints every flag. [Lean](ScoreRange.lean) proves the finite-list second-moment bound and its centred numerator for bounded natural scores. Instrument interpretation, rounding allowance and extraction checks are separate from the proof.
