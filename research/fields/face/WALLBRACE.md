# Can an internal partition protect a lighter brow wall?

> **Working simulation · open for review.** AI-assisted mechanical comparison. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Frontal%20wall%20support). All loads are relative. This model cannot estimate injury risk.

Move a quarter of the material in a flat strip of bone into a support underneath it. Keep the outer profile, total mass and back surface fixed. **Directly over the support, the thinner wall develops 64% less peak bending stress at equal stored energy. Move the same contact 6 mm sideways and the thinner wall develops 26% more.** These figures describe one geometry. The partition shifts force toward its base, so the first result leaves open what happens deeper in the skull.

That distinction matters for reconstructing a projecting brow. Scarce material could be concentrated along particular loading paths. Even if reinforcement were useful in frequent confrontations, it might help only against some contacts. The contact distribution could change as people learned different ways of competing. Which surfaces survive in a fossil and where [contests actually made contact](REMATCH.md) become parts of the same historical question.

## A strip across a cavity

[Published CT measurements](SINUSWALL.md) put the average front wall near 3.4 mm at a particular offset from the midline. The [same study, Tables 1 and 2 and Figure 7](https://applications.emro.who.int/imemrf/336/Med-J-Cairo-Univ-2020-88-3-1143-1156-eng.pdf#page=4) reports widths near 24 mm per side, maximum depths near 20 mm and examples of internal partitions. I chose those round numbers for scale. They come from different measurements. They do not establish an unsupported span of 24 mm, the thickness of a partition, or its attachment to a rigid base.

Start with a 24 mm span, 3.4 mm wall, 20 mm gap and unit strip breadth. Insert a central partition 1 mm thick. To pay for it, thin the wall to 2.5304 mm. The partition must now reach 20.8696 mm to meet the thinner wall. Both cross sections occupy 81.6 square millimetres. This comparison saves **no total mass**. It tests whether a thin front can coexist with local support before asking how much material could be removed.

Apply uniform pressure across 4 mm of the front. The table compares each supported wall with its own unpartitioned baseline under the same patch. Initially the ends can exert reactions in either direction and rotate freely. The partition has full axial stiffness and the energy comparison excludes any soft contact layer.

| Patch centre from left end | Bending stress at equal force | Force at equal energy | Bending stress at equal energy | Force down partition at equal energy |
|---|---:|---:|---:|---:|
| 12 mm | 0.167 | 2.184 | 0.365 | 1.964 |
| 9 mm | 0.558 | 1.763 | 0.984 | 1.447 |
| 6 mm | 0.945 | 1.332 | 1.258 | 0.821 |

The final column uses the total force on the unpartitioned wall as denominator. For the centred patch, about 90% of the increased force travels down the partition. The calculation stops at the base. It cannot say whether transmitting that force protects the eye, the brain or the person.

## Which assumptions change the answer?

* **Attachment.** At 6 mm the far edge must pull downward in the original comparison. If it can lift instead, the equal-energy bending ratio rises from 1.258 to 1.381. Across 540 full-stiffness cases, releasing edges reduces the number with lower equal-energy bending stress from 299 to 193. Of 360 cases with the partition axis outside the loaded patch, 138 improve with attached ends and 50 with release. Real surrounding bone can carry tension and moments. Both boundaries are idealisations.
* **Contact.** A soft layer stores some of the energy. At 6 mm the bending ratio stays above one when the layer has twice the baseline wall compliance. It falls below one at four times. In the 540 cases, adding a layer with the same compliance as each baseline increases the count with lower bending stress to 424 with attached ends.
* **Support stiffness.** For a centred patch with full stiffness, 105 of 108 cases have lower equal-energy bending stress. Taking all locations together and reducing effective stiffness to a hundredth leaves only 13 of 540 improvements. The wall still pays the same material cost.
* **What counts as protection.** In 203 of the 540 full-stiffness cases the structure stiffens while the peak outer bending stress increases at equal energy. Only 245 have both lower wall bending stress and a partition compression stress below the baseline peak bending stress. That common stress benchmark is illustrative. Compression and bending failure can differ.

Counts use attached ends and no contact layer unless specified. The grid crosses initial thicknesses 3, 3.4 and 3.8 mm, gaps 10 and 20 mm, partition widths 0.5, 1 and 1.5 mm, stiffness multipliers 0.01, 0.1 and 1, support positions 6, 12 and 18 mm, patch centres 6, 9, 12, 15 and 18 mm, and widths 4 and 10 mm. Reflections repeat by design. These 1,620 cases provide sensitivity checks, with no estimate of the prevalence of any configuration.

## Calculation and limits

For span L, initial wall thickness t₀, gap d and partition width w, use t = t₀ − wd/(L − w). Set elastic modulus and breadth to one. The partition acts as an axial spring with stiffness k = ηw/(d + t₀ − t), where η allows extra compliance at the support. The strip uses linear bending and shear with Poisson ratio 0.3 and shear coefficient 5/6. Omitting shear reverses the direction of the equal-energy comparison in 31 of 1,620 cases. The short spans near the support make local stresses especially uncertain.

For unit patch and unit point loads at the support, compute bending moments and shear forces along a simply supported strip. Integrate their products weighted by inverse bending and shear stiffness. Call the two self terms A and C respectively and the cross term B. Three-point Gauss integration between load boundaries and the support is exact for these polynomials in exact arithmetic. The reaction R minimises A − 2RB + R²(C + 1/k), giving R = kB/(1+kC). Edge release caps R where either end reaction reaches zero. The minimum gives compliance. Peak absolute moment is checked at boundaries and where shear vanishes inside the patch. Surface bending stress is six times that moment divided by t².

For compliance ratio c and contact layer compliance p in baseline units, equal elastic energy multiplies force by √((1+p)/(c+p)). This is a static energy comparison. It omits inertia, bone failure, curvature, partition buckling, stress concentrations at joints and changes in patch area. The [CT-based model](BROW_CT.md) retains more geometry. The strip isolates what changed when material moved. Neither establishes that swimming selected for lighter skulls or that blows selected for prominent brows.

Run `sh replay_wallbrace.sh` here with Python 3 and Lean 4.36.0. The [replay](replay_wallbrace.sh) compares [results](wallbrace.txt), runs [tests](test_wallbrace.py) including an independent uniform-load solution, and checks [Lean](WallBrace.lean). Lean verifies the reference area, a reaction bound and the contact reversal conditional on bounds from the [solver](wallbrace.py). It does not certify the solver.
