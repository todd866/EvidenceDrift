# Did the people and the pots arrive together?

[How much does a marine diet change the chronology?](SEACLOCK.md)

> **Working reconstruction · open for review.** AI-assisted reanalysis of published genetic statistics. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Galheta%20burial%20crosswalk). A crosswalk between the excavation and laboratory burial numbers would be particularly helpful.

A family could keep returning to an old coastal burial place after one of its members married into a community from the highlands. Another family could start using pottery made in a highland tradition while continuing to marry neighbours along the shore. In southern Brazil, **the strongest genetic affinity to the study's Kaingang reference occurs in a late burial at the shell mound, even though it is the nearby fish mound that has the distinctive pottery.**

I would put a history involving both family connections and the circulation of skills ahead of one in which a single incoming population brought everything together. The evidence for a change among people buried at the shell mound is stronger than the evidence for how the pots travelled. A few migrants who made pots but were buried elsewhere could produce a similar record.

## Four samples in a coastal world

[Ferraz et al. (2023)](https://doi.org/10.1038/s41559-023-02114-9) describe three samples from Jabuticabeira II. E is the older group around 2,400 years ago, with 12 people retained from 14. M represents one of two first-degree relatives around 2,200 years ago. L is one person from the top of the shell deposit around 1,300 years ago. G is one person from Galheta IV, a fish mound with Itararé-Taquara ceramics. These are approximate study labels. M and L alone cannot trace the changing composition of a village.

[Mendes Cardoso et al. (2024)](https://doi.org/10.1371/journal.pone.0300684) describe 190 pottery fragments scattered across Galheta IV and similarities in vessel forms to places both north and south along the coast. Some mortuary practices continued and others changed. A pot, a visiting potter and a local apprentice could each carry a technique across a marriage boundary. The fragments cannot tell us whether the excavated person made or used one.

## Compare people directly

I took the published f4 statistics in the form f4(Mbuti, reference, first sample, second sample). Positive values mean more allele sharing with the reference for the second sample relative to the first. The historical reference is a Kaingang burial from about a century ago. The other panel uses present-day Kaingang data. These are indicators of shared ancestry. They cannot assign language, political allegiance, birthplace or a proportion of highland ancestry.

| Comparison | Historical reference, f4 × 1,000,000 (Z) | Present-day reference, same units (Z) |
|---|---:|---:|
| E to M | 1,936 (2.95) | 2,145 (3.25) |
| E to L | 3,965 (4.85) | 3,802 (4.66) |
| M to L | 1,433 (1.35) | 650 (0.60) |
| E to G | 1,464 (1.73) | 478 (0.51) |
| G to M | 351 (0.30) | 1,289 (0.93) |
| G to L | 3,704 (2.68) | 2,836 (1.83) |

The two panels share ancient samples. The Z values measure distance from zero in reported standard errors. The largest contrast, E to L, survives changing reference. The data are compatible with most of that shift having happened by M. They give little resolution between M and G. For G to L the approximate 95% intervals are 997 to 6,411 and −206 to 5,878. These are descriptive intervals based on published rounded estimates and Z values, without correction for multiple comparisons or uncertainty about who was buried.

I also varied the comparison population in f4(Mbuti, coastal sample, alternative, present-day Kaingang). **All nine alternatives rank the point estimates E < G < M < L.** G has positive scores in all nine. Calling it a population without such ancestry would go beyond the data. The nine comparisons reuse both the reference and the same ancient people. The direct tests above show how uncertain the small differences remain.

### Why the steps do not add up

On exactly the same genetic markers with identical weights and reference, the difference E to M plus M to L would equal E to L. The present-day panel gives 2,145 + 650 = 2,795 against 3,802 directly. Those tests use 147,423, 69,527 and 93,339 markers respectively. Forcing them onto a single scale requires moving at least one estimate by at least 1,007 / 3 units. The corresponding historical discrepancy is 596. Rounding cannot explain either gap. Changing marker sets can break the identity, and sampling uncertainty is substantial. This is a reason to use the direct tests and avoid inferring a rate of population change from these steps.

## Which burial belongs to G?

[Genomic Supplementary Data 1](https://static-content.springer.com/esm/art%3A10.1038%2Fs41559-023-02114-9/MediaObjects/41559_2023_2114_MOESM3_ESM.xlsx) assigns the retained Galheta group to burial 03b in S1A, with date code Beta-280010. Burial 05 appears in S1B among samples with insufficient DNA. The 2024 paper's discussion attributes the coastal affinity to burial 5. Its [Table 2](https://doi.org/10.1371/journal.pone.0300684.t002) associates Beta 280010 with burial 3, a multiple burial, and MAMS-40646 with burial 5.

The same Beta measurement (1,360 ± 40 radiocarbon years) has published calibrated ranges of 1,347–1,176 and 1,173–931 years before present. The later study models a half-marine diet and a regional reservoir correction. The burial label and the calibration are separate questions. I use the genetic study's group for the comparisons and leave individual isotope histories unlinked. Collection renumbering or a later reassignment could matter here. A dated bone from a multiple burial also needs an explicit link to the sampled person.

## What carries back to earlier shores?

At [Qafzeh](../ecology/TERRACE.md), a shell bears witness to a connection with the sea while the measured brows belong to other layers. In Brazil, even with DNA and a surviving pottery assemblage, the history of family ties is clearer at the place with the longer sequence of burials. If we had recovered only the pottery site, we would have missed the strongest evidence of changing genetic connections nearby. Conversely, with only the shell mound we could have mistaken one family's history for a regional transition.

The Brazilian case supplies an example of what different samples preserve. It gives no date or ancestry estimate for Pleistocene coastal societies. Who could marry, whose children learned the craft and who retained [rights at a fishery](../ecology/SUCCESSION.md) remain distinct historical questions.

## Reproduce

Run `sh replay_shellmounds.sh` here with curl, uv and Lean via elan. The [script](replay_shellmounds.sh) retrieves and hash-checks [Data 2](https://static-content.springer.com/esm/art%3A10.1038%2Fs41559-023-02114-9/MediaObjects/41559_2023_2114_MOESM4_ESM.xlsx) (all f4 tests) and [Data 5](https://static-content.springer.com/esm/art%3A10.1038%2Fs41559-023-02114-9/MediaObjects/41559_2023_2114_MOESM7_ESM.xlsx) (S5B, both blocks). [Code](shellmounds.py) checks reversed duplicates and compares estimates across alternatives. [Output](shellmounds.txt) · [tests](test_shellmounds.py) · [Lean bounds](Shellmounds.lean) for the arithmetic discrepancies in integer millionths. The burial and dating crosswalk was checked manually. The calculations use published summaries and do not rerun genotype estimation.

Credit to Ferraz et al. and Mendes Cardoso et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New comparisons and interpretation. No genomes or personal records included.
