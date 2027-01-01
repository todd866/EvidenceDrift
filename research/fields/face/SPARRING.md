# Where do blows land when nobody has to report an injury?

[Do fewer stoppages account for the win advantage in a professional fight archive?](RING.md)

> **Working note · open for review.** AI-assisted comparison of published video counts with a contact simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sparring%20locations). Please check the manual reading of Figure 4.10 and the proposed mapping of heights.

**Video coders placed 1,371 of 2,027 frontal contacts in the upper two zones of a helmet diagram (67.6%).** Even keeping all four zone counts fixed and in order, two plausible mathematical assignments within those zones can reverse which rim protects the model eye more on one skull. On the other skull the brow wins throughout the same exercise.

## What the camera adds

The [2021 thesis](https://openrepository.aut.ac.nz/server/api/core/bitstreams/aceed380-0c1c-42e0-acd1-7a0f173cc3c4/content) followed seven amateur boxers through 115 included sparring rounds. Sixty additional rounds were excluded, mostly for equipment or video problems. The design counts contacts without requiring an injury, unlike [hospital comparisons](PAIRED.md). The [later article](https://doi.org/10.1007/s10439-023-03369-w) describes the same size study and 5,168 coded events. I count this as one study and use the thesis version throughout.

Chapter 4, Table 4.2 reports 2,608 definite impacts and 352 prolonged contacts. Some were blocked or glancing. A further 1,038 probable impacts fall outside this comparison. Figure 4.5 shows the common headgear diagram on which coders marked locations. Figure 4.10 gives these counts, transcribed from the labels on PDF page 88.

| Location | Top | High | Low | Bottom | Total |
|---|---:|---:|---:|---:|---:|
| Front | 279 | 1,092 | 595 | 61 | 2,027 |
| Left | 53 | 203 | 128 | 14 | 398 |
| Right | 71 | 236 | 131 | 23 | 461 |
| Back | 3 | 26 | 41 | 3 | 73 |

The chart totals 2,959. The table totals 2,960. I cannot tell whether an event lacked location, the analysis sets differed, or a label changed. **If** the chart covers the same events except one, allocating that event anywhere and removing all 352 prolonged contacts leaves a sharp range of 60.8% to 81.9% upper among definite frontal impacts. The endpoints put the extra event below or above and remove every prolonged contact from the opposite band. These bounds describe missing cross-classification. Repeated blows on seven people don't supply thousands of independent estimates of human behaviour.

## Can this locate the pressure on the brow?

I reused the [two-skull experiment](TRANSFER.md) at middle energy with vertically paired contacts. Its seven heights describe where the centre of an incoming pair is aimed relative to the eye. A mark on a helmet describes where contact was seen. Direction, guard, glove size, headgear thickness and rotation intervene. Some frontal contacts may miss the orbital region entirely. The following assignments deliberately force all of them onto the grid to test how much the counts constrain the result.

First give the top and high zones equal weight per path within the combined +8 and +12 band, and spread the rest evenly across −12 through +4. The 67.6% share falls below the reference CT crossover of 84.59%. Upper contacts would need **2.63 times** the weight per event of lower contacts for parity in that scenario. This is the ratio of crossover odds to observed zone odds. Differences in energy or relevance to the orbit could change the weighting. The data do not measure that factor.

Now preserve the four zones separately. Assign top to +12, high to +8, low to −4, 0 or +4, and bottom to −12 or −8. Each height averages over 18 paths. For each zone, let its entire count move between its allowed heights. The extremes put each count at its least or most favourable height. The middle column distributes events uniformly within each zone.

| Surface and patch distance | Minimum | Uniform | Maximum |
|---|---:|---:|---:|
| Atlas 25 | +0.845 | +0.975 | +1.153 |
| Atlas 19 | +0.520 | +0.611 | +0.740 |
| CT threshold 1500, 25 | −0.238 | −0.100 | +0.039 |
| CT threshold 1500, 19 | −0.273 | −0.107 | +0.091 |

Positive values mean greater average reduction in eye spring compression with the upper patch. Negative values favour the lower patch. The CT range crosses zero at both other segmentation thresholds as well. Units are specific to each model. These are scenario ranges, with no calibration to injury or fitness.

One concrete reversal uses the CT at 1500 and patch distance 25. Keep every bottom contact at −8. Assign the 595 low contacts to either 0 or +4. The brow wins when **at least 425** go to +4. At 424 the lower rim wins. The precision belongs to the calculation. The chart cannot distinguish these assignments.

## Which contacts were direct?

Figure 4.9 gives 831 direct and 2,129 indirect events for the mouthguard comparison. The chapter reports direct shares of 30% for impacts and 11% for prolonged contacts. Even accepting those classifications, the margins leave considerable freedom. [Two hypothetical tables](sparring.txt) place 500 direct definite impacts in front, with either zero or all 500 in the upper band. Both satisfy the selected margins and rounded percentages, putting the one unallocated event outside the frontal counts. Rows are direct definite, indirect definite, direct prolonged and indirect prolonged. Columns are upper front, lower front and remainder. The number 500 is illustrative. The two coders also classified 31% versus 73% as direct in the reliability comparison (PDF p. 84).

For a history of fighting, I would give greatest weight to the recurring high-contact mechanism. The distribution of exposure remains unresolved. A guard can redirect a blow onto the defender's glove. Headgear changes what contacts first. A rule against certain strikes changes which blows are attempted. Two communities could have the same frequency of disputes and different risks to the eye. These data cannot rank ancestral groups by violence or infer their politics from brow shape.

A useful missing measurement is the incoming trajectory registered to the moving eye and rim, linked to directness, contact duration and impact energy, including contacts with no injury. The thesis describes recording point coordinates. Even those would require a conversion from the helmet diagram to individual anatomy.

## Replay

Run from this directory. The [script](sparring.py) uses the published [aim rows](transfer.txt). See the [underlying replay](TRANSFER.md#replay) to regenerate them. No video or individual records are included.

```sh
set -eu
python3 sparring.py > /tmp/sparring.out
diff -u sparring.txt /tmp/sparring.out
python3 -m unittest test_sparring
lean +leanprover/lean4:v4.36.0 Sparring.lean
```

Optional source check with curl and uv. This verifies the table counts and image hashes for Figures 4.9 and 4.10. The labels inside the images still require visual review.

```sh
curl -fLsS --retry 3 'https://openrepository.aut.ac.nz/server/api/core/bitstreams/aceed380-0c1c-42e0-acd1-7a0f173cc3c4/content' -o /tmp/sparring.pdf
uv run --python 3.13 --with pymupdf==1.28.2 python sparring.py /tmp/sparring.pdf > /tmp/sparring-source.out
diff -u sparring.txt /tmp/sparring-source.out
```

[Tests](test_sparring.py) enumerate the missing-event bounds, check the margins and compare all four-zone extrema with direct enumeration. [Sparring.definite and Sparring.switch](Sparring.lean) prove the bounds and the 425 crossing conditional on the inputs, allowing for rounding of the simulation totals. The printed weight of zero for the atlas means the upper patch already wins with no high contacts under the two-band uniform assumption. No nonnegative weight gives parity there.
