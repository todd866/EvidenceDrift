# Was the area around the eye especially exposed in assaults?

> **Working note · open for review.** AI-assisted reanalysis of published aggregate percentages. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Orbital%20injury%20denominators).

**Much of the apparent excess around the left eye comes from how often the face was injured at all.** The left cheek shows a different pattern. This matters when asking where to place simulated impacts in a [test of brow protection](COMPLIANT.md).

A [matched study, Tables 1 and 3 and anatomical supplement](https://pmc.ncbi.nlm.nih.gov/articles/PMC7924666/) compared 78 older adults with visible injuries in successfully prosecuted physical abuse cases with 78 injured emergency patients who had fallen unintentionally. The researchers matched age group, sex and living arrangement. Assuming ordinary rounding to whole percentages, each count below is uniquely determined.

| Recorded injury | Abuse | Fall | Abuse among those with facial injury | Fall among those with facial injury |
|---|---:|---:|---:|---:|
| Face | 47/78 | 22/78 | — | — |
| Left eye region | 17/78 | 7/78 | 17/47 (36%) | 7/22 (32%) |
| Left cheek or cheekbone | 17/78 | 2/78 | 17/47 (36%) | 2/22 (9%) |

The eye region includes the eye itself and several locations around it. The category that adds the cheekbone has exactly the same count in each group. Under the supplement's definitions, every recorded left cheekbone injury must therefore already be in the left eye region group. Those two rows of the original table supply overlapping evidence. The separate cheek category adds the outer cheek and need not coincide with either. No counts should be added across these sites.

## Two ways to divide the difference

Keep the fall group's share of facial injuries involving the left eye region fixed at 7/22. Increasing facial injuries from 22 to 47 then adds about eight expected cases. Changing that share to 17/47 adds the remaining two. Doing the steps in the other order gives a similar conclusion for this region.

| Site | Total gap per 100 injured people | Attributed arithmetically to face frequency | Remaining site share component |
|---|---:|---:|---:|
| Left eye region, face frequency changed first | 12.82 | 10.20 | 2.62 |
| Left eye region, site share changed first | 12.82 | 11.59 | 1.23 |
| Left cheek, face frequency changed first | 19.23 | 2.91 | 16.32 |
| Left cheek, site share changed first | 19.23 | 11.59 | 7.64 |

The order matters more for the cheek. These are descriptive decompositions. Selecting people with facial injury can change the mix of mechanisms, break the matching and introduce bias. A site can be injured because it is exposed, fragile or simply easier to document.

## Can the original pairs resolve it?

The article reports McNemar testing and p = 0.03 for the left eye region. With just the margins, zero to seven pairs could have that injury on both sides. The two-sided exact binomial p spans 0.00195 to 0.06391. The printed p adds information. Rounding to two decimals gives **three** such pairs under the exact or continuity-corrected test, **one or two** under the uncorrected normal approximation. The printed result is quite possible.

Even take three shared orbital pairs and suppose all 22 fallers with facial injuries were matched to people with facial injuries. The seven fallers with orbital injuries are then all included. On the abuse side, three to seventeen people in those pairs could have orbital injuries. The remaining 25 facial injuries outside those pairs could accommodate all fourteen unshared orbital injuries. The within-pair count difference can run **from −4 to +10**. This illustration uses the margins and orbital p alone. It does not reconstruct the original pairs or fit the reported confidence intervals. The study selected sites from many overlapping regions, so the nominal p is exploratory.

## What remains unknown for the fighting hypothesis

Table 1 records hand or fist involvement in 62 of **100** abuse cases, with multiple mechanisms in 36. Only 78 cases entered the injury comparison. From those margins alone, anywhere from zero to all 17 left eye region injuries could occur in cases involving a hand or fist. Even membership in that group would leave the cause of the particular injury unknown.

The difference in counts specifically **above** the left eye could range from −7 to +17 because the paper groups that site with others. The table cannot establish which side was struck more often either. An unlisted right-side result is no evidence of zero injuries.

For an evolutionary reconstruction, keep three quantities separate. How often did a conflict reach the face? Given facial contact, where did the blow land? Given contact and anatomy, what damage followed? [Historical evidence on disputes](../ecology/COUNCILS.md) and [hospital evidence conditional on orbital fracture](ORBITAL.md) sample different parts of that sequence. These selected older adults cannot supply strike frequencies for ancient combat. A model that weights brow impacts by the raw 22% would silently answer all three questions at once.

## Reproduction

[Python](paired.py) and [output](paired.txt) use only aggregate numbers from [the study](https://doi.org/10.1016/j.annemergmed.2020.03.020). [Tests](test_paired.py) compare the attainable differences against all four-pair configurations with three outcomes per person. [Lean](Paired.lean) checks nesting, bounds from the margins and the first decomposition after clearing denominators. It does not verify the coding or statistical assumptions.

```sh
python3 paired.py > paired.tmp
diff -u paired.txt paired.tmp
python3 -m unittest test_paired
lean +leanprover/lean4:v4.36.0 Paired.lean
```
