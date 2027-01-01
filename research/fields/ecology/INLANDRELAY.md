# Who keeps a coastal skill alive after the last visit?

> **Working simulation · open for review.** AI-assisted reconstruction with invented teaching rules and a mapped coastline. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Inland%20teaching). No ancient transmission rate is estimated.

Imagine cordage used at a coastal landing. A visitor learns to splice it and brings the technique home. Inland relatives find other uses for the splice. Much later, three valleys share the practice. Did all three have contact with the shore?

**In this model a single coastal district can leave a widespread inland tradition. Whether that happens depends on how people share the work of teaching.** Even with identical average teaching effort in every direction, the arrangement that most often sustains three practising communities changes with the travel history of the original teachers.

The [earlier calculation](SHORECHAIN.md) counted places ever reached directly. At the end of eleven observations, a coast moving one district at a time had reached at least three groups in 82% of histories. Allow each group a 75% chance to retain the skill per interval, without further inland teaching, and only 14% still practise in three places at the last visit. Four intervals later the proportion is 0.57%. These figures describe the inland network regardless of shore preservation.

## Equal average teaching, different histories

Each active inland group can teach at home or in the adjacent districts. Compare two ways to organise the next round.

* **One guaranteed transfer.** The group passes on the skill once, at home half the time, east a quarter and west a quarter.
* **Independent opportunities.** The same three probabilities apply independently. A group can teach all three or miss all three.

Both deliver one successful transfer on average per active group before counting duplicate destinations. With independent opportunities a lone group has a 9/32 chance of leaving no successor and a 1/32 chance of reaching three places in one round away from a boundary. With a guaranteed transfer at least one group always remains once the skill arrives. But a single group can never expand on its own. Two senders may also teach the same recipient.

Here is the chance that **at least three inland groups still practise four intervals after shore teaching ends**, without first selecting histories by how much archaeology survives.

| Coastal work itinerary | Guaranteed | Independent |
|---|---:|---:|
| Same district | 12.8% | **17.2%** |
| Step to a neighbour | **29.5%** | 21.2% |
| Redraw across the region | **89.1%** | 33.9% |

The fixed source can seed new inland groups indirectly during repeated visits as earlier recipients pass the skill onwards. When too few are active at the last visit, only the independent rule allows later expansion. The mobile source often leaves multiple active groups already. Reliability then helps preserve their number. The guaranteed rule also gives a higher chance of **any** survival in all three itineraries. The reversal concerns the breadth of continued practice.

## Which histories leave the entire sampled shore underwater?

I used the [southern Cape terrain and sea levels](SHELFAREA.md) from 105,000 to 95,000 years ago. One shore workplace per snapshot is chosen within a kilometre of the reconstructed sea. Every district has one inland group. That group has a 50% chance of receiving the practice directly whenever its district is visited. The table gives the **joint** chance of at least three active inland groups after four further intervals **and** all eleven sampled coastal workplaces under today's ocean.

| Inland organisation | Fixed | Step | Redraw |
|---|---:|---:|---:|
| Guaranteed transfer | 3.94% | 6.43% | 14.42% |
| Independent opportunities | 5.94% | 5.30% | 5.44% |
| Independent with 75% home retention | 21.69% | 19.23% | 14.46% |
| Same retention, boundaries every four districts | 13.10% | 14.84% | 12.95% |

Boundaries redirect attempted crossings to home. They could represent restrictions on training outsiders or simply difficult travel. In the third row, an observer who already knew a tradition had survived widely inland might imagine a highly mobile source. The fixed source actually produces the joint event more often. It loses its shore record more readily. Among **all** histories in that row, wide inland survival alone rises from 60.8% for fixed to 89.6% for redraw.

That ordering is sensitive to water level. With the lower sea-level endpoints, the third row becomes 53.5%, 62.5% and 76.4%. With the higher endpoints it becomes 3.45%, 1.47% and 0.12%. The endpoint sequences are stress tests. These joint probabilities cannot tell us which itinerary was historically more common without prior weights and evidence for the teaching rules.

## What could have travelled?

I would give more weight to histories in which techniques useful in several habitats could survive a break in contact. The reconstruction fits a splice better than a specialised diving routine requiring repeated immersion. [BaYaka observations](https://www.nature.com/articles/s41598-019-47515-8) describe children practising skills after observation. [Agta research](https://pmc.ncbi.nlm.nih.gov/articles/PMC7048420/) mapped contacts and simulated innovation on the resulting networks. Neither supplies our rates. Teaching, continued use, family formation and inherited anatomy can have very different geography. Inland craft evidence alone cannot tell us how many swimmers moved or had descendants there.

## Reproduce and inspect

Run `sh research/fields/ecology/replay_inlandrelay.sh` with uv, curl, sha256sum and Lean via elan. The [runner](replay_inlandrelay.sh) verifies both terrain inputs. [Python](inlandrelay.py) pairs 200,000 histories across rules using the same random choices where applicable. It integrates submergence over eligible area for each itinerary. The paired simulation standard errors for the guaranteed minus independent joint contrasts are 0.05, 0.05 and 0.03 percentage points. Uncertainty about actual social processes is much larger.

Each interval represents a millennium of net transmission. The four additional intervals are hypothetical. Inland groups persist in fixed positions and can practise without further coastal resources. All inland transfers use the previous state simultaneously. Direct shore teaching follows that update and stops after the eleventh snapshot. Outward transfers at the two regional edges stay home. No recipient acquires extra proficiency from duplicate transfers.

In the [report](inlandrelay.txt), ever reproduces the earlier no-loss baseline, home retains locally, split guarantees one transfer, variable uses independent opportunities, extra raises home retention, closed adds boundaries and strong raises both neighbour probabilities to half. Level columns 0, 1 and 2 mean central, lower and upper. [Tests](test_inlandrelay.py) check all 64 single-sender coin combinations, boundary behaviour, collisions and persistence. Simulated no-loss results are checked against the earlier exact calculation. [Lean](InlandRelay.lean) checks the mean and the limit on expansion given the guaranteed-transfer accounting rule.
