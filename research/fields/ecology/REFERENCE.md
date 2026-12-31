# What does a stone point lose when the shaft disappears?

[What would the hunters leave if the wood disappeared?](WOODLAND.md)

> **Working reconstruction · open for review.** AI-assisted comparison of two museum supplements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Spear%20reference%20sample). These are wooden spears. Their dimensions cannot calibrate a stone point directly.

Imagine returning to a coastal shelter with a damaged hunting implement. The shaft could be kept, replaced or abandoned outside. A stone tip can enter the hearth debris while almost everything about the implement's balance and the skills needed to use it disappears.

**In a museum comparison, balance separates the assigned uses better than the thickness near the point.** Even recovering the position of the widest part of a wooden shaft leaves some uncertainty about its balance. The loss is selective. A measurement that survives especially well could tell us relatively little about how people hunted.

## What do we know about use?

I joined [the original museum study, supplementary Table S3](https://doi.org/10.1007/s10816-023-09635-4) to the diameter and balance sheets of [the subsequent geometry study](https://doi.org/10.1007/s41982-024-00206-x). The papers recognise the small samples, possible multiple uses and limitations of museum attributions. This is one overlapping collection.

Of 58 wooden spears, 14 were classed as thrown, three as thrust and 41 have no assigned use. These assignments draw on catalogues, comparative descriptions and, in one thrusting case, the shape of the rear of the shaft. There is no record here of 17 observed hunts. Eight throwing labels come from Tasmania. **None of the 42 throwing–thrusting pairs shares a recorded location in Table S3.** Geography, collecting practice and attributed use are entangled.

## What survived the comparison?

Take one spear from each labelled group. How often is the one classed as thrown thinner near the tip, or how often does its widest point or balance lie farther forward? Count ties as half. These comparisons reuse objects. They measure ordering within this collection, with no training or prediction on a new population.

| Comparison | Thrown / thrust | Thinner 5 cm from tip | Thinner 20 cm from tip | Widest point farther forward | Balance farther forward |
|---|---:|---:|---:|---:|---:|
| All assigned | 14 / 3 | 37% | 26% | 86% | 93% |
| Omit Tasmania | 6 / 3 | 60% | 33% | 67% | 83% |
| Also omit shape-based label | 6 / 2 | 55% | 38% | 67% | 75% |
| Only museum with both labels | 4 / 1 | 38% | 0% | 50% | 50% |

One throwing-labelled spear lacks the 5 cm measurement. Diameter and circular cross-sectional area give the same rankings. The 5 cm ordering changes direction when the Tasmanian group is omitted. At 20 cm a tendency toward thicker throwing examples persists. A general rule that throwing weapons should have finer tips would miss much of this variation. The single-museum result depends on one thrusting example.

The balance result is stronger but vulnerable to missing labels. As a stress test, add some of the 41 unlabelled rows and deliberately allocate them to weaken the ordering. For each split of the added rows, putting the most rearward balances in the throwing group and the most forward in the thrusting group minimises the score. Swapping in a more extreme value can only lose comparisons or leave them tied. With 13 additions the minimum is 73/144. With 14, one allocation reaches 37/75. For the widest point seven additions suffice. These are mathematical limits under binary labels, with no claim that the assigned uses are plausible.

## How far does the widest point get us?

Use all 58 objects here, since both positions were measured even when use was unknown. Positions run from the front toward the back as a percentage of length. Treat balance strictly past halfway as rearward, following the distinction discussed in the original paper. I tried a simple reconstruction rule. Predict rearward balance when the widest part lies past a chosen cutoff.

* A halfway cutoff misses eight of the 16 rearward balances and incorrectly includes four others.
* Even choosing the cutoff after seeing every object leaves **at least eight mistakes among 58**. A cutoff of 45% attains eight. Pair the eight lowest width positions among rear-balanced objects with the eight highest among the rest. In every pair the rear-balanced object reaches maximum width first. No cutoff in this direction gets both right.
* Exclude measured balances within two percentage points of halfway and the 45% cutoff separates all 33 remaining cases. That sensitivity check removes 25 objects. It suggests that far from the boundary, shaft form can still be informative.

This cutoff exercise is mine. The [Lean argument](Reference.lean) checks the eight crossed pairs. The [tests](test_reference.py) verify that they occur in the workbook. Even knowing balance perfectly would leave questions about actual use, including whether the same implement served more than one purpose.

## A coastal history with missing equipment

At [Klasies River](QUADRATES.md), 35 measurable stone points leave a broad choice of hunting histories. The wooden comparison gives a reason to take both distance and close approaches seriously even if only one kind of stone tip is present. It gives no estimate of their shares. A coastal family could preserve a technique through apprenticeship while replacing the organic parts of its equipment repeatedly. A second family could adopt a similar stone form for a different use.

That distinction matters for reconstructing physical competition. The equipment used to pursue game, the weapons available during a raid and the rules of [public contests](../face/CONTESTS.md) could change on different timescales. A stone point cannot date the end of competition involving blows to the face. The strongest comparison would follow evidence of attachment, wear and impact on the very same archaeological pieces.

## Replay

Run `sh replay_reference.sh` here with curl, uv and Lean 4.36.0 via elan. The [runner](replay_reference.sh) fetches the [attributions](https://static-content.springer.com/esm/art%3A10.1007%2Fs10816-023-09635-4/MediaObjects/10816_2023_9635_MOESM1_ESM.docx) and [measurements](https://static-content.springer.com/esm/art%3A10.1007%2Fs41982-024-00206-x/MediaObjects/41982_2024_206_MOESM1_ESM.xlsx). The [script](reference.py) verifies both hashes, links only the 17 assigned rows by museum identifier and uses the other 41 shaft rows without joining IDs. [Aggregate output](reference.txt) includes the 10 and 15 cm comparisons.
