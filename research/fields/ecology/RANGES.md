# How many different shores do thirty dated entries represent?

[Did the Atlantic shore offer a way out of predator country?](MOSAIC.md)

> **Working reconstruction · open for review.** AI-assisted geographic reanalysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Moroccan%20shore%20distances). Independent checks against local seabed geology and the Bizmoune location would be especially useful.

[How much can the Bizmoune location change the regional climate result?](CLIMATE.md)

Imagine several families returning to a short stretch of Atlantic shore. They might carry news, worn shells and techniques for working hides between camps. With access to several caves they could leave an impressive sequence of hearths, tools and meals even if their neighbours along hundreds of kilometres of coast organised life differently. What would let us distinguish a particularly important meeting ground from a widespread way of life?

**In one Moroccan inventory, 22 of 30 entries lie within ten kilometres of the modelled sea around 100,000 years ago. Every one of those 22 comes from the same small area.** The five named sites span 9.74 km at most using the archived locations. Take out that area and none of the remaining eight entries passes the ten-kilometre test.

This makes the Rabat–Témara shore an especially interesting place to reconstruct in detail. [El Mnasra](MNASRA.md) alone gives evidence of food gathering and possible ornaments at a recurring stop. Its neighbours could have shared access, exchanged visitors or occupied the same ground centuries apart. A concentration of archaeological research in accessible caves could also produce a dense record. The inventory cannot say how many families were there at once.

## What counts as one observation?

I took the Moroccan entries in the [occupation file](https://osf.io/download/g3x6w/) accompanying [Timbrell and colleagues](https://doi.org/10.1038/s41598-025-95573-y). Thirty reported age ranges touch 95–105 thousand years ago, including endpoints. Ten midpoints lie inside. Rows include overlapping layers and subdivisions. An interval crossing 100 does not place a particular object at that date. These are archaeological contexts of many kinds, with no requirement for symbolic activity.

| Area or site | Entries overlapping the window | Model distance at 100 ka | Across 33 sea levels |
|---|---:|---:|---:|
| Contrebandiers | 12 | 3.4 km | 2.5–5.4 km |
| Dar es-Soltan 1 and 2 | 2 | 1.9 km | 1.1–3.9 km |
| El Harhoura 2 | 2 | 2.7 km | 1.3–4.2 km |
| El Mnasra | 6 | 2.5 km | 1.6–4.3 km |
| Bizmoune, archived location | 3 | 86.2 km | 84.2–108.2 km |
| Bizmoune, alternative longitude, same entries | — | 12.2 km | 11.0–23.7 km |
| Taforalt | 2 | 34.5 km | 34.0–35.7 km |
| Rhafas | 3 | 60.3 km | 59.1–62.5 km |

At 100 ka the ten-kilometre count changes from **22/30 rows** to **5/8 named sites** to **1/4 geographic groups**. Linking any two sites within five kilometres and taking connected groups gives the same partition as thresholds of 10, 15, 20 and 25 km. Dar es-Soltan 1 and 2 share an archived coordinate. Using only midpoints gives 8/10 rows and 3/5 sites near the sea. None of these fractions estimates the share of the population living near the sea.

Giving equal weight to geographic groups could itself hide a real concentration of people. If each of the other three areas gets weight one, the Rabat–Témara area must carry more than three for a near-shore majority. The counts supply no such weights. Dense sampling could exaggerate the coast's prominence while drowned sites elsewhere conceal it.

## One location changes the wider comparison

For Bizmoune, the [excavation report](https://pmc.ncbi.nlm.nih.gov/articles/PMC8457661/) describes a cave about 12 km from today's Atlantic. The occupation file puts it **83.5 km** from today's modelled water. The excavation report gives a longitude 93.6 km west along the same latitude to the precision used here. Its printed latitude contains 96 seconds, outside the usual range, so I retained the archive latitude and changed only the longitude. This gives **9.9 km** today, much closer to the independent description. I use it as an alternative, pending confirmation.

At a 20 km radius that change doubles the number of near-shore groups at 100 ka from one to two. At 10 km neither location qualifies. A visit from a moderately distant base is plausible under the alternative. The [older shell ornaments](https://doi.org/10.1126/sciadv.abi8620) cannot simply be assigned to this landscape. Most come from layer 4c and some may be at least 142,000 years old.

The archived [climate analysis script](https://osf.io/download/mb4gd/) reads longitude and latitude from the file and passes them to climate extraction. I have not established the precise inputs used for the published figures or how a location change would affect that study's conclusions. The shore estimates here are a separate analysis.

## Reproduction and limits

I flooded [modern ETOPO relief](https://doi.org/10.25921/fd45-gt74) at the [Spratt and Lisiecki sea levels](https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt) for eleven millennial steps, using the central estimate and two bounds at each. At 100 ka the central estimate is 19.49 m below present. Distances run straight to the nearest submerged grid centre connected to the Atlantic by cell edges, including through Gibraltar. The range varies sea level alone. Local vertical motion, shelf sediment, shoreline type, access on foot, location rounding and whether the site was occupied at each step remain unresolved. The grid spacing is roughly 400–460 m here. Decimal places help compare runs.

Run `sh research/fields/ecology/replay_ranges.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_ranges.sh) verifies four input hashes. [Code](ranges.py) uses the [existing sea-level reader](shelfarea.py). [Tests](test_ranges.py) check connectivity, distance, spatial grouping and age boundaries. [Output](ranges.txt) gives the alternative counts. [Lean](Ranges.lean) checks only the conditional weight thresholds and count arithmetic.
