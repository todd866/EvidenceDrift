# Does high strain cluster behind a projecting brow?

> **Working simulation · open for review.** AI-assisted comparison of two CT-derived strips. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20strain%20clusters). A full-skull measurement of where cracks first appear would be valuable.

**A smaller number of highly strained sites can form a larger connected patch.** In one tilted impact, projection reduced the number of rear sites above the cutoff at once from six to five. Yet the largest group connected by highly strained bone grew from three to four.

The [previous timing comparison](BROWEXTENT.md) counted sites anywhere under the contact. This time I checked which ones were linked at the same instant. A path can turn through the bone, but every element along it must exceed the same tensile strain cutoff at the same sampled time. Elements must share a face. Touching at a corner or edge is insufficient.

## Why the path matters

Each entry gives the original shape → projecting shape for 25 rear elements common to three Halle reconstructions. The first column of measurements counts all sites above the cutoff. The next two count sites in the largest connected group. Each column takes its own maximum over time.

| Reconstruction and impact | All sites | Paths along rear only | Paths through local volume |
|---|---:|---:|---:|
| Five eighths, +15°, width 1, cutoff 0.012 | 6 → 5 | 3 → 4 | 3 → 4 |
| One half, straight, width 0, cutoff 0.010 | 18 → 19 | 7 → 7 | 7 → 12 |
| Three eighths, straight, width 0, cutoff 0.010 | 14 → 16 | 7 → 6 | 11 → 14 |

In the first row, at the original count peak at least three sites were outside the largest group. At the projected shape's largest group peak at most one was outside. This comparison still holds at 0.0117, at both time steps, and with all 32 rear sites counted.

The last row shows a different reversal. Following only the rear layer makes the largest group look smaller after projection. Permitting paths through the surrounding bone makes it larger. The number of measured sites stays fixed. The surface reading misses a connection.

## How often did the choice matter?

I varied tilt (−15°, straight, +15°), contact smoothing width (0, 1, 2) and cutoff (0.010, 0.0117, 0.012, 0.014). Each row below uses all 32 rear sites. The 36 pairs reuse nine impacts per shape. They are sensitivity checks, with no assigned frequencies in real encounters.

| Strip | Projection reduced largest group via local volume | Tied | Increased | Total count and largest group moved in opposite directions |
|---|---:|---:|---:|---:|
| UNC | 8 | 11 | 17 | 2 |
| Halle, three eighths | 0 | 0 | 36 | 0 |
| Halle, one half | 0 | 3 | 33 | 0 |
| Halle, five eighths | 2 | 3 | 31 | 3 |

Allowing paths beyond the rear layer enlarged the maximum group in 26 of 72 readings on the half-occupied Halle reconstruction and none on the strictest one. The occupancy rule changes both the supply of paths and the strains. It also changes which elements are at the back. The first table keeps the counted locations fixed across Halle thresholds.

## What this leaves open about fighting

[High-speed recordings of experimental impacts on intact human heads](https://pubmed.ncbi.nlm.nih.gov/31075567/) showed four tests with linear fractures away from the contact and no visible damage there. A fossil fracture location alone can therefore mislead an attempt to reconstruct where someone was struck. Our small strip could miss the relevant region entirely.

The connected groups here are simultaneous readings. They do not model a moving crack, strain direction along a path, damage accumulation or tissue failure. A larger connected group might reflect load distribution or vulnerability. Deciding between those interpretations requires calibrated failure data. The cutoffs were chosen for comparison with the earlier simulations and carry no clinical meaning.

## Reproduce

Run `sh replay_browpatch.sh` here on Linux with curl, uv and Lean 4.36.0. An optional first argument accepts the segmented Halle NRRD. The [runner](replay_browpatch.sh) uses [Thomas Kirchner's Halle micro-CT](https://zenodo.org/records/6108435), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and the [UNC scan at Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. See the [geometry and contact comparison](BROWSECOND.md) for reconstruction details.

The [solver](browproject.py) records the positive part of the largest principal strain at each element centre. The rear layer contains the last occupied element on each of eight by four rays. The local volume contains every bone element along those rays and a one-ray border, ten by six rays in total. Paths can use any of the 32 rear sites even when only 25 count. A shared face is defined in the original mesh and preserved by the shear.

[90 runs](browpatch.py) · [aggregate counts](browpatch.txt) · [summary code](patchsummary.py) · [results](patchsummary.txt). All 144 comparisons between time steps on the strict reconstruction gave identical counts. [Tests](test_browpatch.py) independently traverse synthetic graphs, check the timing of a connecting element and recover the earlier total counts. [Lean](BrowPatch.lean) checks only the bound on sites outside the largest group given the first row.
