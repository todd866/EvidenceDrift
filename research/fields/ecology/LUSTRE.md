# Where did people prepare silcrete as the shore retreated?

> **Working analysis · open for review.** AI-assisted reanalysis of an open archaeological dataset. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Pinnacle%20Point%20lustre). The original conventions for blank and zero surface areas would help most.

Imagine a party collecting silcrete at an outcrop. They can remove the rough outer layer there, carry the stone back and heat it, or carry whole nodules and do more of the work near the cave. A party that prepares stone beside the sea might leave the first flakes at a camp now underwater. In each case people can know the same technique. What changes is the distribution of work and waste.

[Wilkins et al. (2017)](https://doi.org/10.1371/journal.pone.0174051) infer more preparation before heating at Pinnacle Point 5–6 during glacial marine isotope stage 4, when the shore was generally farther away. They cite dull pieces and cortex, the natural exterior of the stone. I checked how often these features occur together and how their recording varies. A dull surface may indicate removal before heating. It does not by itself establish that the remaining stone was heated later.

## A reversal in the visible evidence

The published frequencies reproduce. Each fraction counts pieces lacking visible lustre among those scored. The largest batch is the recording code with the most MIS 4 silcrete, selected by size. The other column combines five codes. These groups can sample different parts of the site.

| Stage, oldest first | All scored | Largest batch | Other batches |
|---|---:|---:|---:|
| MIS 5 | 88/755 (11.66%) | 40/90 (44.44%) | 48/665 (7.22%) |
| MIS 4 | 906/5,309 (17.07%) | 853/4,214 (20.24%) | 53/1,095 (4.84%) |
| MIS 3 | 93/1,472 (6.32%) | 18/102 (17.65%) | 75/1,370 (5.47%) |

**From MIS 5 to MIS 4 the pooled percentage rises while both columns fall.** The largest batch grows from 12% of the scored material to 79%. Every fixed mix of the two columns gives a decline. Restricting to flakes and blades including fragments also gives declines within both groups, from 30/73 to 523/3,117 and from 35/569 to 35/894.

Two of the six individual codes rise. Giving all six equal weight yields 13.24%, 8.24% and 8.40% in chronological order. Within each combination of code and artefact class present in both stages, I weighted the percentage difference by the smaller of its two sample sizes. This gives MIS 4 minus MIS 5 of −4.90 percentage points across 27 combinations. MIS 4 minus MIS 3 is −0.31 points under the same procedure with different shared material.

Within MIS 4 alone I compared batches using the same artefact class and spatial cell. At cube widths of 0.25, 0.5 and 1 in the recorded coordinates, with the grid origin either unchanged or shifted half a cell in all dimensions, the largest batch has 4.68 to 13.75 points more dull pieces. Coverage is limited. The sum of smaller cell counts ranges from 48 to 512 across 5,290 spatially recorded pieces. Nearby objects can span different occupations. Neither matching nor pooling can separate recording practice from actual differences among deposits.

## Did the same pieces retain cortex?

I counted partial or full cortex on dull pieces. For each stage the lower bound counts only recorded positives. The upper bound includes all dull pieces with cortex missing. The denominator remains all pieces scored for lustre.

| Stage | Dull with cortex | Dull with cortex unknown | Possible joint share |
|---|---:|---:|---:|
| MIS 5 | 26 | 11 | 3.44–4.90% |
| MIS 4 | 219 | 527 | 4.13–14.05% |
| MIS 3 | 18 | 6 | 1.22–1.63% |

**The MIS 4 excess over MIS 3 survives every assignment of these blanks. The comparison with MIS 5 can go either way.** All 527 MIS 4 blanks in this calculation come from the largest batch. These bounds cover only missing cortex among pieces with a lustre score. They do not address omitted artefacts or differences in classification.

## A second surface measure has a different denominator

The [supplementary recording form](https://doi.org/10.1371/journal.pone.0174051.s001) asks about surviving preheat surface area conditional on visible lustre. I restricted this calculation to lustrous pieces. There are also 59 entries for that area without an affirmative lustre score across the three stages. The form may differ from earlier recording practice.

Among lustrous MIS 4 pieces the largest batch records 459 positive preheat areas, zero explicit zeros and 2,902 blanks. The other batches give 178 positives, 845 zeros and 19 blanks. Omitting blanks gives a rise from 124/610 (20.33%) in MIS 5 to 637/1,482 (42.98%) in MIS 4. Counting every blank as zero gives a fall from 124/667 (18.59%) to 637/4,403 (14.47%). These are sensitivity checks. The workbook alone cannot tell us which blanks are unexamined, indeterminate or implicit zeros.

## A history of work across places

The [increased use of outcrop stone](COBBLES.md) and [smaller stone products](EDGEYIELD.md) remain relevant. Within MIS 4 both lustrous and dull pieces have a median mass of 0.5 g among those weighed. Mean edge per gram rises from MIS 5 to MIS 4 in both scored groups, from 28.58 to 58.34 for dull pieces and 36.86 to 67.91 for lustrous ones. Only 33 earlier and 156 glacial dull pieces have that ratio. A changing mix of lustre scores alone cannot account for both increases.

I would reconstruct changes in procurement and the size of transported or discarded products with greater confidence than a peak in preparation at the cave. The latter remains plausible. Refitting successive flakes to the same core across a change in surface texture, with independently recorded heating evidence and deposit locations, would connect the stages of work more directly. An inventory confined to one cave still misses activity elsewhere.

## Reproduce

Run `sh replay_lustre.sh` with curl, sha256sum, uv and elan. The [replay](replay_lustre.sh) verifies three supplementary files from Wilkins et al., PLOS ONE, CC BY. The [analysis](lustre.py) checks the conditional prompt and reproduces the [S4 Table D](https://doi.org/10.1371/journal.pone.0174051.s004) counts from [S5](https://doi.org/10.1371/journal.pone.0174051.s005). [Results](lustre.txt) · [tests](test_lustre.py) · [Lean](Lustre.lean). Lean checks the two-batch reversal for any common nonnegative integer weights with positive sum, the later cortex bound and the change in direction under the two blank conventions. No calculation treats the pieces as independent decisions.
