# Does a bigger brow enclose a bigger sinus?

> **Working note · open for review.** AI-assisted comparison of two archives. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fossil%20sinus%20links). The specimen links and restoration histories deserve independent review.

**The larger arch went with the larger frontal sinus in 22 of 28 pairs drawn from eight fossils. Three pairs went the other way and three tied.** Among three fossils with the same 16 mm arch measurement, the largest sinus was 3.035 times the volume of the smallest. A visible brow gives some information about the space inside the forehead in this set. It leaves considerable uncertainty about the bone behind a point of impact.

One comparison bears directly on the [earlier and later fossil samples](LINKED.md). Jebel Irhoud 1 had 7 mm more arch projection than Cro-Magnon 1. Yet its sinus was 6.9 mm narrower and 3,570 cubic millimetres smaller. The two cavities differed by only 0.2 mm in front-to-back extent. The [sinus study](https://doi.org/10.1126/sciadv.abp9767) describes lateral spread above the orbits in Cro-Magnon 1. The breadth of a cavity can change independently of how far the outer surface projects.

This leaves room for a brow that shields an eye while enclosing considerable air space. It also leaves room for facial growth and the position of the braincase to produce the same association without selection for fighting. To connect these histories to [contact mechanics](BACKING.md), the next anatomical quantities are the thickness and curvature of the wall at the contact site and the arrangement of internal partitions. Total sinus volume cannot set spring stiffness. We have no measure of how much bone a person saved relative to an alternative skull, or whether swimming or violence shaped it.

## Matching the archives

I matched archaeological designations in the [Howells test series](https://volweb.utk.edu/~auerbach/HOWL.htm) with [supplementary Tables S1–S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC9586476.1/sciadv.abp9767_sm.pdf) of the 2022 sinus study. The [code](pneuma.py) checks the selected measurements against both CSV and spreadsheet versions and extracts the sinus dimensions from PDF pages 109–110. The main comparison uses originals where a choice exists. Casts and originals never count as separate fossils.

| Howells entries | Sinus study matches and qualifications |
|---|---|
| Djebel Irhoud 1, Cro Magnon 1 | Jebel Irhoud 1 and Cro Magnon 1. Both external measurements use casts, including a smoothed restoration for Cro Magnon. Table S2 flags uncertainty about the species assignment at Irhoud. |
| Abri Pataud, Mladec 1 | Pataud 1 and Mladeč 1. The Pataud link assumes the unnumbered original corresponds to the numbered fossil. Mladeč is a cast with sinus absence recorded in the imaging study as zero. |
| La Chapelle, La Ferrassie I | La Chapelle aux Saints and La Ferrassie 1. Both have original and cast measurements. Part of the left sinus at La Ferrassie required estimation. |
| Broken Hill I, Steinheim | Broken Hill 1 and Steinheim. The Broken Hill cast was checked against the original. Deformation at Steinheim complicates sinus estimation. |

I excluded Skhul V because reconstruction material obscures sinus extent, and Qafzeh 6 because the measured sinus belongs to Qafzeh 9. Presence at a site is insufficient for a match. These eight links describe overlapping archive coverage. No inference about the prevalence of a trait across habitats or living populations follows.

## What carries the association?

For each pair compare the ordering of the external measurement with the ordering of the internal one. A tie in either measurement goes in the last column. SOS measures the left arch against a forehead reference line, GLS the prominence between the eyes. Sinus volume covers both sides. AP is an internal length, measured in lateral view.

| Comparison | Same | Opposite | Tied |
|---|---:|---:|---:|
| Arch and volume | 22 | 3 | 3 |
| Midline and volume | 16 | 10 | 2 |
| Arch and AP | 23 | 1 | 4 |
| Arch and sinus width | 22 | 3 | 3 |
| Arch and volume scaled by frontal breadth | 25 | 3 | 0 |
| Arch and volume without Steinheim and La Ferrassie | 12 | 2 | 1 |
| Arch and volume without Mladeč | 15 | 3 | 3 |
| Arch and volume without Pataud | 15 | 3 | 3 |

Scaling divides SOS by maximum frontal breadth and volume by breadth cubed. A common denominator can itself create agreement. The 28 pairs share fossils. Treating them as independent observations would inflate precision.

Group the first four entries together, the two Neandertals together and the final two together for a sensitivity check. The last grouping is a convenience, with no claim of shared ancestry. Between groups, 16 pairs agree, two disagree and two tie. Within groups, six agree, one disagrees and one ties. Five of those six agreements come from the first group. Substituting either or both available casts leaves 22 agreements overall. Across all four choices and all single omissions, agreements exceed disagreements by at least 11.

## How much ordering could measurement error change?

These are deliberately chosen stress tests. No error distribution was fitted. Allow each arch to move independently within a symmetric interval and each positive volume within a percentage of its measured value. Keep the absent sinus at zero. Consider every feasible ordering with no exact ties, using the primary choice of originals.

| Arch allowance | Volume allowance | Arch orders | Volume orders | Agreements possible out of 28, minimum to maximum |
|---|---:|---:|---:|---:|
| ±1 mm | ±10% | 90 | 2 | 18–26 |
| ±1 mm | ±25% | 90 | 12 | 18–27 |
| ±1.01 mm | ±10% | 720 | 2 | 12–26 |
| ±2 mm | ±25% | 720 | 12 | 12–27 |

At ±1 mm two values 2 mm apart can meet but cannot reverse. Just beyond that allowance they can reverse. The sharp change reflects the recorded values and the strict ranking rule. It gives no biological threshold or probability of reversal. For comparison, counting only pairs whose intervals stay strictly separated in both dimensions guarantees just 12 agreements at ±1 mm and ±10%. That count leaves out touching endpoints and constraints shared across pairs.

The script builds orders from smallest to largest. An interval can come next if its lower endpoint precedes every other remaining upper endpoint. The zero singleton is handled separately. Every earlier choice must leave room below the remaining upper endpoints, so a sufficiently small positive spacing realizes each order. I independently checked the resulting sets by trying all 40,320 permutations per dimension and placing each value at its earliest allowed position on a grid with nine subdivisions per integer unit after clearing denominators.

## Replay

From this directory the script downloads three digest-checked public inputs. Only the [aggregate comparison](pneuma.txt) is stored. Cast flags are in La Chapelle, La Ferrassie order.

```sh
set -eu
uv run --python 3.13 --with pymupdf==1.28.2 --with xlrd==2.0.2 python pneuma.py > /tmp/pneuma.out
diff -u pneuma.txt /tmp/pneuma.out
uv run --python 3.13 --with pymupdf==1.28.2 --with xlrd==2.0.2 python -m unittest test_pneuma
lean +leanprover/lean4:v4.36.0 Pneuma.lean
```

[Tests](test_pneuma.py) check interval orderings against small exhaustive examples, pair scoring and endpoint ties. [Lean](Pneuma.lean) checks the touching bound, the margin conditional on the computed minimum and the volume ordering for Irhoud and Cro-Magnon under 10% bounds. It does not verify fossil identity, the enumeration or the error assumptions.
