# Did several families use the same granary at Dhra’?

> **Working reanalysis · open for review.** Two radiocarbon measurements, four hypothetical building histories and the geometry of a sloping floor.

**A store between houses could coordinate several families even if each retained separate claims to its contents.** Dhra’ near the Dead Sea is a useful early Holocene comparison because the structure itself survives. Even here the date of construction, the number operating at once and the rules of access are difficult to recover.

[Kuijt and Finlayson (2009)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2700141/) describe at least four probable granaries and at least ten processing or residential buildings in about 3% of a 6,500 m² settlement. They propose that outdoor stores could indicate shared ownership. They also report replacements, reuse of supports and stores built inside abandoned processing buildings. A count of excavated buildings combines different times. Extrapolating four finds to the whole settlement would assume representative excavation, comparable preservation and a known phase structure.

## What the dates time

The [laboratory numbers and measurements](https://www.exoriente.org/associated_projects/ppnd_site.php?s=16) agree with the article. The older sample comes from a beam associated with burning and abandonment of Structure 4 phase I. Charcoal above it supplies the second date. Neither sample directly dates the start of construction.

| Sample | Conventional radiocarbon BP | Median calendar BP | Central 95% calendar BP, older to younger |
|---|---:|---:|---:|
| ISGS-A0246, beam | 9,913 ± 59 | 11,334 | 11,627–11,228 |
| ISGS-A0248, above | 9,835 ± 65 | 11,248 | 11,494–11,151 |

These are separate calibrations on a uniform annual grid from 9,500 to 13,500 years before 1950. I interpolated [IntCal20](https://intcal.org/curves/intcal20.14c), adding curve and measurement variances under independent Gaussian errors. This neglects correlated curve uncertainty. The intervals include low-density gaps.

The independent dates put 80.2% of their joint mass in stratigraphic order, allowing ties. Conditional on that order and no wood age offsets, the median separation is **111 years** with a central 95% interval of **6–420 years**. Only 22.3% lies within 50 years. If the beam wood formed 100 years before burning that fraction becomes 33.0%. If only the upper charcoal has a 100-year offset it becomes 5.2%. These are sensitivity cases.

**None of those fractions tests a 50-year granary lifetime.** The paper's proposed upper lifetime draws on comparative evidence. Even if we knew the burn and subsequent deposit dates exactly, construction could have preceded burning by five years or fifty. A separate construction constraint is needed.

![Sample date distributions and a sensitivity analysis of overlapping stores](dhrastore.png)

## How many had to coexist?

Take four hypothetical stores of equal lifetime L, entirely contained within a window W. Use 125 years as an illustration from the article's headline range of 11,300–11,175 cal BP. The publication does not date all four buildings to this interval. At least two must overlap if 4L exceeds W. For whole-year lifetimes that begins at 32 years in a 125-year window.

| Window | Life each | Mean active at a random time | Chance of any overlap under independent starts | With two specified pairs sequential |
|---|---:|---:|---:|---:|
| 125 years | 10 years | 0.32 | 70.2% | 57.1% |
| 125 years | 20 years | 0.64 | 96.6% | 92.1% |
| 125 years | 50 years | 1.60 | 100% | 100% |
| 500 years | 10 years | 0.08 | 22.3% | 15.7% |

The third column counts idle years too. The fourth asks if even one overlap occurs anywhere. Under independent uniform starts from 0 to W − L, sort the starts and subtract 0, L, 2L and 3L respectively. For nonoverlap the transformed times must be ordered in a window of width W − 4L. The resulting probability of no overlap is [max(0,W − 4L)/(W − L)]⁴. For each of two disjoint pairs required to be sequential, divide that probability by [(W − 2L)/(W − L)]² before taking the complement.

The last column illustrates a constraint without assigning those pairs to excavated buildings. Deliberate replacement changes the picture further. Four 20-year stores started at years 0, 20, 40 and 60 never operate together. The same remains could therefore reflect a succession of facilities. A high random-start probability does little to distinguish deliberate succession from independent construction.

## How much space did one provide?

The paper gives about 3 m **outside** diameter and a 7° slope for the phase I floor. For a hypothetical circular interior 2.4 m across, the floor rises about 29.5 cm from one edge to the other. A level surface 40 cm above the low edge would enclose **1,143 litres** compared with 1,810 litres on a flat floor at the same low-edge depth. At a 20 cm depth the high side stays exposed and the volume drops to 287 litres.

I integrated the positive depth over a horizontal disk. This assumes a clear floor and a level fill. Bags, heaps, access paths, wall strength and permissible load could change it. The [full grid](dhrastore.txt) varies the assumed inside diameter and fill height. These are geometric scenarios. We lack a measured fill line or a count of households provisioned.

## What might distinguish the political arrangements?

A common reserve, separately owned sacks in a shared building and one household's stock under a custodian can occupy exactly the same volume. Control over entry, rights to withdraw and responsibility for replacing losses can belong to different people. Repeated partitions associated with distinct household routes would favour separate handling. A single controlled entrance would inform access while leaving distribution rights open. Rebuilding in place could preserve a continuing obligation across generations even as the people responsible changed.

The [delayed exchange model](GULFSTORE.md) needs someone to hold goods between visits. That role requires no particular ownership regime. Dhra’ illustrates why even a surviving raised floor gives limited evidence about that arrangement. It cannot date the emergence of comparable institutions on Pleistocene shores.

## Reproduce

Run `sh replay_dhrastore.sh` here with curl, uv and elan. [Code](dhrastore.py) uses the [existing calibration function](bahraage.py) and a hash-checked curve. [Tests](test_dhrastore.py) compare gap calculations to direct summation, volumes to numerical integration and overlap probabilities to 250,000 simulated schedules. [Lean](DhraStore.lean) checks the duration construction, the packing bound and the arithmetic of dividing a fixed stock. None of the formal statements establishes a particular historical schedule or ownership rule.

[Haua Fteah](HAUASEASON.md) examines whether overlapping seasons of coastal resource use imply that the same people attended throughout a year.
