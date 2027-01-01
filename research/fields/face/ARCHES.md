# One bridge or two arches?

[Does a higher win rate mean a face can take a blow?](GRAPPLING.md)

[Does the most prominent part of the brow do the most work?](CONTACTMAP.md)

[Which blows could a brow do little about?](TAILS.md)

> **Working simulation · open for review.** AI-assisted comparison of two anatomical surfaces. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=One%20bridge%20or%20two%20arches). The surfaces are real reconstructions. The changes and encounters are hypothetical.

Imagine two communities with the same number of public fights. In one, most contact comes during grappling. In the other, people trade blows under rules about when to stop. A skeleton might preserve a broken arm from one encounter and nothing from a hundred others. Even a perfect count of fights would leave out how the face was loaded.

The [Fuegian comparison](../ecology/FRONTAL.md) left us with two different anatomical questions. How far does the forehead project between the eyes? How far does each arch project over an eye? I gave a model face a fixed amount of extra material and moved it between these regions.

**Splitting the material between the two arches worked better on the anatomical atlas. On the reference CT, a single central patch worked better when the two rounded contacts were side by side.** The anatomy and the pattern of contact both matter.

## What the same volume buys

The numbers are summed reductions in model eye compression over 168 straight approaches on each surface. Larger is better for that outcome. Each column gives the fraction of extra volume shared equally between the two arches. The remainder goes to the midline. All five allocations are compared with the same unaltered surface for that row.

| Surface and contact pair | All central | 25% to arches | 50% | 75% | All to arches |
|---|---:|---:|---:|---:|---:|
| Atlas, vertical | 0.001 | 2.432 | 5.067 | 7.915 | 10.986 |
| Atlas, side by side | 0.096 | 0.384 | 0.702 | 1.050 | 1.430 |
| CT, vertical | 0.442 | 0.394 | 0.419 | 0.524 | 0.766 |
| CT, side by side | 2.887 | 2.117 | 1.541 | 1.152 | 0.959 |

These are the lower patch position (19 grid units above the eye centre), spherical eyes, middle work setting and CT threshold 1500. Compare within rows. Each row has its own scale and available surface. At these settings **neither extreme allocation eliminated eye compression on any previously exposed path**. The reductions are partial. Some come with increased total reaction force. For instance, on the vertical CT paths the two arches reduced compression while raising force on 37 paths. The model cannot assign a net injury benefit.

A single arch can take the entire budget if we are only trying to protect one particular eye. In that separate comparison, on the CT with side-by-side contacts, the targeted arch beats the midline 4.626 to 3.277. Once the arches must share, the ordering reverses. The two comparisons normalise volume separately. The one-eye comparison can pick a different side on every path. A person living through many encounters has to carry the same anatomy into each one.

## First contact can miss most of the effect

On the CT with vertical contacts, advancing the targeted arch moves first contact earlier on four paths. All four switch from eye first to bone first. On **58 other paths** eye compression decreases even though first contact occurs at the same time. A surface that starts behind the leading point can take up load as the springs compress. This is a reason to compare the eye's displacement after contact with the simpler question of what touches first.

## How fragile is the reversal?

* At all three CT thresholds (1300, 1500, 1700) the central allocation wins for side-by-side contacts at the middle work setting and height 19. For vertical contacts the arch advantage disappears at 1700. Moving the centre patch two units to one side also reverses the vertical result at 1500.
* At height 25 and threshold 1500 the same two orderings hold, with smaller differences. At the lowest work setting and height 19 the CT favours the centre for both layouts. The atlas favours the arches in both layouts at all three work settings at height 19.
* On the reference CT at height 19 and middle work, compare just the two extreme allocations. Give vertical contacts 85% of the weight and the centre wins. Give them 86% and the arches win. This is an illustration of sensitivity to the encounters we choose. There is no estimate here of how frequently either layout occurred.

For the historical reconstruction, I would separate the rewards for joining a contest from the injuries that affected a person's ability to keep hunting, paddling or caring for others afterwards. Losing vision might matter intensely to a crew. The loss of a skilled crewmate could also give the crew a reason to regulate contests. That history and a history of frequent dangerous encounters could both produce strong incentives to protect the eye. They imply different opportunities for anatomical selection. The simulation cannot rank them or assign styles of fighting to past communities.

## What was held fixed?

I used the [paired spring model](TRANSFER.md) with the [earlier eye placement](ADVANCE.md). Two linked round surfaces 18 units apart approach along the front axis. The midpoint is at −8, 0, 8 or 12 units towards the centre from either eye. Seven heights from −12 to 12 in steps of four and radii of 12, 16 and 20 give 168 paths per layout. Even the innermost contact misses the opposite 12-unit sphere. These are geometric probes. They do not reconstruct an actual fist.

Both eyes use a common bone grid anchored to the first eye. The atlas eye centres are 59.60785 units apart horizontally with an apex depth difference of 0.002. The CT uses the previous proxy spacing of 56. The central patch is halfway between eye centres. The other patches are directly above the eyes. Smoothly tapered widths extend 11 units on either side and 10 vertically, with less displacement on deeper surfaces. Integrated forward displacement times grid cell area is the volume proxy. The smallest patch integral at peak advance four sets the common budget. The one-eye experiment uses just its two patches to set that budget. No model of sinus growth or real bone mass is implied.

The springs store work independently. Bringing a surface forward can only reduce or preserve eye compression in this construction. The informative comparison is the magnitude and location of the effect. Bone failure, soft tissue, head motion, glancing blows, developmental constraints and the costs of extra bone remain open. One atlas and one CT with alternative segmentations cannot estimate a population distribution.

## Reproduce

Follow the [atlas download instructions](ATLAS.md#replay) and run `sh replay_arches.sh /tmp/bp3d.zip` here with curl, uv and Lean via elan. The [replay](replay_arches.sh) uses the existing digest-checked loaders, compares [results](arches.txt), runs [tests](test_arches.py) and checks [Lean](Arches.lean). [Python](arches.py) checks volumes and uses the existing force and work checks. Lean verifies the 85/86 arithmetic allowing last-digit rounding and a budget identity. It makes no anatomical claim.

In the output, unprefixed scenario rows compare the targeted arch with the midline. Columns count earlier contact, eye-to-bone switches, summed gain, eliminated exposures, gains with higher total reaction and gains without earlier contact. The split rows give the five whole-face allocations. Endpoint rows give central and bilateral gains followed by spared and higher-force counts for each. Offset rows give those gains at −2 and +2. D is the reference compression at the chosen work input.

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [UNC CT courtesy of North Carolina Memorial Hospital](https://graphics.stanford.edu/data/voldata/). Only aggregate simulations and code are distributed.
