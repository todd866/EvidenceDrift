# Did more people on the coast mean more teachers?

[The people who could come back](RETURN.md) · [Who gets to watch the pilot?](PILOTS.md)

[What if the place of assembly was somebody’s home?](GATHER.md)

> **Working reconstruction · open for review.** AI-assisted comparison of historical records, sensor study aggregates and a teaching model. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Camps%20and%20learning). Repeated contact with the same skilled partners is the key missing observation.

**I would put the ability to return to a teacher near the centre of the coastal hypothesis.** A learner could pick up a knot during a brief visit. Learning to repair a leaking hull or judge a crossing in changing weather could take repeated attempts with somebody who remembers what went wrong last time. A dependable landing could support that relationship even when most households travelled for much of the year.

Two comparisons change how I read the [high density of coastal populations](DENSITY.md). Mobile coastal groups in the historical sample had slightly smaller regular peak camps. In a separate study of actual contacts, the coastal group had more recorded partners within camp and about the same number outside. The strongest candidate for a coastal advantage here is continuity of local relationships. Neither dataset measures apprenticeship directly.

## How many people met one another?

A [four-week study of Agta adults in the Philippines](https://pmc.ncbi.nlm.nih.gov/articles/PMC7048420/) recorded proximity in seven forest camps and three coastal camps. I used the reported numbers of distinct pairs observed at least once. Each pair contributes two people to the sum of partner counts.

| Contact measure | Forest, 53 adults | Coast, 37 adults |
|---|---:|---:|
| Outside-camp pairs recorded / possible | 296 / 1,069 | 201 / 362 |
| Fraction of possible outside pairs | 27.7% | 55.5% |
| Mean distinct partners outside camp | 11.17 | 10.86 |
| Mean distinct partners inside camp | 6.83 | 13.89 |
| Mean distinct partners overall | 18.00 | 24.76 |

The coastal network connected twice the fraction of potential outside pairs. Yet its members had fewer potential partners in the study, so the average number actually observed outside differed by **less than a third of a person**. The entire advantage in total partners is accounted for by within-camp contacts. This is compatible with the study's finding that coastal connections were denser.

The network boundary matters. People outside the study, sensor coverage, the arrangement of camps and how long each encounter lasted could change the interpretation. The two networks differ in area and number of camps. Proximity cannot tell us whether someone demonstrated a skill. A [separate study of friendship and shared knowledge](https://doi.org/10.1038/s41562-016-0043) gives reason to care about which relationships were close. These observations cannot establish an effect of coastal residence.

## What size was the group that came together?

I divided the [339 Binford records](https://github.com/D-PLACE/dplace-dataset-binford/tree/62827a777dd87af4ee13b67447384ccf3ae73eef/cldf) by mobility and whether the recorded point lies within 25 km of a [modern shoreline](https://github.com/nvkelso/natural-earth-vector/tree/v5.1.2/geojson). The B011 field is a regular peak camp for mobile groups and a village for settled groups. The latter category includes people returning to a durable central place. A separate B012 field covers occasional regional gatherings.

| Setting | B011 reported / records | Median size among reports | Median allowing missing sizes | Records with specialisation |
|---|---:|---:|---:|---:|
| Mobile near shore | 36 / 46 | 35 | 31.75–35 | 3 / 46 |
| Mobile farther away | 166 / 190 | 40 | 37.5–45 | 10 / 190 |
| Settled near shore | 45 / 47 | 80 | 65–96 | 37 / 47 |
| Settled farther away | 50 / 56 | 68.5 | 65.5–79 | 30 / 56 |

For each group I used the median of available subcases. The bounds place every missing group below or above all observed values. They describe the recorded sample and do not account for entirely absent groups. For mobile camps the intervals stay separate even after letting each group take its smallest or largest reported subcase. They also stay separate at 50 km, but overlap at 10 and 100 km. The settled intervals overlap at 25 km. Only nine of the 47 settled near-shore groups have B012 data. Large periodic gatherings could easily escape this comparison.

## Where does the specialisation difference come from?

Of the 40 near-shore groups with specialised economic roles beyond age and gender, **37 were settled**. Among the 40 farther away, 30 were settled. The strong contrast between shores and interiors depends heavily on the kinds of communities in each place.

I split the records into four combinations of mobility and primary aquatic reliance. For each combination, multiply the difference in its prevalence between near and far by its average specialisation rate across the two sides. Sum to obtain the composition term. Reverse the roles of prevalence and rate for the within-category term. These add exactly before rounding.

| Weight | Overall near minus far | Different mix of communities | Differences within categories |
|---|---:|---:|---:|
| One vote per record | 26.75 points | 24.10 | 2.65 |
| Reported population | 45.33 points | 33.39 | 11.94 |

A reliable shore could itself encourage settlement or fishing. These categories may therefore capture how coastal life affected specialisation. The arithmetic cannot decide whether settlement enabled specialists or specialists helped sustain a settlement. One near-shore category contains only four records. Population weighting describes groups of different sizes across different dates and supplies no census of ancient people.

## Meeting someone once and seeing them again

In a thought experiment, a learner meets 34 other people at each of two gatherings. Each person independently has a 2% chance of being a willing expert, fixed across visits. If r partners return, there are 68 − r distinct chances to meet an expert and r chances to see the same expert twice.

| Returning partners | Meet an expert at least once | Meet the same expert twice |
|---|---:|---:|
| 0 | 75% | 0% |
| 17 | 64% | 29% |
| 34 | 50% | 50% |

With 79 partners per visit but only 17 returning, the first probability rises to 94% and the second stays at 29%. These assumed contacts and teaching probabilities illustrate a tradeoff. An occupation recorded in B034 gives neither the number of experts nor permission to learn. Stable ties could also preserve monopolies. A visitor with several willing hosts upriver might get more instruction than a resident excluded from a coastal craft.

Around 100,000 years ago I would therefore reconstruct routes with different kinds of stops. An occasional gathering could introduce a design. A place worth visiting again could sustain repair, teaching and obligations between families. A spring or river junction could serve those purposes as well as a shore. If rising seas erased a landing, the surviving camp where a traveller used the technique might tell us very little about the repeated meetings that made it possible.

## Reproduce

Run `sh replay_camps.sh` here with curl, uv and Lean installed. [Replay](replay_camps.sh) uses the [location checks](locations.py) to pin all three geographic inputs. The [code](camps.py) uses B009, B004, B006 and B034 for mobility, aquatic reliance, population and specialisation. It includes the published Agta pair totals as aggregate constants. [Output](camps.txt) includes B010, occasional gatherings, alternative distance bands, restriction to B005 Normal and exclusion of two northwestern regions. [Tests](test_camps.py) check missing-value bounds, weighting, contact probabilities and network counts. [Lean](Camps.lean) checks the contact reversal and the mobile median inequality given the stated inputs.
