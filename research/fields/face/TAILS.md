# Which blows could a brow do little about?

> **Working simulation · open for review.** AI-assisted comparison of two reconstructed surfaces. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Which%20blows). All units are model units. No injury threshold or ancestral frequency is assumed.

A crew could manage many ordinary fights and still be changed for years by one person losing sight. That makes two different questions worth asking. Which shape reduces the burden across many contacts? Which shape reduces the largest compressions that remain possible?

**On the reference CT, the lower orbital rim and upper cheek gave the largest average reduction. The arches gave the largest reduction in the worst tenth of paths at the highest work setting. Even there the effect on that tenth was small.** On the atlas the ranking ran the other way, with almost no difference at the severe end. No edit reduced the single largest compression on either surface.

## Same face, different priorities

I rotated a pair of linked round contacts through twelve orientations. I kept the direction of travel straight ahead. I divided the same amount of added surface volume between the midline, both arches and both lower rims in quarter shares. Each of the 15 allocations faced the same 2,016 paths per surface. I sorted the compressions again after every edit so a different path could take the place of one that improved.

Here are mean reductions at the highest work setting (D = 8). The last column averages the largest 202 values before editing and subtracts the average of the largest 202 afterwards. This is roughly the worst tenth of the grid. It says nothing about the frequency of such contacts in life.

| Surface | Where the whole allowance goes | All paths | Largest 202 |
|---|---|---:|---:|
| CT | Lower rims | 0.16662 | 0.00330 |
| CT | Arches | 0.03914 | 0.01434 |
| CT | Midline | 0.04965 | <0.00001 |
| Atlas | Lower rims | 0.01116 | 0.00039 |
| Atlas | Arches | 0.04037 | 0.00028 |
| Atlas | Midline | 0.00652 | <0.00001 |

Before editing the CT, mean compression was 3.734 across all paths and 7.994 in the highest 202. Putting everything below the eyes reduces the first mean by about 4.46%. Putting everything in the arches reduces the second by about 0.18%. The CT ranking holds at all three bone segmentation thresholds. Those thresholds reuse one scan. The atlas is a useful counterexample to treating this as a general ranking of human faces.

The choice of 202 paths is illustrative. The [full calculations](tails.txt) compare cumulative compression at every cutoff from one path to all 2,016. On the CT at D = 8 the lower rims tie or beat every alternative at 1,500 cutoffs. The other cutoffs include some where the arches do better. Adjacent cutoffs share almost all their observations.

## An opening that remains

At D = 4, every allocation left the average of the highest 202 compressions at exactly four on both main surfaces. That happens for a simple reason. In this model, if the rounded contacts reach the eye and can travel another four units before touching any surrounding bone, the eye spring absorbs all the available work. There is no further travel for the bone to affect.

| Surface at D = 4 | Paths with bone still clear or just touching at arrest, unedited | Same paths meeting this condition under every allocation |
|---|---:|---:|
| Atlas | 333 | 304 |
| Reference CT | 331 | 214 |

The right column extends to intermediate mixtures. At any sampled point a mixture advances the surface by a weighted average of the three pure advances. If even the furthest of them cannot engage early enough, neither can their average. The [Lean check](Tails.lean) verifies this step for integer gaps and rational shares. The software supplies the geometry.

Eye position changes this result. With the CT eye two units farther back, the common count drops from 214 to 121. Two units farther forward takes it to 377. These are geometric sensitivity checks. The model omits eyelids, soft tissue, skull motion and deformation, reflexes and changes in the direction of travel. The compression ceiling follows from a single independent eye spring. Its existence here does not establish a biological limit.

## Why this matters for a historical reconstruction

A community might regulate the rare encounters for which local reinforcement offers little help. People might intervene before a contest escalates, prohibit particular blows, or compete in ways that expose the arms instead. Conversely, repeated lower-level loading could still matter even if a catastrophic injury were possible. The [Fuegian injury evidence](../ecology/FUEGIAN.md) illustrates how hard it is to reconstruct those distinctions from the injuries that survive.

I would keep the protective hypothesis in play for particular contacts. A claim that larger arches generally protect a crew from losing a skilled member needs considerably more evidence. Even the mechanical outcomes can disagree. On 588 of the CT paths at D = 8, the arches reduce eye compression while increasing total reaction force. We lack a conversion from either quantity to lost vision, time away from work or reproductive success. A history of access to care and of who could replace an injured person belongs alongside the mechanics.

## Reproduce

Follow the [atlas download instructions](ATLAS.md#replay) and run `sh replay_tails.sh /tmp/bp3d.zip` here with curl, uv and Lean via elan. The [replay](replay_tails.sh) compares [aggregate output](tails.txt), runs [tests](test_tails.py) including both endpoint orientations against [the earlier comparison](ARCHES.md), and checks Lean. [Python](tails.py) uses the same common grid, spherical eyes, work inputs, digest checks and volume allowance. No images or meshes are redistributed.

The centres of the two rounded contacts are 18 units apart. Their axis rotates from 0 to 165 degrees in steps of 15. Two eyes, four lateral offsets, seven heights and three radii give 168 paths at each angle. All paths receive equal weight. The lower patches mirror the upper patches at 19 units below the eye and share volume equally between sides. Each digit in an allocation gives quarters assigned to the centre, arches and lower rims respectively. For example, 031 puts three quarters in the arches and one quarter below. No lower midline patch constrains the allowance.

Output rows marked pure give summed reductions for the highest 202 and all paths, then counts of reductions with higher force. Divide the sums by 202 and 2,016 respectively. Ceiling rows use the earliest bone engagement relative to the eye. Only that geometric test varies the eye position. Ties in ranked totals use a tolerance of 0.0000001. D is the eye-only compression allowed by the work input. The [solver](transfer.py) checks energy and force at arrest. Extra forward projection cannot increase eye compression under its assumptions.

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [UNC CT courtesy of North Carolina Memorial Hospital](https://graphics.stanford.edu/data/voldata/).
