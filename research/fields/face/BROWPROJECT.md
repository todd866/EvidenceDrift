# Does a more projecting brow spread the load?

> **Working simulation · open for review.** AI-assisted comparison of three shapes derived from one CT. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20projection). These are artificial shapes in model units. No injury thresholds are assumed.

**[Follow-up](BROWPAD.md)** — Smoothing the starting contact depths reversed the central advantage. The follow-up also repeats the forward and original lateral runs at half the time step.

**Increasing projection reduced rear tensile strain under the middle of the brow by about 10% with both contact surfaces.** The lateral patches gave a different answer. At one of them the flat object experienced 24% less peak force while the largest tensile strain in the front patch rose 30%. A smaller force can act through fewer points.

## Change projection without buying more bone

The [earlier strain comparison](BROWSTRAIN.md) held the front outline fixed. Here I kept all 4,483 elastic elements of the original strip, including its cavities. I moved each front-to-back line forward by up to three model units, left it unchanged or moved it back by the same amount. The displacement follows a bell curve centred on column 38 with a width parameter of eight columns. Between successive columns the shift varies linearly. This shear preserves each element's volume, mass and front-to-back thickness. Both front and back move, so the change also alters curvature and inertia.

The starting shape comes from the [University of North Carolina CT at Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. I treated each new shape as stress-free. A living skull may develop a ridge by adding bone or changing its internal structure. These runs isolate one geometric possibility.

## Let different points engage and release

A moving object pushes through 45 independent springs distributed across a small patch. In the **flat** comparison the leading points touch first. The rest can engage later. The same plane is used for every shape, with travel measured from first touch. In the **fitted** comparison each spring begins at its own point of contact. The contacting profile is therefore adapted to each shape. This checks how much depends on initial gaps. Neither surface models a fist.

For every front or rear element beneath the patch I took the largest principal stretch and largest magnitude of shortening over time. The table gives percentage changes from the original in the 95th percentile of these peaks across 32 elements per face, alongside peak total force. Positive projection means forward. I focus on the central rear stretch because [the earlier example](BROWFREE.md) found large rear motion there.

| Shift | Column | Contact | Peak force | Front stretch | Front shortening | Rear stretch | Rear shortening |
|---|---:|---|---:|---:|---:|---:|---:|
| Forward | 38 | Flat | −4.8% | −0.4% | +17.6% | −10.6% | −5.3% |
| Forward | 38 | Fitted | −0.1% | +5.2% | +0.2% | −10.1% | −13.9% |
| Back | 38 | Flat | −0.8% | −5.6% | +9.0% | +3.7% | −17.1% |
| Back | 38 | Fitted | +0.2% | −15.7% | 0.0% | +3.8% | −8.1% |
| Forward | 26 | Flat | −24.2% | −5.0% | −6.9% | ~0% | −14.2% |
| Forward | 26 | Fitted | ~0% | −2.6% | −0.2% | +7.9% | +2.0% |
| Forward | 51 | Flat | −4.7% | +3.3% | +5.7% | +10.0% | +14.3% |
| Forward | 51 | Fitted | ~0% | −6.5% | +0.8% | +0.8% | −1.3% |

At both lateral sites, the maximum number of simultaneously engaged points fell from ten to six with the flat surface. At column 26 the maximum front stretch rose 30.4% even as the 95th percentile fell 5.0%. At column 51 the maximum rose 44.4%. With fitted contact all 45 engaged and the lateral maxima fell 2.2% and 8.8%. A count of engaged nodes is a coarse indication of load distribution. The maximum is sensitive to individual elements and surface steps in the scan.

## What this tells us about fighting

A central advantage in rear stretch is compatible with a local protective role under some loads. The same change can increase front compression and lateral stretching. To evaluate an evolutionary benefit we would need to know which contacts occurred, which tissues failed, and whether a projecting surface intercepted blows that would otherwise reach an eye. The [clearance model](RIM.md) addresses that last question separately. No social organisation or history of violence can be inferred from this scan.

## Numerical checks and replay

I used the [free strip](BROWFREE.md), threshold 1,500, incoming mass 250, energy 0.5, total spring stiffness 8 and a 200-unit window. Spring forces act along the depth axis and release independently. I evaluated centre strains every integration step. All contacts ended before the final reading. The largest end energy discrepancy was below 0.0022% of initial energy. Halving the time step from 0.1 to 0.05 at column 38 changed the reported strain statistics by less than 0.15% relative to the original step. The lateral peaks lack this refinement check. No mesh convergence, soft tissue, damage, friction or full skull attachment is included.

Run `sh replay_browproject.sh` here with curl, uv and Lean 4.36.0. [Replay](replay_browproject.sh) checks the source archive via the [reader](rim.py). [Code](browproject.py) and [all 24 rows](browproject.txt) include the two lateral backward shifts. T and C mean tensile and compressive strain magnitudes. [Tests](test_browproject.py) check the unsheared stiffness, volume, a known strain field, energy and comparisons. [Lean](BrowProject.lean) checks that clipping individual signed pushes before adding cannot lower their sum compared with clipping once at fixed motion. It gives no ordering for moving systems whose trajectories diverge.
