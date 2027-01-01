# Who left the tracks on a Neanderthal coast?

> **Working reanalysis · open for review.** AI-assisted comparison of three published track assemblages. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Coastal%20footprints). A print-by-print key linking the three dimensions to age assignments at Le Rozel would be especially useful.

**Small tracks on a coastal dune can tell us that children were present. Counting children from the tracks is a different problem.** A child may cross the same patch repeatedly while adults work elsewhere. Shallow prints can also disappear fastest. Both processes matter for reconstructing how a coastal community organised its work.

At Le Rozel in Normandy, [Duveau's 2021 analysis](https://journals.openedition.org/bmsap/7900) reports 54 child, 42 adolescent and nine adult assignments among 105 measured prints from subunit D3b-4, around 80,000 years ago. The author explicitly discusses differential preservation, activities elsewhere and temporary absences. We quantify how strongly the interpretation depends on those possibilities and on the measurements available.

## Which dimensions survived?

[Table 1](https://journals.openedition.org/bmsap/pdf/7900#page=8) records 39 total lengths, 21 shorter heel-to-toe-base lengths and 100 forefoot widths in those 105 prints. The methods prioritise total length, then the shorter length, then width.

* Between 34 and 39 tracks have both total length and width. The summary gives no pairing key.
* **At least 45 and at most 66** require the width fallback under that hierarchy. The lower limit assumes no overlap between the two sets of lengths. The upper limit puts all 21 shorter measurements among the 39 complete lengths.
* The [Alathar comparison in Table S12](https://pmc-oa-opendata.s3.amazonaws.com/PMC7500939.1/aba8940_SM.pdf#page=41) uses 22 Le Rozel lengths and 59 widths in its selected comparison. Dividing those two means does not give a mean of individual proportions. [Ruff et al.](https://doi.org/10.1016/j.jhevol.2021.102997) discuss body mass and the importance of independent evidence about build. Their [author manuscript](https://livrepository.liverpool.ac.uk/3139375/1/Ruff%20et%20al%20%282021%29%20J%20Hum%20Evol%20-%20author%20version.pdf#page=16) describes 35 D3b-4 prints with both measurements, consistent with the 34–39 bound. We could verify their description through indexed text but could not download their manuscript to check individual pairs.

## What happens when we can measure both?

[Monte Clérigo in Portugal](https://pmc.ncbi.nlm.nih.gov/articles/PMC12229643/) preserves tracks on a sloping dune. The authors suggest the same person may have made trackways A and B going up and C going down. We leave that identification open. Neanderthal attribution relies on archaeological timing. We also include the [Alathar lake tracks](ALATHAR.md) attributed to early modern humans in Arabia, measuring to the second toe to follow Le Rozel's definition as closely as possible.

![Paired dimensions and a sensitivity analysis of the adult share](rozel.png)

The dotted lines on the left show the measurement needed to reach a stature of 162.5 cm, the mean adult reference given in the 2021 study. We apply its two conversions separately, multiplying length by 6.54 or width by 6.54/0.43. This is a threshold comparison. A short adult can fall below it, and an adolescent can exceed it. The original study used a growth curve and assigned one estimate per print.

| Track series | Paired prints | Mean width divided by mean length | Above or at benchmark by length | By width | Disagree |
|---|---:|---:|---:|---:|---:|
| Alathar | 6 | 0.433 | 5 | 4 | 3 |
| Monte Clérigo A | 4 | 0.361 | 4 | 1 | 3 |
| B | 4 | 0.366 | 4 | 1 | 3 |
| C | 3 | 0.431 | 3 | 3 | 0 |

B2 and C1 both measure 28.2 cm long. Their widths are 9.8 and 13.7 cm. Width alone implies statures nearly 60 cm apart. The shortest symmetric tolerance around one common width covering those two measurements is (13.7−9.8)/(13.7+9.8), or 16.6%. Across the three trackway means using all available widths, the corresponding figure is 10.5%, versus 3.7% for lengths. This provides one explicit interpretation of a 10% tolerance. It cannot settle the number of walkers without a model of substrate deformation.

For the 11 paired Portuguese tracks the two estimates disagree six times. Moving the benchmark to 150 or 175 cm gives five or two disagreements respectively. All six Arabian prints together have a ratio close to that of C. On the [earlier big-toe convention](ALATHAR.md), the Arabian ratio becomes 0.443. Counting the likely HPR001–003 stride only once by dropping HPR003 gives 0.437 using the second toe. The similarities are insufficient to establish equal body build. Gait, slope, sediment, measurement conventions and repeated tracks limit transfer. These counts cannot estimate the error rate at Le Rozel.

## From visible tracks to a social group

If labels are accurate, the 54 child prints versus 51 others imply equal numbers of children and others when each child contributes just **54/51 ≈ 1.06 times** as many measured prints as each other person. Duveau's own alternative that weights people by stature gives children 42.9%, below half.

The broader claim that most people were under 18 survives a larger change. For the right panel let y be the ratio of measured prints per nonadult to prints per adult. Let s be the fraction of true adult prints labelled adult, f the analogous fraction for nonadults, and q = 9/105. Solving for the adult share of people gives y(q−f)/(s−q+y(q−f)).

* With perfect age labels, equal numbers of adults and nonadults require y = 10.67.
* If only half the adult prints are recognised and no nonadult prints receive that label, parity requires y = 4.83. At y = 4, adults would account for 45.3% of people.
* With that same recognition rate and 3% of nonadult prints labelled adult, parity requires y = 7.44.

These are assumed rates. The yield ratio combines activity, access to the sampled patch, preservation and measurement. Someone absent throughout has no chance of appearing. The calculations concern expected representation and cannot recover missing households or a full census. The [2025 excavation report](https://neandertalrozel.org/2026/05/16/la-campagne-de-fouille-2025/) again describes many young trackmakers and proposes family experiments to measure step counts by activity. We keep that later material separate.

The historical point extends beyond age. A seasonal shore could host children and caregivers, visitors exchanging food, or parties returning from an inland hunt. The same population might leave quite different impressions at the water's edge and at a butchery area. The tracks strengthen the case for including Neanderthals in reconstructions of coastal social life. They cannot establish maritime specialisation or a specific division of labour.

## Reproduce

Run `sh replay_rozel.sh` here with curl, uv and elan. The [replay](replay_rozel.sh) checks three download hashes and compares [results](rozel.txt) and chart. [Python](rozel.py) reads the published measurements, checks the Portuguese indices against the paired rows and varies thresholds and observation rates. [Tests](test_rozel.py) cover pairing, spread and the inverse demographic calculation. [Lean](Rozel.lean) checks the conditional fallback bounds and the incompatibility of the two widths with one common width at ±10%.

[Compare distance to the ancient shore at the three track sites](TRACKSHORE.md).
