# Which tools were in use when the Tianyuan person lived?

> **Working analysis · open for review.** AI-assisted comparison of published dates. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Tianyuan%20and%20Shuidonggou). A directly dated workshop near the cave would carry much more weight than the regional comparisons here.

[Could freshwater foods affect the Tianyuan date?](TYFISH.md)

[What did the blade makers at Locality 1 select?](SDGONE.md)

**The closest match in time at Shuidonggou Locality 2 comes from the intervening layer where excavators reported ordinary flake production.** Two cores showing large-blade technology come from layers on either side. An earlier introduction followed by local persistence remains possible. So does intermittent contact between groups with different skills.

[Shang and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC1871827/) dated a Tianyuan femur to 34,430 ± 510 radiocarbon years BP and reported no stone artefacts at the cave. [Vallini and colleagues](https://pmc-oa-opendata.s3.amazonaws.com/PMC9021735.1/evac045_supplementary_data.pdf#page=3) used two Shuidonggou localities [821 km away](HUBTOOLS.md) to suggest an Initial Upper Palaeolithic tool tradition. Their table gives both ages as younger than 41,000 years. We examine Locality 2 alone. [Locality 1](https://www.sciencedirect.com/science/article/abs/pii/S004724841300002X) has its own substantial blade evidence.

## What connects the layers?

[The excavators](https://www.sciencedirect.com/science/article/pii/S1040618214002092) report blade cores in CL7 and CL5a and simpler production in CL6 and CL5b. [The later technology study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9555678/) places the earlier blade finds in trench 2. [Peng and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC7252617/) dated material in trench 3. Correlation between trenches, the grouping of CL5 subdivisions and the association of charcoal with tools all matter.

We recalibrated each sample separately on IntCal20. The Tianyuan median is 39,559 calendar years before 1950. The last column pairs independent calendar dates and asks how often they differ by at most 1,000 years. This illustrative window spans about 40 generations.

| Context | Charcoal dates | Median years BP | Within 1,000 years of Tianyuan |
|---|---:|---:|---:|
| CL7, earlier blade core | 1 | 42,294 | 0.028% |
| CL6, flake production | 1 | 40,245 | 65.98% |
| CL5, includes later blade core | 5 | 34,596–35,623 | at most 0.018% |

At 2,000 years the CL7 comparison reaches 10.73% and CL6 reaches 92.94%. The underlying dates could bracket a long period of blade use. These percentages concern charcoal and bone. They cannot estimate how likely a person was to make blades.

## Why published intervals overlap

All 18 measurement IDs, ages and errors in Table 1 match the [OxCal input](https://pmc-oa-opendata.s3.amazonaws.com/PMC7252617.1/pone.0232682.s005.txt). The underlying gravel charcoal is 36,980 ± 280 radiocarbon years old, **1,100 years younger** than the scattered charcoal in CL7. Independently calibrated dates place gravel, CL7 and CL6 in stratigraphic order in just 1.00% of combinations on IntCal13 and 0.83% on IntCal20. This diagnoses tension under independent dating assumptions. The authors explicitly allow outliers and warn about redeposition in a lake marsh.

In their [Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC7252617.1/pone.0232682.s002.docx), the 95.4% interval for CL7 charcoal OZV658 changes from 42,734–41,854 to 42,564–39,843 BP after modelling. Against the [published Tianyuan interval](https://pmc-oa-opendata.s3.amazonaws.com/PMC8026394.2/EMS115988-supplement-Supp_Info_1_10.pdf#page=9) of 40,850–38,070 BP, a 1,004-year gap becomes a 1,007-year overlap. This comparison of printed endpoints mixes calibration editions. Both common-curve calculations appear in the [results](sdg.txt).

On IntCal20, retaining only correctly ordered triples raises CL7 proximity within 1,000 years from 0.028% to 0.25%. Giving each sample a 5% chance of a uniform displacement up to 5,000 calendar years either way before imposing order raises it to 6.37%. At 1% and 20% the corresponding results are 3.33% and 9.18%. These are sensitivity scenarios. The published model uses a different outlier distribution, additional dates and phase boundaries.

The site supports a history of access to large-blade technology in northern China. A claim that the Tianyuan ancestry branch carried that particular skill requires several more links. Movement of people, transmission of skills and continuing local manufacture could each have a different geography.

## Reproduce

Run `sh replay_sdg.sh` with uv, curl and elan. [Python](sdg.py) verifies the inputs, reads both tables and the model script and uses the annual [calibration method](NEGEV.md) over the full span of [IntCal13](https://doi.org/10.2458/azu_js_rc.55.16947) or [IntCal20](https://doi.org/10.1017/RDC.2020.41). For each possible CL7 age it multiplies the age weight by the fractions of gravel dates at least as old and CL6 dates at least as young. [Tests](test_sdg.py) compare the sums with direct enumeration. [Lean](Sdg.lean) checks only the interval arithmetic.
