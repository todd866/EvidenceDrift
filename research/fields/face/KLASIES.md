# Does a robust jaw take a bigger load?

> **Working note · open for review.** AI-assisted analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Klasies%20mechanics). A particularly useful check would be a comparison with actual cross sections through the same molar position.

Consider an inland hunting community coping with dangerous prey and predators, and a coastal community relying on coordinated swimming, fishing and dispute settlement. Frequent blunt blows could favour local reinforcement inland. If coastal institutions reduced such blows and surface swimming rewarded lower mass, the costs of keeping extra bone could exceed its benefits there. Both effects could act at once.

Two things would complicate that history. A dangerous inland hunt could reward unusually effective conflict control. A productive coastal landing could be worth fighting over. Even where violence differs, weapons, falls and bare-handed blows load different parts of the skeleton. The immediate question is which feature could actually resist the proposed load.

## South Africa near the proposed transition

[Klasies River Cave 1B](https://journals.uj.ac.za/index.php/safa/article/view/3144) preserves shellfish, terrestrial prey and human processing. A [stratigraphic reassessment](https://pubmed.ncbi.nlm.nih.gov/37660505/) places the well-chinned jaw KRM 41815 before 110,000 years ago. A developed chin therefore coexisted with a large mandibular body in at least one early specimen. A [separate comparison](https://pubmed.ncbi.nlm.nih.gov/19382177/) reports considerable size variation among Klasies jaws and other Pleistocene assemblages.

The [changing shore](../ecology/GLACIAL.md) matters. The [regional reconstruction](https://nora.nerc.ac.uk/id/eprint/522049/1/Loftus_etal_postreview.pdf#page=6) shows that the same sea-level drop moved the shore different distances along this coast. The specimens below need not represent contemporaries, permanent coastal residents, swimmers or a single social system.

## One ranking reverses

I used the dimensions at the first molar in [Table 3, printed page 148](https://in-africa.org/wp-content/uploads/2012/12/Rightmire-Deacon-1991-JHE-human-remains-from-KRM.pdf#page=18). Three of five Klasies jaws have the paired measurements for this comparison. I used the minimum dimensions where available, then checked the alternatives. Parenthesised measurements in the original carry uncertainty.

| Fossil | Height × breadth, mm | Breadth per 100 height | Ellipse area, mm² | Section moduli about two axes, mm³ |
|---|---:|---:|---:|---:|
| 13400 | 30.5 × 18 | 59.0 | 431 | 1,644 and 970 |
| 16424 | 22 × 12 | 54.5 | 207 | 570 and 311 |
| 41815 | 33 × 16 | 48.5 | 415 | 1,711 and 829 |

**The smallest jaw ranks above 41815 for relative thickness. The larger one has roughly three times the bending section modulus in one direction and 2.67 times in the other.** Under equal bending moment the modelled peak stress varies inversely with this modulus. Absolute dimensions matter. At equal material area and the same relative cavity size, 41815 instead has 1.061 times the first modulus and 0.943 times the second. Direction now decides.

## Mechanical assumptions

The [calculation](klasies.py) approximates each cross section by an ellipse of height h and breadth b with a concentric similar void of linear fraction q. For a solid ellipse q is zero. Material area equals πbh(1−q²)/4. Section moduli are πbh²(1−q⁴)/32 and πhb²(1−q⁴)/32. For a moment at angle θ the reciprocal effective modulus is the Euclidean length of the two direction components divided by their corresponding moduli. This follows by maximizing a linear bending stress over the outer ellipse.

I varied the two void fractions independently over 0, 0.5 and 0.75, used both reported dimension conventions where available and rotated the moment from 0 to 90 degrees in five-degree steps. Across 342 settings the 41815 to 16424 ratio ranges from 1.82 to 4.66. Perturbing each dimension independently by ±1 mm gives 1.27 to 6.34. At ±2 mm the low end reaches 0.88. These corner checks illustrate sensitivity, without estimated measurement probabilities. The [output](klasies.txt) includes the other comparison.

Teeth, cortical distribution, changing cross section, jaw joints and muscle forces are absent. A static section under a prescribed bending moment cannot establish fracture survival in a punch. Chewing can also reward bending resistance. The [Lean check](Klasies.lean) verifies the ranking reversal and an illustrative allocation ambiguity under stipulated payoffs.

## What would connect this to political history?

The two mechanisms imply different patterns. Reduced fighting could relax selection on contact regions while leaving limb loading high. Selection for easier flotation concerns the entire immersed body. Increased buoyancy can cost effort when staying underwater. Rowing, climbing and hauling can increase limb loading even where violence is rare. Separate local shape, absolute strength, total skeletal mass and habitual activity. Then compare dated changes in facial trauma, subsistence, access to water and settlement organisation independently of facial measurements. A robust individual cannot tell us how a community settled disputes.

Run from this directory. The script includes scaling tests and uses only the Python standard library.

```sh
python3 klasies.py > klasies.tmp && diff -u klasies.txt klasies.tmp
lean +leanprover/lean4:v4.36.0 Klasies.lean
```
