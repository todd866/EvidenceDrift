# Did people overwinter at Bacho Kiro?

> **Working source audit · open for review.** AI-assisted reconstruction of archived temperature summaries and checks on the seasonal interpretation of bones. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Bacho%20Kiro%20seasonality). The most helpful addition would link individual age estimates to human modifications and dated occupation surfaces.

[Which teeth have seasonal strontium measurements?](BACHOSR.md)

**Some cold-season use is plausible. Continuous residence through a winter remains uncertain.** The people who brought [distant flint](BACHOFLINT.md) into this Bulgarian cave around 45,000 years ago faced a demanding inland climate. Short visits, repeated seasonal movements and a longer stay could leave much the same record after deposits accumulated over many years.

## A sign changes the climate history

The [2024 lithic paper](https://doi.org/10.1371/journal.pone.0307435) describes Layer I as warmer than J and gives +3.4 ± 2.5°C for the annual mean. The [original isotope study, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8457653/#F2), its [archived reconstruction](https://files.osf.io/v1/resources/tk9dc/providers/osfstorage/60e2f405ef8b3f03abbe0596) and the [faunal manuscript, PDF p. 48](https://centaur.reading.ac.uk/117104/1/BK_Main_2021.pdf#page=48) agree on a below-freezing central estimate. The sign appears to have been lost in the later account.

| Original plot series | Earlier N1-J | Later N1-I & I |
|---|---:|---:|
| Summer | 22.3 ± 5.2°C | 3.1 ± 3.6°C |
| Annual | −1.1 ± 3.3°C | **−3.4 ± 2.5°C** |
| Winter | −19.7 ± 4.1°C | −10.6 ± 2.9°C |

The corrected annual difference is −2.3°C where the later quotation implies +4.5°C. The published compound error ranges overlap. The winter estimates move in the opposite direction to the annual means. The researchers used different procedures for the annual midpoint and seasonal extremes and caution that seasonal variation may be underestimated.

## Which teeth carry the estimate?

I applied the [plotting script's selection](https://files.osf.io/v1/resources/tk9dc/providers/osfstorage/60e2f439f83de2039eafdcf5) to the archived CSV. The annual series uses unmodelled two-point midpoints. The Layer I estimate combines equids and bovines, whereas J uses equids alone. The 11 annual observations for Layer I come from just four teeth.

| Find layer | Teeth | Annual observations | Mean enamel oxygen isotope value per tooth, ‰ |
|---|---:|---:|---|
| N1-H/I contact, equids | 2 | 7 | 12.70, 11.65 |
| N1-I, equid | 1 | 2 | 12.80 |
| N1-I, bovine | 1 | 2 | 12.15 |

The [supplement, p. 2](https://pure.mpg.de/rest/items/item_3342394_15/component/file_3342399/content#page=2) explains why the authors include the contact in the occupation complex. The equid-only annual reconstruction is −4.6°C and the single bovine gives +2.8°C. Differences in conversion between species matter.

With one vote per equid tooth in the [midpoint data](https://files.osf.io/v1/resources/tk9dc/providers/osfstorage/60e2f3edf83de20396b05ed4), the Layer I complex averages 12.38‰ against 13.55‰ in J. The difference stays negative after removing any single tooth (−1.62 to −0.72‰). Even the sole equid from N1-I proper falls below both J teeth. There are only ten ways to divide five teeth into groups of three and two. The observed three have the lowest mean. That is a descriptive ordering with limited resolution. We did not refit the isotope-to-temperature calibration.

## What the bones can date

[Smith et al., Table 7, PDF pp. 40–41](https://centaur.reading.ac.uk/117104/1/BK_Main_2021.pdf#page=40) list twelve unfused elements. Ten are from Layer I and two from the I/J contact. An unfused bone can come from an animal that died well before the usual age of fusion. Converting the first or last fusion age to a season therefore gives a developmental boundary. The death may fall in an earlier season.

For a deliberately simple check, assume May births as in the discussion and count age in completed months. Assign the presumed fetal deer element to April. For the other nine rows, require death strictly before the first fusion age. This deliberately excludes some possible later deaths. Six rows still permit an entire annual cycle. All nine allow a death in any month from May through September.

The [report](bachoseason.txt) gives two assignments in table order. One puts all ten deaths in April and May. The other spans April, May, August, September and December. Both satisfy those age restrictions. These examples test the fusion table alone. They assume separate animals where needed and omit survival, transport and recovery biases.

Other evidence deserves weight. The faunal study describes young equids in spring and bear deaths around hibernation, with substantial evidence of human processing of bears. Natural deaths in the den could supply carcasses. The [climate supplement, pp. 5–6](https://pure.mpg.de/rest/items/item_3342394_15/component/file_3342399/content#page=5) also reports colder-season clues from equids and bears across the early layers. Establishing a winter visit would be easier with a seasonally diagnostic specimen carrying direct evidence of prompt human processing.

Even secure evidence of visits in all seasons could come from different years. The archaeological record here supports adaptation to cold inland conditions. It leaves open whether the same group stayed through winter, whether people travelled to obtain stone or received it from others, and how often the cave was resupplied.

## Reproduce

Run `sh replay_bachoseason.sh` here with curl, uv and Lean via elan. The [analysis](bachoseason.py) verifies five source hashes and reads Table 7 and the two CSV files. [Tests](test_bachoseason.py) check tooth counts, ordering and shifting the birth month. [Lean checks](BachoSeason.lean) cover arithmetic and possible ages conditional on the stated assumptions.
