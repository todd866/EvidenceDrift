# When does it pay to watch a rival's hands?

> **Working model · open for review.** AI-assisted reanalysis of [Kaufhold and colleagues](https://www.nature.com/articles/s41598-024-68159-3). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Rope%20activity%20and%20access). The most valuable observations would be the rival's line of sight, the order of touches and the time left to act.

[A competition experiment](HEARDFOOD.md) asks whether chimpanzees reached less for food when a rival could hear where it was placed.

Imagine that food is on its way to a place where you can compete for it. A rival can redirect it out of reach. You can see activity around the apparatus but cannot tell which rope the rival handled. Should you abandon the attempt?

**The answer can change with the rival's starting position and your cost of getting it wrong.** In this model, with the control close to the rival, reacting to activity saves at least 44 mistakes in 120 opportunities when both mistakes cost the same. With the control far away, the same response could cost 16 extra mistakes or save three in 119. A rival could give you useful information even while trying to keep the food.

## What counts as a cue?

The experiment involved ten sanctuary chimpanzees operating a seesaw. I restrict attention to trials starting with a route accessible to both animals. See the [earlier reconstruction](FOODROUTE.md) for all four conditions. In the far condition the animal had to pass the food release to reach the effective control.

Define a coarse cue as **either a change in the route by release or a recorded touch or pull of the ineffective seesaw rope**, counting a trial once. The food release rope itself is excluded. This is a proxy constructed from coded outcomes. Every diversion therefore triggers the proxy by construction. A real observer might miss the act, see other movements, or learn too late. The paper does not measure observer responses. If the destination is already visible in time to act, a rope cue may add nothing.

The article's Results give 68 trials with ineffective contact across all conditions. Of these, 32 started with shared access and 36 with exclusive access. Only one of the 68 started near the effective control. That puts either zero or one ineffective contact in the initially shared near cell and 32 or 31 in its far counterpart. A contact can occur on a trial with a successful diversion. The overlap is missing.

| Initially shared | Diversions | Cue without diversion | Diversions among cued trials |
|---|---:|---:|---:|
| Near | 45 | 0–1 | 97.8–100% |
| Far, supplement counts | 16 | 15–32 | 33.3–51.6% |
| Far, alternative count | 17 | 14–32 | 34.7–54.8% |

For each cell with n trials, d diversions and i ineffective contacts, the overlap can range from max(0, d+i−n) to min(d,i). I enumerate those integers while sharing the one near contact across the two initial routes. With 16 far diversions there are 51 aggregate allocations, with 17 there are 54. The bounds use only the stated margins. They are neither sampling intervals nor estimates of what an animal learned.

## The economics of receiving information

Charge one unit for abandoning a real opportunity and c units for pursuing food already diverted. A constant decision loses at best the smaller of d × c and n−d. A rule of pursuing unless cued loses one unit per false alarm if every diversion is detected. Any difference is the budget available to pay for attention. These are hypothetical opportunity costs. Competition does not guarantee a reward.

* With equal costs the near rule saves 44–45 units. Even missing 43 of the 45 real diversions while keeping the worst false alarm leaves one unit before observation costs.
* In the far condition, **a wasted pursuit must cost more than twice a missed chance** for the rule to beat both constant choices under every allowed overlap and both diversion counts. The worst case has 16 diversions and 32 false alarms. At exactly twice the cost the rule can tie. At four times it saves at least 32 units.
* Pooling positions gives a tempting 29–48 fewer errors at equal cost. An observer who knows the starting position can instead follow the cue near and always pursue far, guaranteeing at least 44 fewer errors across the two settings. Choosing the best rule after seeing each unknown overlap would give an optimistic bound.

The model assumes costless discrimination of the start, access to the cue before committing, and no response by the actor to being watched. If observation is costly, danger rises when the rival sees you looking, or a contested reward is usually lost anyway, the same movements can have a different value. A coastal analogy is watching who takes a boat before deciding whether to walk to a landing. The economics could favour attention to a departure before anyone benefits from announcing it. This experiment supplies no chronology for human communication.

## Why keep two counts?

The [supplement, table S1](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-024-68159-3/MediaObjects/41598_2024_68159_MOESM1_ESM.docx) sums to 16 far diversions. The [archived plotting script](https://doi.org/10.5281/zenodo.8384750) enters four bar heights directly. Averaging the two relevant heights for each margin reproduces **all four** printed percentages after rounding, including the previously puzzling 28.4% near.

Searching denominators 119, 119.5 and 120 to within 0.00001 of each nonzero height gives unique matches of 45/119.5 and 17/119.5 for shared starts and 23/120 for exclusive starts. The half represents a possible equal split of 239 trials for plotting. It cannot be an observed cell size. The script does not derive these heights from the trials. This reconciliation of the plot and text leaves the actual count unresolved. I retain the earlier assumption of 120 near and 119 far shared starts. The [trial file](https://doi.org/10.5061/dryad.5tb2rbp9w) could also settle the overlap.

Run `sh replay_ropewatch.sh` in this directory with curl, uv and elan. It retrieves the pinned supplement and R Markdown as data, uses [the S1 reader](foodroute.py), and compares the [calculation](ropewatch.py) with the [report](ropewatch.txt). Contact margins are transcribed from Results above. [Tests](test_ropewatch.py) enumerate small event sets and decision policies. [Lean](RopeWatch.lean) checks conditional inequalities including the exact cost threshold. The optional argument is an absolute folder with files named `seesaw.docx` and `code`.
