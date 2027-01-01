# Who swims and who gets hit?

[What changes when protection and aquatic performance can be inherited separately?](TIDEORDER.md)

[When public contests still pay after weapons change](CONTESTS.md)

> **Working note · open for review.** AI-assisted simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Role%20allocation%20model). All parameters are illustrative.

[Swimming costs by body region and diving task](TRIM.md)

Imagine ten households using a landing. Nine rely on people from the tenth to keep boats and catches secure. The guards face most of the blows. Now ask whether the same families also spend the most time in the water. In a simple selection model, changing that division of labour can change the direction of selection in the population even with **the same mean impact hazard and the same mean cost of carrying extra bone**.

[Historical dispute ratings](DISPUTES.md) motivated the question. They explicitly omit institutional force from one outcome. They supply none of the numerical parameters here. The [jaw calculation](KLASIES.md) also leaves the fitness value of protection unknown.

## Two histories with the same totals

Start a hypothetical inherited variant at frequency 0.5 in both roles. Role A represents ten percent of the population. Both roles have a background hazard of 0.01. A further hazard averaging 0.03 is distributed so A bears 90% of the total increment. Its per-person hazard becomes 0.28 and B's becomes 0.01333. At full expression, protection offsets 30% of hazard and carries an average log fitness cost of 0.01. Assume separate mating pools for this first comparison and fixed role sizes.

| Role A share of total cost | Population frequency after 200 generations |
|---|---:|
| 0%, with B bearing all the cost | 0.396 |
| 10%, equal per person | 0.419 |
| 50% | 0.512 |
| 90% | 0.550 |

At equal per-person cost the variant reaches 0.999 in A but only 0.354 in B. Even fixation in a small role cannot offset a large decline elsewhere. At 50% of cost, B still experiences selection against the variant. The decline in B has simply slowed enough for the gains in A to outweigh it at this time point. At 90% of cost both roles favour the variant. [Lean](Roles.lean) checks the minority bound and B's signs, conditional on those inputs.

Water work could generate part of such a cost if lower mass improves surface support. A submerged worker may value negative buoyancy. Land travel, growth and chewing can also affect the balance. No assumption here links the volume of a brow to whole-body flotation. The unit of inheritance is an abstract variant with a stipulated tradeoff. Real bone traits have many genetic and developmental inputs.

**Timing can reverse the inference even with no institutional change.** With A bearing half the cost and separate pools, population frequency peaks at 0.518 in generation 119, falls below its starting value in generation 283 and reaches 0.464 by generation 500. The early rise in A slows near fixation while B continues declining. Two archaeological samples taken at different times could suggest opposed trends under one constant regime. This is a trajectory of the model, with no dates assigned to actual populations.

## What breaks the reversal?

Allow a fraction of each role's next gene pool to come from a shared pool. At 5% mixing and equal contributions per person to that pool, the 0%, 10%, 50% and 90% cost scenarios end at 0.524, 0.530, 0.547 and 0.550. When contribution depends on reproductive output, the same scenarios end at 0.495, 0.504, 0.532 and 0.554. If crews rotate and families intermarry freely, it is hard to sustain the first contrast. Job titles alone tell us very little about mating or recruitment.

I also compared spreading the additional hazard evenly against concentrating 90% in A while holding cost uniform. The grid crosses role fractions 5%, 10% and 25%, background hazards 0.005, 0.01 and 0.02, extra hazards 0.01, 0.03 and 0.06, protection fractions 15%, 30% and 45%, and costs 0.005, 0.01 and 0.02. These include extreme scenarios. At each mixing and contribution setting there are 243 comparisons.

* With separate pools, concentration takes the final frequency from above the starting value to below it in 8 comparisons after 20 generations, 42 after 100 and 60 after 200.
* With full mixing and fixed proportional contributions there are zero such reversals at all three times. With full mixing and contributions proportional to output there are 22 at 200 generations.
* None of the grid comparisons crosses in the opposite direction. These counts describe the chosen grid. They are sensitive to starting frequency, parameter ranges and how long the institutions last.

## How to check it

The model assumes random mating within each role after gene pool mixing, discrete generations and no drift or mutation. With zero, one or two copies the expressed fraction x is 0, 0.5 or 1. Expected contribution is exp(−h + x(hb − c)), with hazard h, fractional protection b and cost c. Each role's next frequency before mixing is its output-weighted mean x. The shared pool weights these frequencies by either role sizes or role sizes times mean output. Role sizes are reset each generation.

In a uniform population the odds multiply by exp((hb − c)/2) per generation. The [script](roles.py) checks this formula against every uniform-hazard run, along with neutral selection, reversed labels and agreement of the two contribution rules without mixing. [Full output](roles.txt) includes the two role frequencies for selected scenarios. The contrast is generated by unequal exposures, reproductive weighting and persistence of roles. The simulation cannot establish whether these arrangements existed on any particular ancient shore.

```sh
uv run --python 3.13 --with numpy==2.6.0 python roles.py > roles.tmp && diff -u roles.txt roles.tmp
lean +leanprover/lean4:v4.36.0 Roles.lean
```
