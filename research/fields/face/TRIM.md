# Which bones would a swimmer benefit from losing?

> **Working note · open for review.** AI-assisted reanalysis and mechanics model. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Swimming%20and%20trim).

[Hip measurements in Jeju divers who also worked on land](DIVERHIP.md)

[How land activity changed leg mineral gain in swimmers](JUMPS.md)

A family can live from shellfish without everyone swimming. Even for a regular swimmer, the location of extra mass matters. A load near the feet tends to lower them. A load near the forehead pulls the other way. Both make it harder to float. For a diver the same extra weight can ease descent and make the return harder.

**The strongest evidence here is for a cost of waist loading during surface swimming.** The step from that finding to selection for a smaller brow is particularly uncertain.

## An experiment with eight swimmers

In a [front-crawl experiment](https://pubmed.ncbi.nlm.nih.gov/8781846/) eight elite male swimmers wore a tube around the waist containing air, water or two kilograms of lead. Mean feet-down torque on a submerged balance was 12.80, 17.76 and 22.19 N m respectively. The swimmers then supplied cost measurements at 1.00 and 1.23 m/s. I used the rounded [Tables 1–2](https://www.teamtermin.com/docs/Underwater_Torque_Drag_Efficiency.pdf#page=3) and paired each swimmer with himself.

| Change in tube | Swimmers with higher average log cost per metre | Geometric change | Two-sided sign-flip p |
|---|---:|---:|---:|
| Air to lead | 8/8 | +19.4% | 0.0078 |
| Air to water | 7/8 | +11.9% | 0.0156 |
| Water to lead | 7/8 | +6.7% | 0.0703 |

For each swimmer I averaged the two log ratios before flipping signs. The reference distribution uses all 256 sign assignments under independent symmetric differences. The contrasts share measurements and these p values are unadjusted. This differs from the paper's Table 3 procedure. Forty-eight observations still come from eight people.

I divided torque by each swimmer's three-condition mean and cost by the corresponding mean at each speed. The pooled slope of normalized cost on normalized torque is 0.313, close to the printed 0.312. Dropping each swimmer in turn gives 0.289–0.334. Estimated drag and efficiency both increase in the air-to-lead contrast. Their estimation shares oxygen measurements and relies on an assisted-swimming extrapolation.

How much information separates torque from other effects of wearing the tube? Subtracting the condition means after normalization leaves only **2.83%** of torque's sum of squares. Averaging the two speeds, the residual cost slope is 0.162 and ranges from −0.111 to +0.299 on omission of one swimmer. This check removes the intended treatment contrast too. The data support a change with loading much better than they identify the contribution of rotation alone.

## A head and a leg pull in opposite directions

Assume a fully immersed change in solid tissue at [1.90 g/cm³](https://pmc.ncbi.nlm.nih.gov/articles/PMC5504181/) with equal loss of exterior volume in seawater at 1.025 g/cm³. Removing 500 g then adds 2.26 N of support. Its effect on the balance depends on the signed horizontal distance from the centre of lung volume.

| Illustrative location of removed material | Change in feet-down torque |
|---|---:|
| 30 cm towards head | +0.68 N m |
| 30 cm towards feet | −0.68 N m |
| 90 cm towards feet | −2.03 N m |

The 500 g examples isolate the lever effect. For a much smaller 19 g change 30 cm towards the head, the change is +0.026 N m. Neither mass is a fossil estimate. At fixed exterior volume the same mass loss would yield more support. The [calculation](trim.py) includes the scale one would obtain by mechanically applying the experimental slope. It cannot predict the energy cost of a new anatomy.

In a [three-dimensional analysis of 11 swimmers](https://pubmed.ncbi.nlm.nih.gov/11165288/), the estimated mean buoyant torque during the stroke tended to **lift the legs**. The recovering arm and part of the head left the water. A submerged balance and a moving swimmer have different axes, forces and displacement. The dynamic estimate depends on a model of the water surface. It warns against treating the static moment as the direction of rotation during swimming.

## Diving changes the calculation again

[Working divers monitored over a shift](https://pubmed.ncbi.nlm.nih.gov/1746069/) averaged 3.7 and 6.9 m depth in two unassisted groups. They made 113–138 dives per day and spent 52–63 minutes submerged out of 170–200 minutes in the water. Surface time includes resting. Assisted descents were a different task. I borrowed only the two depths for the following calculation.

Let B be net upward force, D and U the magnitudes of drag on descent and ascent, and L the submerged weight of a catch brought back. At each depth positive propulsive force summed over the two legs is

    max(0, D + B) + max(0, U + L − B).

If both legs require propulsion throughout, any added support that preserves this condition cancels exactly in the round trip. If a leg becomes passive, there is no propulsion left to save there. [Lean](Trim.lean) checks that a support increase of s changes this sum by at most s in either direction. Integrating gives a bound of s times depth for a constant shift.

The [simulation](transit.py) decreases gas volume with absolute pressure following [Boyle's law](https://pmc.ncbi.nlm.nih.gov/articles/PMC8176094/). It integrates positive force analytically between zero crossings and compares with numerical quadrature. With the 2.26 N shift the round-trip changes in positive work are as follows.

| Depth | Cheaper | Unchanged | Costlier | Range in joules |
|---|---:|---:|---:|---:|
| 3.7 m | 283 | 331 | 358 | −8.36 to +8.36 |
| 6.9 m | 411 | 219 | 342 | −15.59 to +15.59 |

Each row crosses 3–6 litres of gas in 1 litre steps, net surface support from −10 to +30 N in 5 N steps, independent descent and ascent drags of 5, 10 or 20 N and catches of 0, 5 or 15 N. Initial net support includes gas, so varying gas at the same net support implies different nongas contributions. Counts describe chosen scenarios. The [output](transit.txt) includes two more support shifts and separate legs.

This model prescribes speed and omits active braking costs, bottom work, changes in posture, drag from the catch, differences in muscle efficiency and the value of saving oxygen late in a dive. Its mechanical joules cannot be added to the metabolic costs of the pool experiment. It estimates no fitness effect.

## Historical implication

For the [division of labour model](ROLES.md), I would vary the sign of the aquatic contribution by task and body region. Losing dense material in the legs may improve surface alignment in some postures. A light forehead need not share that advantage. Compare surface travellers, bottom gatherers, people hauling catches and crews who usually stay in boats. The most informative experiment would hold net flotation constant while changing the placement of mass, then change flotation at fixed moment and measure full strokes.

## Reproduce

From this directory with curl, uv and Lean installed. The [paired analysis](trim.txt) can be replayed from the source PDF in memory. Its hash is pinned. No source tables or personal records are distributed here.

```sh
uv run --python 3.13 --with numpy==2.6.0 --with pymupdf==1.28.2 python trim.py > trim.tmp && diff -u trim.txt trim.tmp
uv run --python 3.13 --with numpy==2.6.0 python transit.py > transit.tmp && diff -u transit.txt transit.tmp
lean +leanprover/lean4:v4.36.0 Trim.lean
```
