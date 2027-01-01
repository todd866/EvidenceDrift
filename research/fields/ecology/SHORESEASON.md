# How many trips could lie behind a season of shellfish?

> **Working reanalysis · open for review.** AI-assisted enumeration from [Loftus and colleagues](https://doi.org/10.1016/j.jhevol.2018.12.009). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20harvest%20trips). The key missing information is which specimens came from the same collection event.

[A calibration check](SHELLCLOCK.md) shows how the modern autumn specimens classified as winter affect the interpretation of four-season coverage.

A crew could bring back a large basket once. A household collecting a few snails each time it passed the rocks might leave an equally large deposit. **At Klasies River, eight of twelve sampled snails in one context were assigned to spring. Spring could account for as little as one fifth of the trips represented by those specimens.**

That lower limit needs all eight spring specimens to come from one trip and the other four from separate trips. If no trip supplied more than three sampled snails, the minimum rises to three sevenths. The limit concerns the number surviving and sampled from a trip. It tells us nothing directly about basket size.

## Klasies around the interval of interest

I used the quarterly assignments from the [accepted manuscript, Table 3](https://nora.nerc.ac.uk/id/eprint/522049/1/Loftus_etal_postreview.pdf#page=15). Each sampled *Turbo sarmaticus* operculum represents one snail. I assume live harvest, one season per trip and no trip split across archaeological layers. Only trips contributing at least one sampled specimen enter the denominator.

| Context and approximate age | Spring specimens | Spring share of represented trips, at most three specimens per trip | No cap |
|---|---:|---:|---:|
| MSA I, 115–120 ka | 1/6 | 17–25% | 17–25% |
| MSA II lower, 90–95 ka | 3/12 | 10–43% | 10–50% |
| MSA II upper, 80–85 ka | 8/12 | 43–73% | 20–73% |

Every context still requires at least one represented trip in each season under these assumptions. They bracket different times, with no direct snapshot at 100 ka. The ratios leave open whether the same people stayed, specialised crews returned, or unrelated households made separate visits. Even a perfectly dated harvest would not locate the homes of those who ate it.

## A stronger contrast at Pinnacle Point 5–6

At this later site, compare LBSR and ALBS with SADBS and OBS1, roughly 89–66 ka. The [earlier audit](SEASONS.md) found a change from eight autumn and zero winter specimens among eleven earlier shells to three autumn and nine winter among 22 later ones.

**Keeping Table 3 as printed, no grouping of shells into same-layer, same-season trips can remove either direction.** Autumn’s earlier excess is at least 6.7 percentage points. Winter’s later excess is at least 13.3 points. Each of the two early layers requires an autumn trip. Pooling layers before counting trips would lose this information.

This conclusion depends on the records. [Table 2](https://nora.nerc.ac.uk/id/eprint/522049/1/Loftus_etal_postreview.pdf#page=14) gives ALBS seven and SADBS fifteen specimens, compared with five and seventeen in Table 3. As a sensitivity check, reassign two from SADBS to ALBS while holding season fixed. The following are sharp lower bounds across all ten possible allocations. Negative values permit a reversal.

| Maximum sampled per trip | Earlier autumn excess | Later winter excess |
|---|---:|---:|
| 1 | +46.5 points | +19.6 points |
| 2 | +19.4 | +1.3 |
| 3 | +17.2 | −3.5 |
| 4 | −1.4 | −9.8 |
| 5 | −4.8 | −15.2 |

The two minima need not occur in the same history. **Four can reverse either comparison separately. Five is the first cap that allows both to reverse together.** With at most four, the two early layers require at least two autumn trips and can have at most two winter trips. At least five winter specimens remain in SADBS and two in OBS1, requiring at least three winter trips against at most three autumn trips. This ordering rules out a simultaneous reversal.

At five, move two winter specimens. One possible earlier calendar has two spring, one summer, two autumn and two winter trips. A later one has two, two, three and two. Autumn then rises from 2/7 to 3/9 while winter falls from 2/7 to 2/9. This construction establishes possibility only. The table discrepancy could have another cause.

## What survives the journey to the cave?

I would retain a history of repeated use across seasons at Klasies and give the printed Pinnacle Point shift weight as evidence for changing harvest schedules. A change in the size of loads reaching a cave, in [processing before transport](LIDS.md) or in [travel distance](CAPEWALK.md) could also alter what enters the sample. The evidence for a particular division of labour remains weak. Repeated short-lived surfaces with several food species and associated tools would help separate a seasonal task from the movements of whole households.

## Reproduce

Run `sh replay_shoreseason.sh` here with curl, uv and Lean 4.36.0. The [replay](replay_shoreseason.sh) uses the [existing hash checks](seasons.py) on two archives of one manuscript. The [authors’ dataset](https://doi.org/10.17632/b9mr2chsgs.1) is listed, but I could not retrieve the workbook to reconcile the tables. No shell-level records are inferred.

For a cell with n specimens and cap k, every trip count from ceiling(n/k) to n is attainable. Minimise a season’s share by using its smallest counts and all other seasons’ largest counts. The [code](shoreseason.py) also enumerates joint reversals and allows up to two single-specimen quarter shifts to adjacent seasons. Those shifts are stress tests without estimated error rates. Even one shift can remove either printed direction under unrestricted clustering. [Output](shoreseason.txt) · [tests](test_shoreseason.py) · [Lean](ShoreSeason.lean). Lean checks the joint ordering argument given the trip inequalities and the five-specimen example’s fractions.
