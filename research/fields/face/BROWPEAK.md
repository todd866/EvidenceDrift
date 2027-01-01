# Does a higher peak force mean the forehead resisted more force before cracking?

> **Working analysis · open for review.** AI-assisted recalculation of published mechanical measurements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Frontal%20impact%20endpoints). A crosswalk between the force table and the fracture analysis would help most.

Imagine testing two reconstructions of the same skull. One records a larger maximum contact force. Does that mean its bone withstood more force before cracking? In a series of physical forehead impacts at the same nominal energy, **45 of 105 pairs of tests gave opposite answers** depending on whether we ranked them by peak force or by estimated force at fracture onset.

That matters for the proposal that projecting brows protected people during fights. A forehead could continue carrying load after local damage. A high peak could then coexist with early cracking. And whether tissue behind the bone benefits is a further question. A model could reproduce the largest force of an impact yet give a misleading account of which structure resisted the first damage better.

## What was measured

[Cormier's 2009 dissertation, chapter 5](https://vtechworks.lib.vt.edu/bitstream/handle/10919/26280/JMC_ETD.pdf#page=96) describes a rigid flat impactor striking just above the supraorbital ridge. A sensor on the frontal bone detected acoustic emissions. The experiment used the force at a threshold crossing as an estimate of fracture onset. Thresholds varied across three series. Some signals exceeded threshold even without a fracture identified at dissection (printed pp. 85, 91–93). Treat the estimate as an imperfect marker.

I extracted the mechanical columns from [Table 8, printed pp. 95–96](https://vtechworks.lib.vt.edu/bitstream/handle/10919/26280/JMC_ETD.pdf#page=108). Of 46 test rows, 22 have both force entries. Of 16 rows at 47 joules, 15 have both. I left blank fracture forces unassigned. The analysis describes paired readings conditional on availability. It cannot estimate a population fracture threshold.

| Rows with both forces | Median onset estimate | Median peak | Median within-test peak / onset | Peak at least twice onset | Opposite rankings |
|---|---:|---:|---:|---:|---:|
| All 22 | 1,858 N | 4,033.5 N | 2.24 | 14 / 22 | 91 / 231 |
| 15 at 47 J | 1,734 N | 4,042 N | 2.24 | 11 / 15 | 45 / 105 |

The comparisons reuse tests. Counting 105 pairs as independent observations would exaggerate precision. Common impact energy leaves differences in contact, side, anatomy, instrumentation and previous testing. These rankings cannot isolate brow projection or sinus effects.

## Could a few rows or small errors explain the reversals?

At 47 J, dropping any one paired test leaves 35–44 reversals among 91 pairs. I also let each reading vary independently by a fraction of its printed value. A reversal survives only if the lower possible peak in one test still exceeds the upper possible peak in the other, while the onset intervals remain strictly separated in the opposite direction.

| Allowed change per reading | Reversals guaranteed at 47 J | Across all paired tests |
|---|---:|---:|
| None | 45 | 91 |
| ±5% | 23 | 56 |
| ±10% | 16 | 32 |
| ±20% | 6 | 9 |

These are hypothetical bounds. They say nothing about the actual accuracy of the acoustic threshold or about missed events. The counts apply to individually robust pairs. Other reversals could remain under any particular joint choice of readings.

## Where the source is hard to reconcile

The results paragraph on p. 91 mentions 19 subjects with fractures. Table 8 gives 22 populated fracture-force cells. A test and a subject are different units, and the chapter discusses repeat impacts and exclusions. I could not establish which entries belong to the same analysis from the mechanical columns alone. The same paragraph gives a peak range of 520–6,400 N. Table 8 spans 521–7,613 N, and p. 101 explicitly mentions the upper value among non-fracture tests.

As a sensitivity check, removing any three paired rows leaves at least 53 reversals among 171 comparisons overall. Removing three entirely within the 47 J subset leaves at least 19 among 66. Neither calculation reconstructs the authors' exclusions. The [journal abstract](https://pubmed.ncbi.nlm.nih.gov/21280876/) also distinguishes onset and peak and reports greater fracture risk where contact overlapped a frontal sinus. This audit uses the dissertation table only. It does not independently replicate that sinus comparison.

## Consequences for reconstructing facial protection

The [Halle simulation](HALLEFIXED.md) asks how reinforcement changes static strain in selected regions of bone. The [sinus comparison](SINUSLOAD.md) raises the possibility that outer-wall damage and deeper deformation move in opposite directions. The physical tests here add a third distinction within a single impact between initial damage and the load the structure later carries.

For a dynamic comparison, retain the force history, record first local failure, and measure deformation behind the same patch through time. Match external shape, bone allocation and contact conditions separately. An experiment with a rigid impactor cannot tell us how often people boxed, how a fist would load the same anatomy, or what consequences mattered for reproductive success. Those links remain open even if a model reproduces all three measurements.

## Reproduce

Run `sh research/fields/face/replay_browpeak.sh` from the public root. [Replay](replay_browpeak.sh) downloads the dissertation temporarily. The [reader](browpeak.py) checks its SHA-256 and extracts the force and energy columns using PyMuPDF 1.26.5 and Python 3.13. [Aggregate output](browpeak.txt) includes every deletion range. [Tests](test_browpeak.py) check table counts, recompute inversions after sorting by onset and handle touching intervals. [Lean 4.36.0](BrowPeak.lean) checks only the order implication for separated bounds.
