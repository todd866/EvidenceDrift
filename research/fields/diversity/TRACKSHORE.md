# How close were three Neanderthal track sites to the sea?

> **Working reanalysis · open for review.** AI-assisted geographical sensitivity analysis. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Track%20site%20shorelines). Local relative sea-level curves and dated submerged channels would particularly help.

**Three dunes beside the Atlantic today could have offered very different access to marine resources.** Put all three on the same global sea surface 80,000 years ago. On modern relief the nearest connected seawater is about a kilometre from either Portuguese site and 18 km from Le Rozel. The contrast survives a range of shared changes. Its magnitude depends heavily on Normandy's local sea level and shelf history.

[The 2025 track study](https://www.nature.com/articles/s41598-025-06089-4) provides coordinates and dates in Table 1. Its authors describe deer and horse processing at Le Rozel and overlapping animal and hominin tracks at Monte Clérigo. A family moving along dunes could encounter terrestrial prey even very close to salt water. Neither the tracks nor these distances establish fishing, swimming or permanent residence.

| Site | Age window in thousands of years | At 80 thousand years (km) | Across own dates (km) | Including global sea-level bounds (km) |
|---|---:|---:|---:|---:|
| Monte Clérigo | 73–83 | 0.9 | 0.9–2.3 | 0.6–3.9 |
| Praia do Telheiro | 77–87 | 1.2 | 1.1–2.2 | 0.7–3.3 |
| Le Rozel | 70–90 | 18.4 | 12.3–39.4 | 2.4–41.8 |

![Distance to connected water with global sea-level sensitivity](trackshore.png)

The table samples every thousand years in the reported age windows. The last column takes extremes over both 95% sea-level endpoints at those ages. These are scenario ranges. They carry no probability for local distance. Using the alternative feldspar age of 75 ± 6 thousand years for Monte Clérigo expands its central range to 0.9–4.5 km. Using 75–86 thousand years for Le Rozel narrows its central range to 12.3–22.9 km.

## Which differences survive a fair comparison?

Across the seven shared dates from 77 to 83 thousand years ago, Le Rozel is at least 11.2 km farther from water than either Portuguese site using the seven-record central estimate. Using its upper or lower bound, or switching to the five-record central estimate, the smallest gap over all 28 comparisons falls to 1.84 km. These comparisons share inputs and do not imply simultaneous occupations. With independent local changes even the ordering needs checking. The outer ranges in the table overlap.

A [Le Monde caption](https://www.lemonde.fr/sciences/article/2021/09/26/sous-une-dune-normande-des-traces-de-pas-vieilles-de-80-000-ans_6096102_1650684.html) places the sea 2–2.5 km from Le Rozel. In a scan from −85 to 0 m at integer metres, only −14 and −13 m give that distance here. The global central estimate at 80 thousand years is −30.85 m. Raising that surface by 15 m brings the modelled distance down from 18.4 to 2.65 km. At 84 thousand years the upper global bound gives 2.4 km. The caption supplies no matching sea-level model or specific occupation date.

There is a warning in the present-day check. At 0 m the model puts Le Rozel 840 m from a wet cell centre, although [a contemporary account](https://leblob.fr/actualites/des-empreintes-de-pas-de-neandertaliens-sur-une-plage-normande) puts the site tens of metres from shore. The corresponding Portuguese estimates are 360 and 700 m. Tides, grid averaging and the choice of shoreline matter today. Past sediment movement, erosion, crustal motion and regional responses to ice loading add further uncertainty. A fixed modern correction would assume the same error offshore.

## How to reproduce it

[Code](trackshore.py) reads the published coordinates, the [Spratt and Lisiecki global stack](https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016.txt) and two [NOAA ETOPO 2022](https://www.ncei.noaa.gov/products/etopo-global-relief-model) 15 arcsecond tiles. Each threshold floods cells connected along edges to a western Atlantic seed. Distances are great-circle distances to cell centres, ignoring walking obstacles. All nearest cells lie closer than the window edges. Paths connecting water outside the windows could still be missed. Across the full height scan, allowing diagonal connections shortens some Le Rozel distances by up to 2.6 km. Counting every low depression as sea shortens some by up to 14.1 km.

Run `sh replay_trackshore.sh` with curl, uv and elan. It verifies input hashes, regenerates the [numbers](trackshore.txt) and figure, runs [tests](test_trackshore.py) and checks [a conditional bound in Lean](TrackShore.lean). A gap of at least 1.8 km leaves at least 0.8 km if the two distances each change adversely by at most 0.5 km. The present-day check gives reason to doubt that assumption as a universal error bound.

See also [who left the tracks](ROZEL.md) and [Red Sea crossing scenarios](MANDEBGAP.md).

[How early would a coastal population have to reach mainland Southeast Asia?](TPLSHORE.md)
