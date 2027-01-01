# Were people working stone in the Yemeni foothills around 55,000 years ago?

> **Working reanalysis · open for review.** AI-assisted comparison of sediment ages and archaeological context. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Wadi%20Surdud). Original sample logs and dose measurements would allow a stronger check of the age models.

[How much of the ancient Red Sea coast remains above water?](TIHAMA.md)

**Yes, the sediment dates support activity near 55 ka. They give little leverage on whether the neighbouring tool assemblages represent successive populations.** At Shi’bat Dihya 1 (SD1), people selected stone from local tributaries. The foothills connect Yemen's highlands to the Tihama coastal plain. A group using both environments could leave thousands of flakes beside a stream and little accessible evidence along a now submerged shore. People living entirely inland could leave the same scatter.

[Delagnes and colleagues](https://doi.org/10.1016/j.jhevol.2012.03.008) discuss both the inland evidence and the difficulty of recovering old Red Sea coastlines. Unlike the [proposed late phase at KAM 4](KAMWATER.md), this occupation has sediment measurements on both sides of the tool layer.

## Start with the layers next to the tools

I read the sample positions from [Figure 2](https://hal.science/hal-01828536/document#page=5) and the selected ages from [supplementary Table S3](https://ars.els-cdn.com/content/image/1-s2.0-S0047248412000565-mmc1.doc). Ages in thousands of years increase into the past.

| Horizon | Above | Below | Model median | Middle 95% |
|---|---|---|---:|---:|
| SD1 | OSL10, 54 ± 5 | OSL11, 56 ± 5 | 55 | 45.7–64.3 |
| SD2 | OSL8, 52 ± 5 | OSL7, 56 ± 5 | 54 | 44.3–63.7 |

For SD2 I use the main concentration near the 5.6 m depth mark. Figure 2 also shows an isolated artefact higher up. OSL9 near OSL10 lacks a final age in Table S3. I model one event per horizon, with a uniform prior over 0–120 ka. At each candidate age I multiply the probability that the upper sediment is younger by the probability that the lower sediment is older, using independent normal age errors. This assumes correct stratigraphic association and imposes no duration for either occupation.

![Age estimates by sediment sample at SD1, then modelled age distributions for both tool horizons](surdud.png)

The dotted line marks the SD1 tool layer. SD1 is older than SD2 in **56%** of independent pairs of model ages. Assigning 4.5 ka of the 5 ka standard deviation to a common additive dating error across both sites raises that to 62%. If the shared errors are separate for each site it stays near 56%. The actual covariance is unknown. The plotted dashed lines show the marginal distributions with that shared component.

Moving to OSL19 and 18 at SD1 and OSL8 and 6 at SD2 moves the medians to 51.3 and 50.1 ka. Those pairs have inverted central estimates, so their fit depends on measurement error. These calculations isolate the dates. Field correlations between sections can add information on order.

## Why the choice of sediment model matters

Floods can bury grains before sunlight resets their luminescence. A central estimate may then look too old. Choosing the lowest estimated dose can also give undue weight to a few unusual grains. The supplement explains why the authors refit some mixtures or selected the dominant component.

For OSL11 the first fit assigns only 6% of measured portions to the low component. It gives **22 ± 5 ka** beneath a **54 ± 5 ka** sample. Under independent normal errors the chance of drawing ages in stratigraphic order is about three in a million. The selected OSL11 age is 56 ± 5 ka. Dividing its small-portion central dose by the dose rate gives about 53 ka. There is a good reason to distrust the initial low estimate here. Agreement after a selection process informed by stratigraphy cannot serve as a fully independent validation of that process.

I also checked the central part of the sequence, excluding the youngest and oldest samples as in the paper's discussion. Table S3 has 16 usable age rows there. Two are different grain sizes from OSL16. Retaining either one gives 15 distinct sample numbers. Their simple mean is 54.8–55.2 ka using selected estimates, 44.3–45.5 ka using first mixture estimates and about 56.9 ka using central dose divided by dose rate. These are sensitivity summaries across deposits. They do not measure how quickly the sequence accumulated.

## What was being eaten?

The [excavation results](https://hal.science/hal-01828536/document#page=6) describe 97 animal fragments. Teeth account for 33 assigned to families, including 12 bovid, nine equid, nine pig-family and three porcupine-family pieces. Another 42 poorly preserved postcranial fragments and 22 unidentified pieces complete the count. The methods wording overstates how many could be identified. One molar tentatively attributed to a wild ass supports a dry steppe interpretation. The surfaces were too altered to assess cut marks reliably.

The fragments follow the tool layer, so an association is plausible. They cannot establish a prey list, how meat was shared, or whether the occupants also ate marine foods. The strongest evidence for local activity is the stoneworking itself, including pieces that fit back together. The people who left them could have belonged to a wider [Southwest Asian network](OOAHUB.md). The dates cannot identify their ancestry or the direction in which they travelled.

## Reproduce

Run `sh replay_surdud.sh` here with uv and Lean via elan. The [code](surdud.py) contains a manual transcription of the needed values from supplementary Tables S1 and S3. The replay starts from those values. It cannot verify transcription or refit the original measurements. The publisher supplement used for the reading has SHA-256 `87ba16b827ec9104db6fbdfff286cdc6b65f7383093400b6c65449f806960ee3`. OSL16a and b denote 200–250 and 80–100 micrometre fractions respectively.

[Results](surdud.txt) · [Tests](test_surdud.py) · [Lean](Surdud.lean). Lean checks a lower bound on the error needed to reconcile the initial inversion and the nesting of the final point brackets.
