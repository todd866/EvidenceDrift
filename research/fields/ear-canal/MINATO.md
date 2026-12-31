# Did the Minatogawa people with ear growths have lighter skeletons?

> **Working note · open for review.** AI-assisted reanalysis of published archaeological measurements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Minatogawa%20sections). The comparisons use historical skeletal assignments and a manual reading of a scanned table.

**The two fossils with both a brow score and ear growths have relatively small polar moments in all six measured leg sections. Only two of the six sections have more than 10% less bone area than their reference means.** The distinction matters for an aquatic history. The same amount of bone can be distributed closer to the centre of a shaft, reducing its polar moment without reducing the amount of bone in that slice.

## Whose evidence is it?

[Minatogawa I and IV](BROW_EAR.md) supply two of the three mild positives in our combined fossil brow and ear comparison. [The ear supplement, Table S2](https://doi.org/10.1371/journal.pone.0189390.s001) records grade 1 on the right for both, grade zero on the left for I and no left grade for IV. Minatogawa II has a right grade of 2 but lacks a brow score in the comparison. III has no entry in that ear table. There is no matched group of unaffected people here.

The [skeletal inventory](https://umdb.um.u-tokyo.ac.jp/DImages/Kankoubutsu/IBulletin/no19/no19006.html) describes assignments to four main individuals and additional isolated bones from a limestone fissure. The links below follow the assigned numbers. They do not independently verify which bones belonged together. This [Late Pleistocene Okinawan sample](https://www.jstage.jst.go.jp/article/ase/120/2/120_110804/_html/-char/en) is much later than the proposed development of coastal complexity around 100,000 years ago.

There is independent evidence for aquatic technology **about one kilometre upstream**. At [Sakitari Cave](https://pmc.ncbi.nlm.nih.gov/articles/PMC5056111/), a finished shell fishhook was associated with charcoal dated to 22,380–22,770 calibrated years before present. The cave also preserves evidence for seasonal harvesting of freshwater crabs and snails. The sites and contexts differ. The find does not assign a fishing technique, swimming history, diet or even the same occupation interval to either skeleton. A river corridor with access to the sea fits the regional evidence.

## What the shafts show

The [X-ray study, Table 1, p. 71](https://www.jstage.jst.go.jp/article/ase1911/92/2/92_2_69/_pdf#page=3) estimated bone cross sections near the middle of the shafts. Some midpoints were estimated from broken bones. We compare I with the printed recent Japanese male means and IV with the female means, following the table. The reference series range from 11 to 22 per bone and sex. All entries below are ratios to a reference, with 1 meaning equal.

| Skeleton and bone | Section area A | Polar moment J | J/A² relative to ratio of means | Relative to area²-weighted reference |
|---|---:|---:|---:|---:|
| I femur | 0.999 | 0.963 | 0.965 | 0.985 |
| I tibia | 0.941 | 0.799 | 0.902 | 0.922 |
| I fibula | 0.945 | 0.645 | 0.722 | 0.738 |
| IV femur | 0.839 | 0.707 | 1.004 | 1.040 |
| IV tibia | 1.079 | 0.819 | 0.703 | 0.745 |
| IV fibula | 0.728 | 0.507 | 0.959 | 0.992 |

* **I's fibula** has about 6% less bone area and 36% less polar moment than the reference means. How far the tissue lies from the centre accounts for much of the difference.
* **IV's femur** has about 16% less area. Squaring 0.839 gives about 0.704, close to the observed 0.707 for J. Uniform scaling alone nearly reproduces this contrast.
* **IV's tibia** has about 8% more area and 18% less polar moment. Inferring less bone from the smaller moment would reverse the observed difference.

All six J values lie within 1.56 reported reference standard deviations of their means. The six sections come from only two skeletons. The [original description](https://umdb.um.u-tokyo.ac.jp/DImages/Kankoubutsu/IBulletin/no19/no19012.html) expresses uncertainty about IV's sex and describes strong upper limbs alongside slender lower limbs. Switching IV to the male reference puts all three of IV's J values more than two standard deviations below the respective means. Two of the three J/A² ratios then exceed the male reference. The reference choice changes how unusual the sections appear.

The other skeletons complicate any simple gradient. II, with the higher recorded ear grade, has a femur section about 18% larger in area than IV's and about 9% greater in J. III's tibia and fibula both exceed the female means in area and J. III's unknown ear grade cannot serve as a negative control.

## What the calculation removes

J sums each area element times its squared distance from the section centre. Uniform enlargement by a linear factor s multiplies A by s² and J by s⁴. The ratio J/A² therefore removes that particular scale change. It does not adjust for stature, body mass, loading history, age or differences in bone material. J alone cannot establish torsional strength in an irregular shaft.

The third column of ratios uses the reference mean J divided by squared mean A. The final column substitutes mean J divided by mean squared A. This is the mean of individual J/A² values weighted by A², assuming the same bones contributed to the summaries. If the reported SD is a sample SD, mean squared A equals squared mean A plus (n−1)/n times the variance. Neither reference gives the unweighted average of individual shape ratios. That would require the joint observations.

The observations leave room for differences in growth, terrain, activity and body size. They do not measure displaced volume, total skeletal mass or buoyancy. The [exercise comparison](../face/JUMPS.md) offers a separate reason to consider how much loading occurred on land even in people who swam frequently.

## Reproduction

[Code](minato.py) · [Output](minato.txt) · [Tests](test_minato.py) · [Lean](Minato.lean). The code verifies the archived PDF hash and checks ear scores against the supplement. Section inputs were hand-transcribed from the rotated scan. Tests compare J with the sum of perpendicular moments to the printed precision. Lean checks scaling and the two contrasts for IV conditional on the inputs. The fourth root of the J ratio in the output is the hypothetical uniform linear scale that would reproduce that moment alone.

```sh
uv run --python 3.13 --with pymupdf==1.28.2 python minato.py > /tmp/minato.out
diff -u minato.txt /tmp/minato.out
uv run --python 3.13 --with pymupdf==1.28.2 python -m unittest test_minato
lean +leanprover/lean4:v4.36.0 Minato.lean
```
