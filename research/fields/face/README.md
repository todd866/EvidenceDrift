# What kinds of life shape a jaw?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fface%2FREADME.md). Please use public evidence only.

[Can the brow intercept contact before it reaches the eye?](RIM.md)

[Biological anthropology](../ANTHROPOLOGY.md) · [Historical reconstruction](../HISTORY.md) · [Trauma, diet and genetics](EVIDENCE.md) · [Social evidence](SOCIETY.md)

A face develops while its owner eats, grows and interacts with others. Across generations, a form useful under one load can be inherited alongside traits under different selection pressures. I would currently put the greatest weight on **development and feeding as recurrent influences, with protection from impact a plausible additional benefit that varies by load and anatomy**. The simulation changes how I interpret that benefit. An apparent local improvement can transfer stress elsewhere. Relatively rare impacts can still matter if the consequences for survival or reproduction are large. These data do not establish the size of that contribution.

A prominent chin, a broad mandibular angle and reinforcement of the front of the jaw are three different changes. The model varies each separately. Moving the point of contact tests only one mechanical consequence of a projecting chin. Neither model contains a variable for political organisation. The [social comparison](SOCIETY.md) asks what social practices could plausibly alter exposure.



## Two mechanical representations

**A controllable frame.** [The solver](jaw.py) represents a symmetric jaw with twelve hollow circular Euler–Bernoulli beam elements, six degrees of freedom per node, an assumed modulus of 14 GPa, Poisson ratio 0.3 and density 1.8 g/cm³. These are modelling choices. Each end is held in position with rotation fixed or resisted by a spring of 100,000 N mm/rad. The motion calculation uses all free modes, lumped mass, no damping and a half-sine pulse of 2, 5 or 10 ms. The reported normal stress includes axial loading and bending at the extreme fibre, excluding shear and torsional stress. Peaks are sampled at 1,201 times from onset through three pulse durations.

[The grid](experiment.py) crosses three widths (90, 100, 110 mm), three contact offsets (3, 6, 9 mm), two anterior radius multipliers (1 and 1.2), three volume rules and two support conditions. Each configuration has four static contact cases, twelve dynamic cases and two static bite controls. That gives **1,944 solves**, including 1,296 pulses. Contact loads have 100 N amplitude. Symmetric elevator forces are rescaled to a total bite reaction of 100 N. The grid explores parameter choices. It is not a sample of 1,944 individuals.

