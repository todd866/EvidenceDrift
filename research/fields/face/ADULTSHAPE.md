# Do later adults resemble younger adults in the same service?

> **Working reanalysis · open for review.** AI-assisted, with Gemini input on study design. Public US Army survey data, aggregate results only. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new).

**Two proportions give different answers in both sexes.** Ear length relative to face height was smaller among younger adults and also smaller in the later survey at matched ages. The ratio of the arc passing over the chin to the one passing underneath it was larger among younger adults and smaller in the later survey. The surveys measure external dimensions. They cannot tell us whether people looked younger to observers.

## Adults around age 35

We compared Regular Army personnel aged 30–40 in [ANSUR 1988 and ANSUR II](https://mreed.umtri.umich.edu/mreed/downloads.html). The age window includes 511 and 641 men and 482 and 291 women respectively. Each year of age gets equal weight within each survey and sex. These are repeated cross-sections. Service membership does not hold military occupation or retention fixed.

| Ratio | Sex | Later vs earlier at 30–40 (95% interval) | After body size adjustment | Ages 20–24 vs 30–40 in 1988 | Same age contrast in ANSUR II |
|---|---|---:|---:|---:|---:|
| Ear length / face height | Men | −2.58% (−3.51 to −1.58) | −2.82% | −3.99% | −1.99% |
| | Women | −1.15% (−2.33 to +0.01) | −1.20% | −1.48% | −0.98% |
| Chin arc / under-chin arc | Men | −1.33% (−1.72 to −0.96) | −0.90% | +1.19% | +0.92% |
| | Women | −1.04% (−1.55 to −0.53) | −0.63% | +1.05% | +1.16% |
| Face height / cheekbone breadth | Men | −0.23% (−0.94 to +0.50) | +0.50% | +1.32% | +0.31% |
| | Women | −1.33% (−2.23 to −0.37) | −0.53% | +0.36% | −1.04% |

The [full output](adultshape.txt) includes all ten dimensions, seven exploratory ratios and an ages 33–37 sensitivity check. The first two ratio directions persist in the narrower window. The unadjusted female ear ratio interval includes zero. We chose the examples after inspection. Treat the younger-adult comparisons as descriptive benchmarks with their own sampling error.

The arc under the chin increased more than the arc passing over it. Average weight rose about 8% in men and 7% in women. Conditioning on stature and weight attenuates the arc contrast, and changes the sign for male face height relative to cheekbone breadth. Body composition could itself be part of the developmental pathway. These adjustments cannot recover bone geometry or a causal effect of safety.

## Diverse histories and developmental cues

[Singh and Glowacki](https://www.sciencedirect.com/science/article/abs/pii/S1090513822000447) describe substantial variation in social organisation among non-agricultural societies. Consider two settlements with equally reliable fishing. One may protect children from violence through stable cooperative care. The other might sustain frequent conflict around valuable landing sites. A shared ecology leaves the cues children experience underdetermined.

A [meta-analysis of childhood adversity](https://pubmed.ncbi.nlm.nih.gov/32744840/) distinguished threat from deprivation. Exposure to threat was associated with earlier pubertal timing. A [randomised foster care study](https://pubmed.ncbi.nlm.nih.gov/30172435/) found faster height and weight growth following assignment to foster care. The intervention changed multiple conditions together. Neither result measures facial development in these soldiers.

A developmental response to changing conditions could alter group averages within one generation. For the safety hypothesis, compare changes across birth cohorts within communities where childhood exposure to violence changed at different times. Record nutrition, infection, caregiver continuity and household resources separately. Repeated facial measurements before and after puberty could distinguish a difference present in childhood from a change in growth rate and whether it persists in adulthood. The ANSUR files do not measure those childhood histories. Differences in sampling, ancestry composition, adult exposure, retention and observer technique also remain plausible.

## Measurement and replay

The [Army release](https://www.army.mil/article/188601/for_good_measure_natick_releases_raw_data_from_army_wide_anthropometric_survey) and [documentation archive](https://mreed.umtri.umich.edu/mreed/downloads.html) describe the source. The ANSUR II summary report, appendices F and G, cross-references the dimensions and rates them comparable to 1988. Face height here is menton to sellion, cheekbone breadth is bizygomatic breadth and both arcs run between the tragia. Check landmark and observer effects before interpreting small shifts. The Army comparison rating does not guarantee identical measurement error.

The [code](adultshape.py) selects 1988 component 1 and later Regular Army. It averages individual log measurements within age, averages equally across ages and exponentiates differences to obtain relative changes. Output dimensions are mm and weight is kg. Percentile intervals use 2,000 resamples of whole rows within survey, sex and age, with no sampling weights, site clustering or multiple-testing correction. For body size sensitivity, fit common slopes on log stature and log weight within sex after removing survey-by-age cell means. Subtract the slope-predicted log change from each dimension. All estimates describe the public samples.

Run `sh replay_adultshape.sh` here with curl, sha256sum, uv and elan. [Replay](replay_adultshape.sh) downloads four pinned public mirror files into temporary storage. Their lines matched the Michigan archive extracts after newline normalisation. It checks the report, [tests](test_adultshape.py) and [Lean](AdultShape.lean). Lean verifies only that a positive younger-adult contrast cannot produce a negative period contrast by nonnegative rescaling. That arithmetic constraint applies to exact inputs. It cannot settle population uncertainty or rule out regional [developmental plasticity](FACETEMPO.md).

[When was safety measured?](SAFETYTIME.md) follows the puberty evidence back to the original neighbourhood question.
