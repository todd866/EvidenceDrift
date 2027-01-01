# Does the rest of the skull change what the brow does?

> **Working simulation · open for review.** AI-assisted reanalysis of one open micro-CT. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Connected%20skull%20impact). Independent measurements at the front and back of the brow under the same contact would be particularly useful.

[A whole-mesh analysis](BROWFIELD.md) finds increased compression at many of the same rear sites that stretched less.

**Moving the brow forward increased rear tensile strain by 19.8% in an isolated strip and reduced it by 6.1% in the largest connected skull reconstruction.** The contact points and the pieces of bone being measured stayed the same. In the larger model the surrounding bone could move, flex and carry load away from the contact.

The change of sign already appeared when I included bone both above and below the strip. Adding either region alone left the projecting shape at a disadvantage by the end of the run.

![Rear strain was initially lower with projection in all seven models. By time 200, only the three models including both vertical extensions retained that advantage.](wideplot.svg)

## A late rise in the isolated strip

For each of 32 elements behind the contact patch, I recorded its largest tensile strain up to each observation time. The table compares the 95th percentile of those peaks across the 32 elements. Percentages compare forward projection with the original geometry **within each row**. A positive change means more stretching.

| Bone included | Elements | Original at 200 | Projected at 200 | Change at 100 | Change at 200 |
|---|---:|---:|---:|---:|---:|
| Strip | 3,571 | 0.016721 | 0.020026 | −7.8% | +19.8% |
| Extend both ends | 4,417 | 0.015978 | 0.019207 | −7.5% | +20.2% |
| Add above | 6,284 | 0.013726 | 0.014256 | −9.8% | +3.9% |
| Add below | 5,401 | 0.012540 | 0.013384 | −7.0% | +6.7% |
| Add above and below | 8,114 | 0.009745 | 0.009281 | −6.2% | −4.8% |
| Add all four sides | 10,938 | 0.009693 | 0.008935 | −6.6% | −7.8% |
| Connected skull mesh | 191,554 | 0.009224 | 0.008660 | −6.1% | −6.1% |

Through time 100 all seven comparisons favoured projection. Between 100 and 150 the projected strip's rear statistic nearly doubled, from 0.010095 to 0.020026. On the connected mesh the same statistic stayed at 0.008660. Reflected waves at the cut edges are one possible explanation. These runs also change mass, available paths for deformation and the extent of the shape change. They cannot separate those effects.

I extended three comparisons to time 400 because [earlier support experiments](BROWREST.md) showed late reversals. The strip difference shrank to +13.6%. Both vertical additions together remained at −4.8% and the connected model at −6.1%. Times and forces are in model units.

## Why adding the two effects misleads

The upper and lower models share exactly the original strip. Their union is exactly the model with both additions. This lets us ask whether separate measurements predict the combined response.

Use the projected value minus the original value before converting to percentages. If the two extensions had additive effects on this difference, the prediction would be the upper difference plus the lower difference minus the strip difference. Subtract the strip once because both extensions include it.

    0.00053017 + 0.00084399 − 0.00330450 = −0.00193034

The measured difference in the union is **−0.00046384**. The additive prediction gets the direction right and overstates the reduction more than fourfold. Even with linear elastic bone, changing the domain changes the solution. Contact can open and close, and peaks and percentiles also introduce nonlinearities.

## Which part of the fighting hypothesis does this touch?

[Carrier and Morgan](https://doi.org/10.1111/brv.12112) proposed that protection against fighting injuries contributed to facial evolution. Here one geometry lowers a local strain measure even while peak contact force rises 1.8% in the connected model. The largest individual rear tensile peak also falls, by 9.1%. We do not know whether that combination prevents injury, shifts damage elsewhere or matters to survival.

[Godinho and colleagues](https://eprints.whiterose.ac.uk/129463/1/Supraorbital_morphology_and_social_dynamics_in_human_evolution_final_rev....pdf#page=8) found relatively small differences under matched bites after modifying Kabwe 1. Their proposed role for social communication remains plausible. The bite comparison leaves external impacts open, and the present comparison leaves feeding and signalling open. A stronger comparison would apply both loads to the same anatomically validated shape changes.

Histories of [organised bouts](BOUTS.md), coalitionary attacks and accidents can create different distributions of contact. The model addresses one straight central contact. It cannot infer any community's history from brow shape.

## What was actually modelled?

I used Thomas Kirchner's [Halle skull segmentation](https://zenodo.org/records/6108435), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), with the [earlier approximate alignment](HALLEFRONT.md). The [descriptor](https://zenodo.org/records/6108435/files/README.pdf) documents a preparation cut and an absent lower jaw. A coarse connected mesh can bridge a real gap. The largest face-connected component retains 191,554 of 194,275 occupied bricks, with 293,547 shared nodes. The mesh contains neither soft tissues nor a neck.

Each 1 × 1 × 2 mm brick needs at least 512 of its 1,024 source voxels occupied. The strip is 77 mm wide and 16 mm high. Extensions add 8 mm at each lateral end or 16 mm above or below as indicated. All meshes move freely. A flat moving object of model mass 250 presses through 45 unilateral springs of combined stiffness 8. The same 45 starting nodes and 32 rear elements are selected in scan coordinates. The rear surface is defined within the original front 56 mm, avoiding the back of the cranium.

The forward shift peaks at 3 mm and follows the [earlier bell curve](BROWPROJECT.md) over the central 36 mm. It tapers to zero by 24 mm on each side. Above and below the strip it fades linearly over 16 mm. The shift stops before the back of the skull. Every retained element has identical shifts on each pair of nodes along depth, so this shear preserves its volume. Varying the vertical fade to 8 or 24 mm gave −6.4% and −6.1% on the connected mesh. The change is artificial and also shifts the inner surface.

The solver assumes uniform isotropic material, unit modulus and density, Poisson ratio 0.3, small strains, no damping and no fracture. Tables use time step 0.1. Steps 0.2, 0.1 and 0.05 gave −6.15%, −6.11% and −6.09% on the main connected model. This checks integration on a single mesh resolution. Repeated settings on one specimen provide no population estimate.

## Reproduce

Run `sh replay_browwide.sh` here on Linux with curl, uv, g++ with OpenMP and Lean 4.36.0 via elan. The [runner](replay_browwide.sh) accepts the absolute path to the archived segmented NRRD instead of downloading it. The input is hash checked. Only aggregate outputs are published.

The [solver](browwide.py) shares local stiffness matrices among nodes with the same arrangement of adjacent elements. A [compiled loop](widestep.cpp) advances the equations. [Tests](test_browwide.py) compare its action with independent sparse assembly, recover the original untapered strip result, verify matching sites, and check the reported changes. The solver checks rotation, impulse balance and the time step bound. The normalized energy discrepancy stays below 0.00004. [Lean](BrowWide.lean) checks the arithmetic of the fourfold comparison with a rounding allowance.

[Runs](browwide.txt) · [Paired changes](widecompare.txt) · [Extended histories](widelate.txt) · [Chart code](wideplot.py)
