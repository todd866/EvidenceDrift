# What if the place of assembly was somebody's home?

> **Working reconstruction · open for review.** AI-assisted comparison of historical records under alternative sampling rules. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Homes%20and%20assemblies).

A house can survive and still mislead us about a gathering. [U’mista describes the Kwakwaka’wakw bighouse](https://umistapotlatch.ca/enseignants-education/cours_1-lesson_1-eng) as a home for related families under a chief. People rearranged the interior for ceremonies. [First Nations Studies in British Columbia](https://media.openschool.bc.ca/osbcmedia/fns12/etext/BCFN12Text_Part1.pdf#page=34) describes the winter return to the houses, potlatches and preparations for the following season. A count of buildings reserved for communal use could miss the place where all three activities came together.

That happens even with a written record. In the [Binford comparison assembled by D-PLACE](https://github.com/D-PLACE/dplace-dataset-binford/tree/62827a777dd87af4ee13b67447384ccf3ae73eef/cldf), the Kwakwaka’wakw entry has B036 code 1, the category for no permanent community structures. The [field definition](https://github.com/D-PLACE/dplace-dataset-binford/blob/62827a777dd87af4ee13b67447384ccf3ae73eef/cldf/variables.csv) explicitly excludes homes serving several purposes. The same entry records material support for leadership. The apparent contradiction comes from asking the architecture field to answer a political question.

## What gets left out?

I returned to [339 historical forager records](CAMPS.md) and selected the 68 where aquatic resources were primary and people lived at or returned to a central settlement maintained beyond one year. This includes seasonal movement. I asked whether leaders were regularly freed from some or all of their subsistence duties, and separately whether the community had economic specialisation beyond age and gender. Neither tells us how many people assembled, how often, or whether anyone could compel attendance.

For the first comparison, take a mapped point within 25 km of the modern shore as near. Then imagine requiring evidence of a separate community facility such as a dance house or sweat lodge before a record enters the comparison.

| Which records count? | Leaders supported near | Leaders supported farther away | Specialisation near | Specialisation farther away |
|---|---:|---:|---:|---:|
| All 68 | 17/43 | 8/25 | 35/43 | 16/25 |
| Separate facility recorded | 6/20 | 5/13 | 14/20 | 10/13 |
| Remaining records | 11/23 | 3/12 | 21/23 | 6/12 |

**Requiring a separate facility removes 11 of the 17 near-shore cases with supported leaders.** The near-minus-far difference goes from +7.53 percentage points to −8.46. Specialisation goes from +17.40 to −6.92 points. The two outcomes come from the same records. The remaining records include ceremonies in a host's home and the category without a permanent community structure. We cannot assume every case in that category used a home for assemblies.

Give records with a separate facility weight one and all others weight q. The two leadership rates become (6 + 11q)/(20 + 23q) and (5 + 3q)/(13 + 12q). The sign of their difference is the sign of 63q² + 40q − 22. At 35% relative weight the farther group still leads. At 36% the near group leads. This is a hypothetical rule about what enters an analysis. It estimates no actual survival probability. Counting a host's residence as a facility gives 8/22 against 7/19, almost a tie.

## Where is inland?

| Distance from the point to the shore | Records | Supported leaders | Separate facility | Both |
|---|---:|---:|---:|---:|
| Up to 25 km | 43 | 17 | 20 | 6 |
| Over 25 through 50 km | 9 | 6 | 7 | 4 |
| Over 50 through 100 km | 4 | 1 | 1 | 0 |
| Over 100 km | 12 | 1 | 5 | 1 |

The nine records just beyond the boundary include the Quinault point, about 33 km from the mapped shore. The [Quinault Indian Nation's account of Taholah](https://www.quinaultindiannation.com/DocumentCenter/View/1501/2023-Tribal-Hazard-Mitigation-Plan-Update-PDF?bidId=#page=34) describes longhouses at the Pacific river mouth before contact as well as residence upriver. A single inland coordinate can belong to a society with a coastal centre. I retained the original point.

Moving the boundary to 50 km puts those nine records on the near side. Even with the facility requirement the comparison now favours the near side, 10/27 against 1/6. The reversal also disappears at 10 and 100 km. Leaving out Western Canada at 25 km gives 9/32 near against 7/19 farther away before any facility requirement. Seven of the eleven near-shore cases missed by that requirement come from this one region. A historically connected set of practices can shape an entire pooled comparison.

Across all 49 mobile records with primary aquatic reliance, **none** has the two leadership codes used here. That matters for the deep past. A crew could trust someone to direct a crossing and still expect that person to work for food. The settled comparison tells us little about the prevalence of that kind of authority among mobile people.

## What I would carry back to a Cape landing

Imagine a household that can receive visitors, feed them and bring witnesses together to settle who may return next season. The power involved might lie in the invitation, the memory of earlier promises and the ability to get respected people into one place. Another family could preside over much the same meal because everyone expects a generous host to share. Both histories could leave a large domestic hearth and few distinctive public structures. An inland river settlement could sustain either arrangement.

For a coast around 100,000 years ago I would take the possibility of recurring political assemblies in domestic space seriously. The comparison gives a concrete reason why we could overlook them even before sea level removes the settlement. It also cautions against assigning a coastal advantage from a map of points. What matters for [bringing old partners back together](RETIES.md) is the territory people could move through and the occasions on which they had a reason to return. The records here cannot establish the age of those arrangements or whether disputes ended in blows.

## Reproduce the comparison

The [codebook](https://github.com/D-PLACE/dplace-dataset-binford/blob/62827a777dd87af4ee13b67447384ccf3ae73eef/cldf/codes.csv) supplies B004 code 3, B009 code 2, B032 codes 4–5, B034 codes 2–4 and B036 codes 3–7 respectively for aquatic reliance, settled life, leadership relief, specialisation and separate facilities. Each record counts once. Two missing B032 values affect only the wider sample. [Distances](locations.py) use the [Natural Earth coastline](https://github.com/nvkelso/natural-earth-vector/tree/v5.1.2/geojson). Neither the shoreline nor the record dates are synchronised. The classifications simplify histories of displacement, mobility and changing authority.

Run `sh replay_gather.sh` here with curl, uv and Lean via elan. The [runner](replay_gather.sh) verifies input hashes through the distance code and compares the full [output](gather.txt) of the [calculation](gather.py), including alternate definitions, thresholds and region omissions. [Tests](test_gather.py) count the main cells independently from code IDs using the same distances and check the weighting identity. [Lean](Gather.lean) checks the leadership comparison at each integer percentage and the change of boundary. It establishes arithmetic conditional on the counts.
