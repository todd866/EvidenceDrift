# When did the shore become a separate camp?

> **Working reconstruction · open for review.** AI-assisted comparison of modern seabed geometry and a published local reconstruction. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Blombos%20shore%20distance). The camp is a possibility. Its location and existence remain unknown.

A family at Blombos might leave the hearth, gather shellfish at low tide and be home in time to cook. With the sea farther out, the same people might sleep near the collecting ground, dry or share the catch there, and carry only part of it back. Children at the hearth would then see less of the work. A person who could arrange a welcome at the shore would have something valuable to offer.

**A change of twelve vertical metres on this part of the shelf can add roughly twenty kilometres to the round trip.** That gives households a reason to reorganise. The timing matters because dunes also cut off access to the cave. A site can disappear from the record just when changes in the wider settlement pattern become most interesting.

## Hold sea level fixed first

I compared distances from the [published Blombos location](https://in-africa.org/wp-content/uploads/2012/12/Henshilwood-et-al-2001-JAS-Blombos.pdf#page=3) with the geological maps in [Jacobs et al., Figure 11 and accompanying text](https://doi.org/10.1016/j.quascirev.2019.07.032). Their reconstruction uses offshore surveys and maps of shelf deposits. I flooded [modern relief](https://doi.org/10.25921/fd45-gt74) with the same three water levels.

![Two grid resolutions and the local geological reconstruction show a sharp increase in distance beyond 60 metres of sea level fall.](transect.svg)

| Metres below present | Local study | 15″ grid | 30″ grid |
|---:|---:|---:|---:|
| 50 | ~3.5 km | 2.56 km | 2.35 km |
| 60 | ~5.7 km | 3.88 km | 4.33 km |
| 72 | 16–30 km | 14.92 km | 15.20 km |

The local study describes the shortest approach at the last level toward the south-southwest. For comparison with a nearest-cell calculation I use the short end of its range. Both grids first exceed 10 km at 67 m in a sweep of integer depths from 40 to 80 m. The grid calculation puts water closer at all three reference levels. These are related geographical models with different inputs, not independent observations of where the beach was.

A coastal household also cared about **which water** it could reach. At 60 m the local study places the Duiwenhoks estuary about 4.2 km away and the coast about 5.7 km away. A place to find fresh water, a sheltered landing, a sandy beach and a rocky collecting ground could each require a different trip. The grid distinguishes none of them.

## Now ask when

At around 71,000 years ago the [local account, section 5.5](https://gouritz.com/wp-content/uploads/2019/08/Jacobs-et-al-2019-The-chronological-sedimentary-and-environmental-context-for-the-archaeological-deposits-at-Blombos-Cave-QSR_compressed.pdf#page=20) associates dune accumulation and cave closure with sea level at least 72 m below present. The [global stack](https://doi.org/10.25921/rd66-5820) has a central value of 51.43 m below present at 71,000 years. Its reported interval runs from 75 to 35.42 m below present.

Holding the finer terrain fixed, the central value gives **2.56 km** to water, the low-water endpoint gives **17.13 km** and the high-water endpoint gives **1.17 km**. Moving from the global central value to the local 72 m scenario changes the result by over 12 km. Coarsening the grid at 72 m changes it by about 0.28 km. A precise-looking distance from a single date can hide the larger uncertainty in the history of the water itself. The stack is global and the age of a dune is approximate. This comparison cannot adjudicate between them.

## What changes in a working day?

Take an illustrative eight hours away from camp, of which 2½ hours are spent collecting during a [favourable tide](TIDES.md). Allow direct travel at 3–5 km/h, with no delay for climbing, loads, rest, children or processing.

- At 5.7 km each way even the slow end fits, taking 6.3 hours in all.
- At 14 km each way even the fast end takes 8.1 hours. At the local study's 16 km lower estimate it takes 8.9 hours.
- Longer days, another starting point or a shorter collecting window change the decision. A relay could distribute the journey among people while still costing the group time.

I would consider a separation between a camp on the plain and a shore party more plausible under the lower water scenario. A move of the entire household toward the sea is equally compatible with a quiet cave. People could also turn toward grazing animals on the expanding plain. Crucially, the local study puts the most distant coast around closure. It places the shore within about 10.5 km during M1 occupation. The long journey is a counterfactual cost of keeping the cave as a base, **not an observed commute**.

[Shell density fell while mapped finds often increased](BLOMBOS.md). The terrain supplies a reason to ask where processing happened. It cannot establish that the group stopped using the sea or acquired boats. And the [regional loss of immediate shoreline around 100,000 years ago](SHELFAREA.md) cannot be read as a distance from this particular cave. The local calculation gives the same nearest wet cell at zero and at 19.49 m below present. At that scale the grid cannot resolve how far the beach actually moved.

## Reproduce

Run `sh replay_transect.sh` here with curl, sha256sum, uv and Lean 4.36.0 via elan. The [script](replay_transect.sh) checks two NOAA inputs and regenerates the [table](transect.txt) and [chart](transect.svg). The [calculation](transect.py) uses the [regional grid and flood rule](shelfarea.py), great-circle distances to connected sea cell centres and the paper's location rounded to whole arcminutes. Present water measures 0.30 km in the fine grid versus about 0.1 km in the excavation report. Rounding, cell width, erosion, dunes and sedimentation limit absolute precision. Values shown to two decimals help compare calculations.

[Tests](test_transect.py) check monotonicity and reproduce distances using spherical chords. [Lean](Transect.lean) checks only the conditional eight-hour travel inequalities. The day length, speeds, availability of shellfish and arrangements for returning home are assumptions.
