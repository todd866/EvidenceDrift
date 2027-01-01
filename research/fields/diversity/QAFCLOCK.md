# How far from the sea were the people who wore shells at Qafzeh?

> **Working reanalysis · open for review.** AI-assisted digitisation and terrain modelling. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Qafzeh%20dating). A sample register linking the two tooth series and the dose calculations would help most.

[Was Skhul on the way to the sea?](SKHUL.md)

**People carried Mediterranean shells inland and probably wore them on fibre. We can place that practice in the Levant much more securely than we can date a particular journey.** At around 94,000 or 109,000 years ago the model coast lies about 37–38 km away. At 121,000 years ago it lies about 25 km away. Those ages have different kinds of support.

The difference matters for reconstructing how people lived. A trip from the cave and back, even to the nearest patch of shore, could involve roughly 50–76 km of walking before searching for shells. Someone moving between seasonal camps might have carried them with little extra travel. A visitor might have passed on a finished ornament. Both histories put coastal knowledge or goods within reach of an inland household. Neither requires that the people buried here spent their lives on the coast.

![Dates by layer on the left and distance to Mediterranean water on the right](qafclock.png)

The shaded rows count the five valves [examined for wear](../ecology/QAFZEH.md). Points are published age estimates for **burnt flint and animal teeth**, with small vertical offsets for readability. Several estimates use the same material. The band on the right shows three global sea-level scenarios. It does not measure local shoreline uncertainty.

## Follow the layers

The [wear study](https://doi.org/10.1371/journal.pone.0234924) discusses ages near 92 and 120 thousand years. [Grün and Stringer, Figure 41B and accompanying text](https://doi.org/10.1016/j.quascirev.2023.108379) give a site-wide weighted mean of 121 ± 8 thousand years for combined uranium-series and electron spin resonance dating of faunal material. They average subsamples within teeth first and report two-sigma uncertainty on weighted means.

Here are simple means of the plotted points in the three relevant layers, in thousands of years. We keep the alternative uranium uptake histories separate.

| Layer | Shells examined | Heated flint | Early uptake | Linear uptake | Combined |
|---|---:|---:|---:|---:|---:|
| XXI | 2 | 93.7 (3) | 97.8 | 119.6 | 109.2 |
| XXII | 1 | 87.7 (3) | — | — | — |
| XXIV | 2 | — | — | — | — |

The five points in each tooth series for XXI all carry the prefix 369. Dropping one of 369A–E at a time gives combined means of 106.0–112.5 thousand years. These are five labelled estimates and may share sources of error. The two deeper layers lack corresponding tooth points in the panel. XXIV lies below the deepest plotted flint. No individual shell is dated by this calculation.

## Why the site average is a difficult clock

The combined series gives about 166 thousand years in XV, then 109, 121 and 109 thousand years in XVII, XIX and XXI. These figures weight each sample prefix equally within a layer. The order reverses even before we get to the shells. The 15 combined points average 120.8, close to the published weighted result. Giving the six prefixes equal weight gives 128.6 instead. We cannot reconstruct the original weights from the point centres. Prefix 374 lacks an explicit layer number on its own row and is absent from the older table. We retain it in the overall summaries only.

We asked how far each layer mean would have to be allowed to move to put deeper layers at equal or older ages. The largest reversal forces a movement allowance of at least half the gap. Taking the running maximum of all lower limits then gives a feasible sequence. The [Lean proof](QafClock.lean) checks the pair bound and the script checks feasibility for each series.

- The required allowance is 4.9 thousand years for flint, 3.4 for early uptake, 3.8 for linear uptake and **28.6 for combined dating**.
- Omitting a single prefix leaves the combined allowance between 26.3 and 31.0 thousand years. Omitting all of layer XV drops it to 6.1.

This measures disagreement among point estimates under an ordered-deposition assumption. It gives no probability that a layer was mixed. Rapid deposition, sample movement and different dose histories deserve separate consideration. Shared background radiation measurements also limit how independently the original flint and tooth estimates can confirm each other.

### Checking the earlier table

We matched 16 rows by sample ID to [Schwarcz et al. 1988, Table 1](https://in-africa.org/wp-content/uploads/2012/12/Schwarcz-HP-et-al-1988-ESR-dates-Qafzeh.pdf#page=3). Their early and linear means reproduce at 96.4 and 114.9 thousand years. The later panel attributes these series to that paper, but 15 early and 13 linear points differ from their namesakes by over two thousand years. For 369D the original pair is 74.2 and 89.1, the plotted pair approximately 97 and 118. Changing the diamond detection threshold moved any centre by at most 0.72 thousand years. That check addresses image reading only. A revised dose model or a changed identifier could explain the discrepancy. We have kept both versions.

## A coastal connection and a diverse fossil assemblage

A [review of Levantine variation](https://doi.org/10.1111/1467-9655.70216) discusses a proposed grouping by brow and chin form. Qafzeh 6 and 9 fall on different sides of that grouping. Both are assigned to XVII in the dating review, above all five wear-tested shells. Qafzeh 1 and 2, also used in the proposed grouping, may even come from Upper Palaeolithic deposits. Treating the cave as one population with a single subsistence strategy would bake an association into the comparison. The surviving evidence permits variation in face shape among people using the same locality. It cannot tell us which of them collected shells, fought frequently or had coastal ancestors.

For the [Southwest Asian hub question](OOAHUB.md), this is evidence of a connection between habitats during an earlier period of human presence in the Levant. The shells alone cannot demonstrate continuity into the main later expansion, locate a population centre or establish the direction of ancestry flow.

## Reconstructing the journey

The [2009 paper](https://doi.org/10.1016/j.jhevol.2008.10.005) uses several approximations, including 45–50 km in the discussion and a sea level 40–80 m below present. At those two levels we find 37–42 km to water. A suitable shell beach could be farther. At the older highstand the geometry changes substantially.

We threshold [ETOPO 2022](https://doi.org/10.25921/fd45-gt74) at 15 arc seconds, retaining water connected to the Mediterranean in a 2° window. We interpolate the [Spratt and Lisiecki global curves](https://cp.copernicus.org/articles/12/1079/2016/) and round heights to metres. The starting point approximates the [cave vicinity](https://mapcarta.com/13117720). A second position about 2 km away changes the three highlighted central distances by less than 2 km. Present relief misses ancient sedimentation, land motion and local sea-level effects.

The land calculation minimises length over eight neighbouring dry cells, forbidding diagonal shortcuts through water, ending on dry land next to the sea. Water and land endpoints differ by a grid cell. At −42 m we get 37.5 km over land. Charging an additional five or ten horizontal metres for every metre of ascent or descent gives minimum costs equivalent to 44.5 or 48.1 flat km. At +3 m the corresponding figures are 26.5, 28.8 and 31.2. These illustrative penalties measure terrain sensitivity, not actual walking distances or energy use.

Run `sh replay_qafclock.sh` here with curl, uv and elan. [Code](qafclock.py) checks file hashes, reads diamond centres against the 40–180 scale of panel B, joins manually transcribed layer and sample labels, and regenerates the [report](qafclock.txt) and plot. [Tests](test_qafclock.py) cover extraction, grouping, ordered layers and disconnected water. The source figure stays outside the repository. See also [the terrace catalogue comparison](../ecology/TERRACE.md).
