# Which ways of wearing a shell become visible?

> **Working source audit · open for review.** AI-assisted reanalysis of an experimental reference collection. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Shell%20wear). Repeated, blinded scoring of wear at the hinge would be especially useful.

**A shell hung loosely on flax left no detectable string trace in the binding experiment.** The other nine, tied or grouped, showed contact. A shift in how people fastened ornaments could therefore change the visible record even if people already knew how to make string. There was only one loose example. It cannot tell us how often loose suspension goes undetected.

At [Qafzeh](QAFZEH.md), about 45–50 km from the estimated ancient shore, five well-preserved marine shells across three layers bear marks consistent with fibre suspension. Four also show apparent shell contact and colouring. The [wear study](https://doi.org/10.1371/journal.pone.0234924) discusses dates near 92 or 120 thousand years ago. A beach visit, the passing of a finished ornament between households and inland assembly from loose valves could all produce this combination. Knowing how to attach an object may have mattered for whether its use survived for us to see.

## Two experiments answer different questions

The [supplement, sections III.2–III.4](https://doi.org/10.1371/journal.pone.0234924.s001) describes the ten-shell binding trial separately from a controlled abrasion experiment. The latter used 13 shells for 13 contact treatments. Each treatment lasted 15 minutes on a broad exterior surface. For flax the experimenter moved the thread across a stationary shell. In the other treatments the shell moved over the substrate.

We joined the abrasion tables by experimental shell number and compared 19 categorical descriptions. **Sand on limestone matched flax in five of six line features and one of thirteen other features.** The line difference concerns width and depth. Wood matched flax in only three line features but six other fields. If each line feature receives more than 2.5 times the weight of each other feature, sand on limestone overtakes wood in this comparison.

![Flax and sand on limestone share five of six line descriptors, no surface or pit descriptors, and one of seven polish descriptors.](shellwear.png)

These matches concern recorded categories. The tables do not score orientation relative to the hinge or the position of a thread passing through a hole. The archaeological inference uses both. Sand rubbed on the outside of a shell is a poor control for the geometry of suspension. The overlap shows why a list of scratch characteristics alone would be insufficient.

## Is there information about the contacting material?

We asked whether the remaining experiments could predict each omitted treatment's broad hardness group from the authors' descriptions. We use the closest shell by number of unequal fields, splitting credit evenly across ties. The study assigned five treatments to soft, four to medium and four to hard. The exercise tests broad grouping. With one example per treatment we cannot estimate how reliably a new flax specimen would be recognised.

| Comparison | Correct out of 13 with ties split | Related treatments also withheld |
|---|---:|---:|
| Line features alone | 5.92 | 5.08 |
| Polish alone | 4.02 | 3.93 |
| All 19 fields equally weighted | 6.67 | 5.50 |
| Count absence of all six line features once | 7.00 | 6.00 |
| Give each of the four tables equal weight | 9.00 | 8.00 |

For the last column we withhold all sand and limestone treatments together, both leather treatments together and both clay treatments together. Each remaining treatment stands alone. The code counts exact cell matches after trimming outer whitespace. Compound descriptions are distinct categories. Repeated absence codes can make two treatments look highly similar.

For comparison we reassigned the three hardness labels in all 90,090 ways preserving group sizes. With equal field weights, 8.07% of assignments score at least as well as observed. With equal table weights, 1.59% do. Taking the best score across nine ways of weighting or omitting fields and both withholding rules, 3,964 assignments (4.40%) reach nine or more. This is a descriptive benchmark. The materials were deliberately chosen, related treatments share properties and scoring was already complete. The permutations cannot establish diagnostic accuracy on excavated material.

## What would change the reconstruction?

The strongest next comparison would hold shell size, opening, motion and duration constant across loose suspension, tight suspension, clothing attachment and abrasion with sediment near the hole. Observers unaware of treatment could record when and where traces first appear. That would address whether the transition from unmarked to marked shells reflects a change in attachment practice, duration of use or technology.

For now I would include portable display and coast–interior contact in the reconstruction. A strand could carry information about a household far beyond a beach. Identifying which community made the string, or whether access to the shore depended on exchange, needs independent evidence.

## Reproduce

Run `sh replay_shellwear.sh` here with curl, uv and Lean via elan. The [script](replay_shellwear.sh) fetches the supplement into temporary storage. [Python](shellwear.py) checks its hash, reads Tables S3–S7 and regenerates the [results](shellwear.txt) and chart. [Tests](test_shellwear.py) check all label allocations, tie handling and the two feature contrasts. [Lean](ShellWear.lean) checks the ranking threshold and the absence of an upper bound on invisible use if its frequency is unrestricted.
