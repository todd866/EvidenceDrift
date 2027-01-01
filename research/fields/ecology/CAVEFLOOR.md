# When the shore moved, which part of the cave did people use?

> **Working analysis · open for review.** AI-assisted check of published excavation summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Pinnacle%20Point%20areas). Matched excavation areas within a securely correlated occupation surface would help most.

At Pinnacle Point 13B on the South African coast, imagine one family returning with shellfish, another bringing meat, and someone preparing stone tools. Where people open shells, clean the floor or leave debris matters to the evidence a small excavation will recover. Over thousands of years the sea also moves and the usable floor changes. Can the surviving deposits tell us which change mattered?

**All three aggregates classified as densely occupied came from the eastern excavation area.** Among the 16 classified aggregates, those same three alone represent use of both sandy and rocky shores, and those same three alone fall in the 1–2 km band. The [earlier comparison](COAST.md) identified the last two patterns. Joining the excavation areas adds a third exact match. An apparent optimum at 1–2 km could reflect the history of the part of the cave we can still sample there.

## A contrast around 100,000 years ago

I joined Tables 1, 2, 3 and 5 of the [2010 synthesis](https://doi.org/10.1016/j.jhevol.2010.07.011). The [age table](https://in-africa.org/wp-content/uploads/2012/12/Marean-2010-JHE-pinnacle-point-flora-shellfish-and-modern-human-origins.pdf#page=4) places Shelly Brown Sand and Upper Roof Spall together at 91–98 thousand years ago. The four western sand aggregates assigned to late marine isotope stage 5c span 91–94 or 91–102 thousand years ago. These ranges overlap. The paper assigns the eastern pair to early 5c and the western group to late 5c. Simultaneous use of two parts of one floor remains unproven.

| Published density measure | East, 613 litres, 1–2 km | West, 992 litres, 2–3 km | East / west |
|---|---:|---:|---:|
| Shell | 4,341 | 311 | 13.94 |
| Stone artefacts | 2,625 | 1,088 | 2.41 |
| Fauna | 8,595 | 3,994 | 2.15 |
| Pigment | 99.5 | 94.0 | 1.06 |

Each density is weighted by excavated sediment volume. Each eastern aggregate exceeds every western one for shell, stone and fauna. For pigment only five of eight comparisons go that way. These comparisons reuse the same material. The two eastern aggregates share an analytic unit.

The shell contrast remains **5.78-fold relative to stone**. Multiplying every find class by the same occupation or sediment factor cannot reproduce that pattern. A change in the availability of sandy beaches, transport of whole shellfish, different places for opening them and selective preservation could contribute together. Stone processing also changes, so stones provide an imperfect measure of visits. The paper discusses cave cleaning on page 438.

## Does shell density peak at 1–2 km?

Across all three eastern aggregates, including Lower Roof Spall at 106–114 thousand years ago, the median shell density is 4,255. For the two northeastern aggregates in the nearest band it is 3,250. Pool by sediment volume and the order changes.

| Excavated material | Volume | Pooled shell density |
|---|---:|---:|
| Eastern, 1–2 km | 1,161 L | 3,608 |
| Northeastern, 0–1 km | 918 L | 3,636 |
| Northeastern plus western, 0–1 km | 965 L | 3,460 |

The northeastern estimate exceeds the eastern one by less than 1%. Rounding each printed volume and density by half a last digit leaves the ordering intact. Adding just eight litres at the western LBG Sand 1 density of 33 would reverse it. The table contains 47 litres there. The eight-litre threshold is a sensitivity calculation.

The choice to include that western material matters historically. Table 5 places it at 0–1 km while Table 2 leaves its distance unresolved. The text also cautions that rapid sea-level change makes the LC-MSA Middle distance uncertain. Dropping that northeastern aggregate leaves 3,867, while dropping LC-MSA Upper leaves 2,633. These uncertainties dwarf the rounding effect.

## Hold excavation area fixed

In the west, the 2–3 km group has 10.81 times the shell density of the five classified aggregates beyond 10 km. Stone density rises 3.39-fold. In the northeast, comparing 0–1 km with 5–6 km gives 5.65 times the shell density but only 0.42 times the stone density. The shell-to-stone contrast rises in both comparisons. The western 0–1 km exception above is excluded here because of the unresolved distance.

I would reconstruct changes in how much shell reached the cave as access changed, with considerable freedom for households to reorganise work. The evidence for a particular ideal walking distance is weaker. The surviving deposits cannot tell us how many people stayed at the water, how much food arrived without shells or whether a coastal camp persisted beyond sight of the cave. [Changing travel distances at Blombos](TRANSECT.md) give a separate example of why that distinction matters.

## Reproduce

Run `sh replay_cavefloor.sh` with curl, sha256sum, uv and elan. The [replay](replay_cavefloor.sh) checks a temporary PDF against its hash. The [analysis](cavefloor.py) checks the selected ages and matches area, habitat, distance and intensity by aggregate. It uses Table 5 classifications and keeps the printed density scale because Table 3 and the methods disagree on volume units. Pooled density is the sum of density times volume divided by total volume. A common unit conversion leaves within-class ratios unchanged. The rounding ranges cover printing precision only. [Output](cavefloor.txt) · [tests](test_cavefloor.py) · [Lean](CaveFloor.lean) for the weighted ordering and whole-litre threshold.
