# Where could children keep learning through a drought?

[When everyone needs the same shore](SHOALS.md)

> **Working reconstruction · open for review.** AI-assisted analysis of modern rainfall and hypothetical host networks. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20host%20networks)

Suppose a family leaves a landing for a few seasons. Inland relatives can feed them. Who can teach their children to read a swell? The answer changes if a navigator travels with the family, if several households teach the same skills, or if one crew controls who may learn at a particular stretch of shore.

Those possibilities give us quite different histories of the same empty landing. A tradition might have died out, dispersed with its practitioners, or continued elsewhere and returned with a new generation. Even genetic continuity across the interruption would leave all three possibilities open.

For southern Africa around 100,000 years ago, I would give serious weight to **communities whose members could live apart while remaining part of the same teaching and political network**. A coastal concentration might depend on that wider population for survival. An inland lake could play the same organising role. The [woodwork of inland hunters](WOODLAND.md) gives a reason to take their technical traditions seriously. Accounts of [inherited visiting rights](HOSTS.md) and [repeat meetings with teachers](CAMPS.md) suggest ways the wider community could hold together. None documents the particular society imagined here.

## How often do the neighbours have a better year?

I used 44 years of [CHIRPS v3 rainfall estimates](https://www.chc.ucsb.edu/data/chirps3) to give three imagined neighbours weather that really did occur together. This is a modern geographical comparison. Ancient shores, rainfall patterns and destinations would all differ.

At each of 21 origins near South Africa's southern shore and 21 about 100 km inland, take the eleven locally driest years. Imagine two hosts about 100 km away, one east and one west in the same strip. A host qualifies when its own rainfall is above its local bottom quarter. This deliberately leaves out fishing, stored food, rivers, groundwater and permission to stay.

| When home was dry | Coastal origins | Inland origins |
|---|---:|---:|
| Place-years | 231 | 231 |
| At least one of the two qualified | 128 | 126 |
| Both were dry | 103 | 105 |
| Both dry after replacing one with a host on the other strip, averaging the two choices | 99.5 | 104.5 |
| All three dry if all ties kept | 74 | 88 |

With independent local weather the two neighbours would both be dry about 14 times in 231. Here they failed together about seven times that often. And simply exchanging one tie for a tie across environments helped at eight coastal origins, hurt at seven and made no difference at six. Inland the split was eight, eight and five. A map of many settlements could greatly exaggerate the number of independent refuges.

## Who can take over a lesson?

Start in a dry year at home. Now require coverage away for that year and the following two, even if home recovers. Exclude starts without full follow-up. Count a continuous stay if one host qualifies throughout. Allowing a handover means any host can cover each year. It assumes compatible teaching, permission and costless moves, potentially between places 200 km apart. These are bounds under those rules. Three years is an illustrative interval.

| Three-year windows covered | Coastal origins out of 226 | Inland origins out of 224 |
|---|---:|---:|
| Two hosts, one continuous stay | 72 | 67 |
| Two hosts, handovers allowed | 88 | 80 |
| Add a third on the opposite strip, one continuous stay | 96 | 76 |
| All three, handovers allowed | 120 | 95 |

From inland, letting the original two hosts share the job added 13 windows, more than the nine gained by adding the coastal host alone. From the coast those gains were 16 and 24. Combining both changes gained **48 and 28** over the first row. The additional eight and six beyond adding the gains separately come from the interaction of geography with the rules of the visit.

This makes the politics consequential. A community that lets a pupil continue with another crew can benefit from a route that would be useless to someone bound to one master. A crew might also protect its position by keeping that knowledge exclusive. Either arrangement could coexist with elaborate skills, organised fighting contests and strong sanctions against injuring a working partner. Inferring the frequency of facial blows from technical sophistication alone would miss that choice.

## Is a tie inland unusually valuable to coastal families?

Compare adding one contact across the strips with adding one farther along the original strip, 150 km away. Choose east or west with equal probability before seeing the weather. Half units below are means over these choices. Travel distances and costs differ.

| Extra windows with a single qualifying host | Across | Farther along |
|---|---:|---:|
| Coastal start, one year | 29 | 21.5 |
| Inland start, one year | 17 | 18.5 |
| Coastal start, three years | 24 | 18.5 |
| Inland start, three years | 9 | 16 |

If admission for the entire visit has constant chance p across strips and q farther along, the coastal three-year comparison becomes 24p versus 18.5q. At half the admission chance, the advantage reverses. [Lean](Refuge.lean) checks both durations and directions for p between 78% and 100% of positive q, and the coastal reversal at half or less, on a common integer scale. This assumes the original pair always admits eligible visitors. It proves arithmetic conditional on the table. People may be least willing to receive guests precisely when the neighbours most need help.

**One year can change the geographical story.** Exclude all windows touching 2022 while holding rainfall ranks fixed. The coastal advantage of crossing falls from +7.5 to −1 for one year and from +5.5 to −6.5 for three. Using only the five driest years per location also reverses the three-year comparison, to 7 versus 10.5. Reranking separately within each 22-year half changes the inland three-year comparison from 1 versus 8.5 to 10 versus 6.5. I would put little weight on a fixed direction of dependence.

## What survives the comparison?

A shoreline could matter in two distinct ways. Marine food might remain available when regional rains fail. Travel by water might connect people whose food supplies fail at different times. This experiment measures neither marine catch nor boat travel. It shows how much dependence a story about overland alternatives can hide. The next comparison needs bad fishing seasons paired with inland shortfalls and evidence about who could move or share. A favourable annual average at either end would tell us very little about that joint history.

A submerged coastal centre and an inland refuge could therefore be parts of a single history. Descendants, tools and skeletal remains might be easiest to find at the refuge. The reverse history, with inland teachers and a temporary coastal refuge, deserves the same allowance. Distinguishing them calls for evidence about which skills stayed tied to a place and which travelled with people.

## Reproduce

Run `sh replay_refuge.sh` here with uv, curl, xargs and Lean via elan. The [script](replay_refuge.sh) downloads the [annual Africa grids](https://data.chc.ucsb.edu/products/CHIRPS/v3.0/annual/africa/tifs/) for 1981–2024. Set `REFUGE_DATA` to a directory of 1981.tif through 2024.tif to reuse them. [Python](refuge.py) hashes the stacked little-endian float32 study window, [output](refuge.txt) records every run and [tests](test_refuge.py) check Boolean sequences and recount the main three-year windows.

The grid combines satellite estimates and station observations. At each longitude use the southernmost cell with positive values every year and step one 0.05° row north to approximate a nearshore location. The inland strip is 18 rows farther north. Origins span 20.775°E to 25.775°E every 0.25°. Search 19.025°E to 27.525°E on each side for the closest match to the target great-circle distance. The 100 km pairs range from 94.70 to 102.96 km. The cross-strip contact shares the origin's longitude. Straight lines can cross bays and mountains.

The output also moves the strips one row north, changes rainfall cutoffs and varies the east and west reach while holding the crossing fixed. At 150 km the farther option repeats an existing partner. Half-period sensitivity reranks five dry years in each half, while the separate year-halves counts retain full-period ranks. Nearby origins share weather and destinations, and successive windows overlap. These are descriptive counts with no independent-sample inference. Annual ranks obscure seasonal hunger and differences in absolute rainfall. No residents, apprentices, drought migrations or ancient populations were observed.
