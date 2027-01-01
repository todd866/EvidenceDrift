# Did the later Boker Tachtit tools come early enough to reach Bulgaria?

> **Working analysis · open for review.** [Corrections welcome](https://github.com/todd866/LeanScience/issues/new?title=Boker%20Tachtit%20dates). AI-assisted recalibration of published measurements. The association between charcoal and the start of tool production matters more here than another decimal place in a date.

[How do the Siberian genome and bone dates compare?](USTDATE.md)

**The answer changes within one archaeological layer.** Two charcoal samples from the base would allow a substantial head start over the oldest dated Bacho Kiro person in our comparison. The charcoal found among the tools usually comes too late even before allowing time for travel. The first question is which event each piece of charcoal dates.

[Vallini and colleagues, supplement p. 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC9021735.1/evac045_supplementary_data.pdf#page=2) list Boker Tachtit layer 4 in the Negev among Levantine sites preceding an expansion. Their regional hypothesis does not require departure from this campsite. We ask how well this particular example establishes the sequence.

## What counts as the beginning?

[Boaretto and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC8237571/) place an early Emirian occupation around 50–49 thousand years ago and a second phase around 47 thousand years ago. Both fall under their Initial Upper Palaeolithic label. Their case for early occupation includes samples 8162 and 8155 associated with artefacts. Sample 7740 comes from below the early tools. We do not use it to date layer 4.

[Zilhão and colleagues](https://doi.org/10.1016/j.qeh.2024.100037) distinguish the Emirian from the industry in layer 4. They treat the two basal dates as maximum ages and give particular weight to RTD-7736 in the body of the layer. We took the four raw charcoal measurements from their Boker Tachtit discussion. The table treats each of three samples in turn as if it dated a departure. These choices deliberately span different readings of the stratigraphy.

| RTD sample | Radiocarbon years BP | Mean calendar years BP | Earlier than CC7-335 | Earlier by at least 790 years |
|---|---:|---:|---:|---:|
| 7739, base | 43,972 ± 610 | 46,375 | 96.32% | 74.47% |
| 7741, base | 44,314 ± 634 | 46,689 | 98.52% | 85.73% |
| 7736, among tools | 41,828 ± 391 | 44,635 | 17.33% | 0.51% |

These percentages measure how often **independently paired calendar dates** leave the indicated time. They give no probability that a migration occurred. We compare all four early Bacho Kiro specimens in [Table S1.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8026394.2/EMS115988-supplement-Supp_Info_1_10.pdf#page=9) because a later death is an easier target. Using AA7-738 instead of CC7-335 raises the last cell to 93.50%. Even the earliest sampled death could follow local arrival by generations.

## How much depends on the clock?

The [rounded straight-line distance](HUBTOOLS.md) is 1,580 km. At an illustrative 50 km of net advance per 25 years the minimum delay is 790 years. Doubling that pace raises the 0.51% to 3.63%. A relay of teaching could move faster. An earlier unobserved start also changes the result. Moving departure 500 calendar years before 7736 raises simple priority from 17.33% to 55.46%. If old wood makes the charcoal 500 years older than the fire, priority falls to 2.20%.

Shared calibration uncertainty can couple the dates. For **any** dependence preserving our separate date distributions, a 790-year lead for 7736 requires either charcoal older than 45,217 BP (3.13443%) or CC7-335 at most 44,427 BP (2.73776%). Adding gives an upper bound below 5.88%. With no travel requirement beyond strict priority, the upper bound rises to 50.14%. These bounds allow extreme dependence. They do not cover changes to either distribution.

This weakens the case for using that particular fire as a departure marker. It leaves space for earlier regional dispersal, skills spreading between established neighbours, or related techniques developing independently. The older basal charcoal cannot tell us when manufacture began. The younger charcoal cannot tell us how long it had already continued. Neither establishes a coastal or inland homeland.

## Reproduce

Run `sh replay_negev.sh` with curl, uv and elan. [Code](negev.py) checks the [IntCal20 curve](https://doi.org/10.1017/RDC.2020.41) file hash, interpolates the mean and standard deviation annually and evaluates a normal measurement likelihood with laboratory and curve variances added. The prior is uniform from 0 to 55,000 calendar years BP. No stratigraphic ordering, reservoir adjustment or extra contamination model enters. Our equal-tail 95.4% interval for 7736 is 44,022–45,266 BP against the published 44,068–45,280. The independently calculated mean for CC7-335 is 45,085 against 45,120 in Table S1.1. This approximation differs from OxCal.

[Full results](negev.txt) include Siberia and China, three speeds and bounds obtained by scanning every calendar cutoff in both directions. [Tests](test_negev.py) compare the bounds with exhaustive pairings of small distributions with ties. [Lean](Negev.lean) proves the calendar implication used in the upper bound. The numerical calibration and archaeological interpretation remain outside the proof.
