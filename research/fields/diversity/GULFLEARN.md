# Who changes their plans when a market fails?

> **Working model · open for review.** All rates below come from a constructed example.

A landing could serve communities whose fishing, hunting, transport and gathering schedules differ. Suppose its hosts can tell everyone whether the entire exchange went ahead. Can that information alone help people establish a regular meeting? Who would agree to keep changing plans?

In a constructed example, everyone benefits from taking turns adjusting. Delegating all the changes to two groups can actually produce more meetings, yet leave both groups worse off. This gives a reason to consider compensation or rotation when reconstructing the political economy of a meeting place.

![Reachability and meeting frequency by group allowed to adjust](gulflearn.png)

## A convention without a prescribed target

Keep the [four calendars](GULFPHASE.md). Each cycle has eleven slots. At slot t group i is available if (offset + speed × t) modulo 11 falls below its window width. A through D have speeds (1,4,2,3) and widths (1,2,3,4). A opens once. Independent uniform offsets give 264 successful cycles in 14,641 possibilities.

After a joint opening everyone keeps their offsets. Otherwise one randomly selected eligible group changes its offset by one step in a random direction. A disruption independently redraws all offsets uniformly after the decision with probability 0.02 per cycle. The adjustment cost is already paid. The model assumes common slots, an agreed way to select the mover and reliable reporting even after failure. The success bit supplies the only feedback. Participants need no map of the other windows.

| Who adjusts | Starting arrangements that can succeed before any reset given unlimited time | Long-run cycles with an opening | Maximum cost per change for an adjusting group to break even |
|---|---:|---:|---:|
| A | 19.83% | 14.42% | 0.037 |
| A and B | 100% | 28.46% | 0.186 |
| A and C | 54.55% | 21.47% | 0.125 |
| A, B and C | 100% | 28.76% | 0.284 |
| All four | 100% | 27.55% | 0.355 |

The middle percentage assumes recurrent resets. The first assumes none. With all four adjusting, stopping exploration as soon as A and B overlap produces only 8.25% joint openings. Stopping at A, B and C gives 18.50%. These narrower reports also save adjustments. The model values only four-way exchange. Bilateral deals with their own returns could change the choice.

Each meeting pays one unit split equally. Against keeping independent offsets forever between resets, each mover's expected gain per cycle is (p − 264/14641)/4 − cost × (1 − p)/k, where p is the joint opening rate and k the number eligible to move. At cost 0.25 both A and B lose under the two-mover rule. All four gain under rotation among all four. This compares expected payoffs under agreed rules. It leaves enforcement and bargaining open.

## Why some arrangements fail forever

With two fixed groups of speeds v,w and offsets x,y, the value w·x − v·y modulo 11 stays constant across slots. Each nonzero speed visits all eleven phases, so the pair visits every point with that value. Count how many distinct values occur inside the two open windows. Each value covers eleven initial pairs. The movable groups can eventually match any open slot because single steps connect all their offsets. In a finite connected set the random walk hits any nonempty target almost surely.

For fixed C,D every value works. For fixed B,D only six work. Across all 100 ordered nonzero speed pairs, widths 3,4 cover every value in 20 cases and widths 2,4 never do. Even with all groups adjusting, making speeds identical gives 20.74% openings at the same reset rate. The chosen diverse speeds have an advantage here. No optimum was sought.

## What survives succession?

The relation A + B − C − D modulo 11 is constant within a cycle since the two speed sums agree. Copying its most productive value, 9, while otherwise drawing uniformly gives **6 successful schedules out of 121** in the frame where A opens. Of the 11³ possible triples of remaining phases, 121 satisfy that relation and only six also fit the windows. Copying all three relative phases of a successful meeting guarantees success if speeds and windows persist. Everyone can shift together in time.

Thus a portable collective rule can improve the odds while leaving a substantial job for local organisers. The search process recovers some workable schedule after disruption given enough freedom and time. It can forget the old relation entirely. This is feedback with memory and random exploration. Spontaneous recovery of a particular inherited relation in the [spring model](https://github.com/todd866/workshop/blob/bcbe4f47ce39b5a9291aa03b385054b29b44d186/checks/shared-clocks/CLOCK_RAY_IMPRINT.md) remains open. Learning can also change the statistics of smaller subsets.

## Reproduction and limits

Run `sh replay_gulflearn.sh` here with uv and elan. [Python](gulflearn.py) propagates the probability of first entering a holding state at step k, weighting successful arrivals by (1 − reset probability) raised to k. The remaining discounted active mass bounds the omitted contribution below 1e−10. [Tests](test_gulflearn.py) compare direct stationary iteration and check payoffs. [Lean](GulfLearn.lean) checks both fixed-pair counts and the conditional count for copying 9 by finite enumeration. [Report](gulflearn.txt) includes four reset rates and alternative speeds.

The model assumes complementary roles and assigns no dates, peoples or observed rates. A dispersed network could relay the same information. To argue for a particular hub one would need evidence that it provided a distinctive service, such as coordinating arrivals across routes or settling obligations when a delivery failed. Geography alone cannot identify that service.

A much later comparison suggests a way to relax the same-slot assumption. At [Kanesh](https://www.metmuseum.org/art/collection/search/325842), merchants used correspondence and recorded loans and disputes across a network linked to Ashur. Credit lets one side deliver long before the other. A working institution might actually reduce the need for simultaneous presence. These Bronze Age archives illustrate the distinction and cannot date its origins.

[Can more exchange mean fewer gatherings?](GULFSTORE.md) tests delayed delivery, host failure and time averaging, with a separate reanalysis of the Qesem storage experiment.