**A CT-derived shape.** [The second solver](voxel.py) uses the [public segmentation](https://doi.org/10.17632/vb9ggffgdp.2) (Mendeley Data, version 2, CC BY 4.0, attribution in the linked dataset and below). The archive contains one binary 125 × 85 × 108 array. Its largest face-connected component supplies 59,895 eight-node bricks with 75,535 nodes after dropping two isolated voxels. The source does not establish how many individuals this volume represents. It supplies neither calibrated density nor a sampling distribution. No original clinical scans or personal records are included here.

The static continuum calculation assumes homogeneous isotropic material, unit grid spacing and modulus, Poisson ratio 0.3, eight Gauss points per element, constrained superior posterior patches and distributed loads. It solves 226,605 degrees of freedom before constraints. Three contact directions combine two independent unit solutions. Chewing uses a balanced vertical force pair over two bilateral patches. The coordinate masks, approximate inclination, loading areas and four reporting regions are explicit in the code. Body and ramus regions include some chewing load locations, which can inflate local values. These are approximate anatomical assignments. The regional 99th percentiles use voxel-centre von Mises stress, scaled by 1,000 in the output. They cannot be numerically equated to the frame's peak normal stress.

## Results worth carrying forward

1. **Protection depends on the region.** Increasing the four anterior radii before rescaling to a fixed total volume lowers anterior stress in all 216 paired pulse comparisons, yet raises whole-frame peak stress in all 216. Under frontal loading, median changes are −25.08% and +15.08%. Rescaling shrinks remote sections. Hold the two neck radii fixed instead and the frontal whole-frame median changes to −1.96%, with mixed signs. The first result depends on where the material came from.
2. **Projection depends on direction.** Moving the contact from 3 to 9 mm changes nothing under a collinear force by construction. The lever arm adds no moment. Under the upward oblique pulse the median increase in peak stress is 22.42% in the proportional equal-volume model, versus 3.62% under the downward case. These medians compare each condition to its own baseline. The baselines differ across mechanical tasks.
3. **Width has no universal sign.** In the CT model, increase transverse scale by 10% and divide anteroposterior scale by 1.1 at constant voxel volume. Anterior stress rises 25.4% for the frontal case and falls 7.7% in the upward case. The neck changes by +21.3% and −18.3% respectively. The frame, which moves the angles alone, does not reproduce that upward sign change under proportional volume control. The shape transformations, supports and stress measures differ. This is a reason to compare specific transformations across more anatomies.
4. **Chewing can also favour reinforcement.** Both bite controls show lower anterior stress after reinforcement. A reduction under contact alone would be weak evidence for the historical cause. The grid has equal peak forces across tasks, with no information on how often each occurred or the biological cost of damage.

All paired contrasts use the largest versus smallest parameter value with other settings held fixed. Flat means a change within ±0.1%. Reported ranges describe the grid. They are not confidence intervals. The figure excludes the static contact checks.

## From a load case to a lifetime

A broader jaw could experience more stress under one task and less under another. To ask how much the lost history matters, [mix two model responses](mixtures.py). Set the cost of the original shape to one in each task. For the altered geometry take the stress ratio to the power 1, 2 or 4, then average the two costs using a hypothetical weight for each task. These are sensitivity choices. The weights can include both frequency and severity. No archaeological calibration is available.

For frontal and upward loading, the linear cost rankings switch when upward loading receives 53.8% of the weight at the neck but 76.7% at the front. At 65% one region benefits and the other loses. With the fourth power the thresholds move to 67.7% and 84.3%. The shape itself cannot tell us which consequences mattered to its owner. Feeding, recovery time and trade-offs with other structures add dimensions to that ambiguity.

## Where the models fail to represent life

The frame's short, thick segments limit a slender-beam approximation. Both models omit periodontal compliance, local cortical structure, soft tissue, damage, healing, active joint motion and head movement. Stress peaks near the supports deserve special scepticism. A [three-specimen impact experiment](https://pubmed.ncbi.nlm.nih.gov/18227031/) reported chin failure and maximum simulated stress at the chin. Our CT model puts the highest regional tail stress at the neck in its frontal case. The fixtures and outcome differ. We cannot claim validation against fracture location. Reproducing physical fixture and contact conditions matters more here than adding finer decimal precision.

## Reproduction and data handling

From this directory with Lean 4.36, curl and uv installed, run

```sh
uv run --with-requirements requirements.txt python verify.py
uv run --with-requirements requirements.txt python verify.py --sources
uv run --with-requirements requirements.txt python figure.py
uv run --with-requirements requirements.txt python brief.py
```

The first command runs the Lean proofs, six mechanics checks, the 1,944 solves and local numerical replays. The second additionally downloads and checks the public inputs in temporary storage, replays the cross-cultural and genomic summaries, reconstructs the Farasan site comparisons and solves the voxel model. On the shared worker put the source pass under `heavy-slot --`. The output comparison uses the recorded printed precision. Different numerical libraries can affect the last digit. To inspect each synthetic run, give `experiment.py` a CSV output path.

[Checks](test_jaw.py) include a cantilever, symmetry, volume and mass conservation, a separate ODE solution including resonance, fourfold denser time sampling in eight conditions, rigid modes and a constant-strain brick. The voxel run verifies linear residual and net force balance. Numerical verification and biological validity remain separate.

CT source credit under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) belongs to the [dataset contributor](https://data.mendeley.com/datasets/vb9ggffgdp/2). Changes include component filtering, aspect scaling and simulated loads. Only derived summaries are stored here. All literature discrepancies remain private pending independent review.
