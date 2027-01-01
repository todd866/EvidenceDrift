# Did family ties reach the shore a century before the pots?

[Where did the fishing families go when fewer mounds were built?](MOUNDCOUNTS.md)

> **Working reconstruction · open for review.** AI-assisted radiocarbon sensitivity analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Southern%20Brazil%20marine%20carbon). An individual estimate of marine carbon in the dated collagen would improve the comparison.

A coastal family could welcome a spouse from the highlands long before anyone at home started making a new kind of pot. In southern Brazil the evidence for an early family connection survives a demanding check. **The burial with the strongest genetic signal is a poor clock for a hundred-year lead. Two older relatives provide a better reason to place some connections early.**

The distinction matters for reconstructing lost shores. A fishing economy can shape both who visits a settlement and how old its inhabitants appear to us. Marine carbon can make bone look older than material formed on land at the same time. If the two histories are dated differently, a sequence of migration followed by borrowing can appear even when the events overlapped.

## Which century?

[Ferraz et al.](https://doi.org/10.1038/s41559-023-02114-9) describe a burial near the top of Jabuticabeira II as preceding coastal pottery by about a century. Their methods explicitly flag the absence of a marine correction. [Toso et al.](https://doi.org/10.1038/s41598-021-02888-7) place initial local adoption around 1,200–900 calendar years before present and wider dispersal around 800–600. They use mixed calibration for people eating marine foods. The two clocks need comparing.

I recalibrated the late burial (MAMS-28359, 1,498 ± 23 radiocarbon years) against all 27 dates from 13 ceramic sites in [the regional database](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-021-02888-7/MediaObjects/41598_2021_2888_MOESM1_ESM.xlsx). The dated materials include bone, charcoal, shells and an otolith. None directly dates a pot. The first column below varies only the share of marine carbon in the late burial's collagen. That share can differ from the fraction of meals containing fish.

| Assumed marine carbon | Median calendar years BP | Earlier than 1,200 BP | Earlier than all 27 | More than 100 years before all 27 |
|---|---:|---:|---:|---:|
| 0% | 1,337 | >99.9% | 97% | 85% |
| 25% | 1,288 | 93% | 92% | 69% |
| 50% | 1,213 | 61% | 75% | 34% |
| Regional fallback of 52 ± 9% | 1,202 | 51% | 69% | 29% |
| 75% | 1,109 | 9% | 35% | 7% |

These are conditional model probabilities. The last two columns assume independent calendar dates after separate calibration. They compare the burial with sampled events. The third uses the older edge of a proposed regional window as a fixed benchmark. A century before that edge would require an age over 1,300 BP, which has just 0.23% probability under the fallback. The burial has evidence of a mixed diet, but the fallback comes from other people in Babitonga Bay. I would keep the 25% scenario live.

Two Tapera charcoal measurements have uncertainties of 180 radiocarbon years each. Omitting both raises the fallback probability of preceding all remaining contexts from 69% to 86%. This happens because broad dates can contribute an early extreme. Wood age and association with pottery also matter. Holding a common local marine offset fixed across all dates at four values from −155 to −87 years gives 29–31% for the century lead over all 27.

## The stronger case comes from a different family comparison

The [genetic comparison](SHELLMOUNDS.md) uses one member of a first-degree pair for its intermediate sample. That sample shows increased allele sharing with Kaingang references relative to the earlier group. The strength of the signal depends on the panel. Relationship to a reference population leaves the direction of travel open.

The pair's [reported measurements](https://static-content.springer.com/esm/art%3A10.1038%2Fs41559-023-02114-9/MediaObjects/41559_2023_2114_MOESM3_ESM.xlsx) are 2,145 ± 23 and 2,203 ± 24. Even assigning both entirely marine carbon gives central 95.4% ranges of 1,543–1,865 and 1,606–1,936 calendar years BP. This deliberately extreme assumption tests how far towards the present the dates could move in this model.

For either relative to miss a lead of more than 100 years over any sampled ceramic context, at least one of the following must happen.

* One of the relatives is 1,503 BP or younger. The two probabilities sum to about 0.574%.
* At least one ceramic context is older than 1,403 BP. The 27 probabilities sum to about 1.216%.

Adding those upper bounds gives less than 1.8% for failure, even allowing dependence among dates with these marginal distributions. I selected the threshold that minimises this sum. The bound holds at every threshold. It cannot cover missing sites, an incorrect reservoir model or mistaken archaeological associations.

My reconstruction favours some family connections before widespread ceramic adoption. I would leave open whether the later burial preceded local experiments with pottery. [A later Galheta IV study](https://doi.org/10.1371/journal.pone.0300684) dates an isolated tooth to 1,305–1,180 BP and raises the possibility of earlier activity there. A date for occupying a place cannot settle when people there started making pots. The regional workbook predates that study.

## Reproduce and check the clock

Run `sh replay_seaclock.sh` here with curl, uv and Lean via elan. The [script](replay_seaclock.sh) checks downloaded inputs by hash via the [analysis](seaclock.py). [Output](seaclock.txt) · [tests](test_seaclock.py) · [Lean](SeaClock.lean) checks the threshold implication and the arithmetic conditional on supplied tail bounds. The numerical calibration is outside the proof.

I used annual steps with a uniform prior from 0 to 4,000 BP (before 1950), linearly interpolated [SHCal20](https://doi.org/10.1017/RDC.2020.59) and [Marine20](https://doi.org/10.1017/RDC.2020.68), and a local marine adjustment of −126 ± 29 radiocarbon years unless specified. The code mixes carbon activities before converting back to radiocarbon age. It propagates independent curve and offset errors to first order, adds laboratory variance and integrates a Gaussian likelihood over uncertain marine fractions using 15-point Gaussian quadrature truncated to physical values. Increasing to 61 points left the printed results unchanged. The regional ceramics use the workbook's material fractions. There is no shared calibration-curve history, stratigraphic prior or regional density smoothing in the calculation.

This approximates individual calibrations. I did not reproduce the original OxCal intervals exactly. The atmospheric model places 92.1% of the late burial distribution within the published 1,313–1,406 BP range. For Galheta Beta-280010 the model puts 94.0% inside the genomic paper's range. Switching that sample to 50% marine and −87 ± 38 as in the later Galheta study yields 935–1,165 BP against their 931–1,173. These checks support the scale of the shift. Exact endpoints depend on curve mixing, rounding and interval construction.

Data credit to Toso et al. and Ferraz et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New aggregate comparisons. Calibration curves are retrieved from [IntCal](https://intcal.org/curves.html).
