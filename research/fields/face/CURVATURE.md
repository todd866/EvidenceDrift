# Does an inherited feature of the visible brow point to where bone could protect the eye?

[Does a compact patch in the same place work as well?](MARGINS.md)

> **Working comparison · open for review.** AI-assisted spatial analysis of published aggregate maps and two simulated surfaces. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20map%20alignment). The alignment across sources is approximate.

A successful fisher might earn standing in a public contest and risk losing the sight needed for work. If extra bone helped protect the eye, could a study of inherited facial variation tell us where to look for it?

**One twin map picked out mechanically interesting areas on both reconstructions. A simple strip above the eye did better on one of them.** I would include the position of that strip alongside the twin map in a future study with bone, skin and eye position measured together. We cannot yet tell whether inherited differences at these locations actually move bone forwards.

## What the twin study measured

[Tsagkrasoulis and colleagues](https://doi.org/10.1038/srep45885) analysed the visible facial surface of women in TwinsUK. The methods give 197 identical and 279 fraternal pairs after quality control, 952 women with a mean age of about 59. The paper describes 4,096 landmarks. I used the [interactive maps](https://heritabilitymaps.info/) linked by the paper. Each display surface has 4,249 vertices in the same positions. I treat those vertices as samples of a displayed field. They cannot be counted as independent genetic estimates.

The four maps describe how much variation in different measures of local bending the fitted models attribute to inherited differences in this cohort. The shape index describes the type of surface, such as a ridge or a hollow. High heritability of this index says little about whether the surface there bulges out, how far the bone projects, or how much the shape varies in absolute terms.

## Put the same projection in different places

I transferred the rankings from each map to the area above each model eye. I moved the top fifth of that area forward by one model unit. For comparison I spread the same total displacement evenly, concentrated it in the fifth closest to the vertical line through the eye, or used the locations selected in the [earlier mechanical study](CONTACTMAP.md). All choices were evaluated on the same 252 diagonal contact paths on each surface.

The numbers are **summed reductions in peak model eye compression**. Larger means more relief. Before an edit the sums were 480.51 and 556.38 respectively. The largest gain below is about 2.2% of its baseline.

| How the area was chosen | Atlas | CT |
|---|---:|---:|
| Even spread | 2.94 | 1.40 |
| Vertical strip centred above eye | 6.14 | 1.90 |
| Heritability of mean curvature | 2.99 | 2.20 |
| Heritability of Gaussian curvature | 3.57 | 4.53 |
| Heritability of curvedness | 3.26 | 3.52 |
| Heritability of shape index | 4.62 | 4.93 |
| Highest shape index on the average face | 0.18 | <0.01 |
| Locations selected on other contact paths | 10.67 | 6.35 |

The last comparison uses information about each model’s geometry and the contact task. The twin maps had no such information. I singled out shape index after seeing all four results. Picking the highest raw index on the average face is one geometric control. Picking its lowest instead gave 2.71 and 2.95. The index has a direction and neither end measures forward projection.

## Is it just height or distance from the nose?

Starting with the shape-index heritability edit, I redistributed each horizontal row’s displacement evenly along that row. This preserves how much was added at each height. Relief fell to 2.78 and 1.81. Preserving each vertical column instead gave 3.79 and 3.47. Both coordinates matter at this alignment.

I also calculated the effect of an infinitesimal advance in each pattern using the derivative of compression at the starting surface. Across 27 alignments the shape-index heritability pattern beat uniform displacement in 27 on the atlas and 25 on the CT. It beat the row control in all 27 on each and the column control in 20 and 23. Changing the CT threshold from 1,500 to 1,300 or 1,700 gave 21 or 24 wins against the column control. For curvedness the corresponding count was just 10 on the atlas and 9 on the reference CT. These are related sensitivity checks. The full one-unit changes in the table use the reference alignment only.

## Where the historical inference stops

A shared pattern could arise because the eye socket constrains both the surface features we can measure and the paths that can reach the eye. Differences in soft tissue or the precision with which landmarks can be located could also shape the maps. A model of selection for protection needs a further link from inherited variation to **the relative positions of bone and the front of the eye**. The [profile association](PROFILE_BROW.md), [eye measurements](AXIS.md) and this comparison each leave part of that link unresolved.

A group might reward contest skill, protect indispensable workers or do both at different ages. Even a reliable mechanical advantage would leave those histories open. The calculation measures neither tissue injury nor reproductive success. It provides no basis for inferring a community’s politics or fighting history from appearance.

## Reproduce

Follow the [atlas instructions](ATLAS.md#replay) and run `sh replay_curvature.sh /tmp/bp3d.zip` here on Linux with uv, curl and Lean via elan. [Runner](replay_curvature.sh) · [analysis](curvature.py) · [results](curvature.txt) · [tests](test_curvature.py) · [Lean](Curvature.lean).

The script checks hashes and reads the viewer’s numerical quality field for the four heritability maps and the average shape index. I chose approximate eye positions by inspecting the average surface geometry. For model height h above the eye and distance u towards the nose, I used viewer coordinates x = 30 + 1.2h and z = 35 ± (37 − 1.2u), ignoring depth. I averaged the two sides after inverse squared distance interpolation on the nearest four projected vertices. The grid crosses eye heights 25, 30 and 35 with half separations 32, 37 and 42 and scales 1, 1.2 and 1.4. These are viewer units. There is no paired anatomical registration. The contact model uses the spherical reference eye and middle work setting. The two examples are an atlas and a CT surface, with two additional thresholds on that same CT. Lean checks the two-point redistribution identity and the ordering of rounded gains only.

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [UNC CT courtesy of North Carolina Memorial Hospital](https://graphics.stanford.edu/data/voldata/). Only aggregate simulations and code are distributed.
