# Did the walking route disappear before the sea reached the springs?

[Who could wait out the tide?](TIDEWALK.md)

> **Working landscape reconstruction · open for review.** AI-assisted analysis of modern elevations. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Rosemary%20land%20connection). For historical research only. Never use these grids for navigation.

Imagine people who regularly carried stone across the plain to a freshwater stop. As the sea rose they could wait for low water, take a longer route, use a boat, draw on stored tools or turn to a different source. **At Murujuga the regional elevation model leaves room for a period when the source island had separated but the sea had yet to spill into the spring basin.** Adding a tidal range comparable to modern spring tides closes that interval under a stricter definition. The size of the tide matters as much as the order of the two events.

The [stone analysis](OFFSHORE.md) found five pieces in a rock class whose nearest mapped source is around Rosemary Island. [Benjamin and colleagues](https://doi.org/10.1016/j.quascirev.2026.110307) consider transport before island formation. Their Figure 2 shows the island high ground separated from the passage at the −10 m contour. I tested how close the last land connection came to the [reported northern sill](https://www.sciencedirect.com/science/article/pii/S027737912300238X) of Flying Foam Passage, about 9 metres below present mean sea level. The sill controls potential marine entry. Fresh water could already have occupied the basin.

## Reconstructing the last connection

I chose one upland point on Rosemary Island, one on each side of the passage and one farther south on the peninsula using Figure 2. At each water level the computer searches **all** chains of cells above water in a regional rectangle. The last connection to all three comparison points breaks in the same one-centimetre search step in each run. After separation the island component touches no edge of the rectangle, ruling out a detour around the boundary on that grid. The endpoints stand for terrain. They do not locate the quarry, the artefacts or the last walk to the spring.

| Elevation surface | Last connection breaks at roughly | State at −10 m |
|---|---:|---|
| NOAA ETOPO 2022, 15 arc seconds | −8.2 m | Connected |
| North West Shelf regional model, 30 m | −12.3 m | Separated |
| Regional model with available satellite depths substituted | −12.2 m | Separated |

The regional estimate leaves about **3.3 metres of sea-level rise** between separation and marine entry at the assumed sill. The global grid reverses that order. I give the regional result more weight for this local question given its spatial detail and regional survey inputs. The published contours draw on related data. Agreement with them is a consistency check.

* Allowing diagonal steps or flooding only cells connected to water on the northern boundary changes neither regional threshold at the reported precision. The latter calculation treats enclosed depressions as passable until marine flooding.
* Averaging the regional elevations into 150 m and 450 m blocks keeps a path at −13 m and loses it by −12 m across all 25 and 225 possible whole-cell offsets respectively. This particular averaging procedure cannot explain the global result. Source soundings, interpolation, grid geometry and vertical references may differ.
* For the substitution I sampled the 10 m satellite layer at 30 m cell centres in an inner rectangle. It supplied 825,293 of 1,353,800 values. The rest retained regional elevations. The regional compilation already includes satellite data. This tests a processing choice, with no independent replication implied.

## When could the route stay closed throughout a tide?

Suppose both places experience the same tidal levels. To lose every dry path even at low water, the low must reach the break elevation. To keep the sea out of the basin, the high must remain below the sill. Both conditions can hold during one cycle only if the high-to-low range is **smaller than the gap between the elevations**.

| Assumed tidal range | Width of possible interval in low-water levels, regional grid |
|---|---:|
| Still water | About 3.3 m |
| 2 m | About 1.3 m |
| 3.7 m | None |

The 3.7 m comparison is the difference between modern mean high and low spring water levels reported at King Bay in the [2026 article](https://researchonline.jcu.edu.au/94524/1/benjamin_etal_2026_quaternarysciencereviews.pdf). Ancient local tides could differ. A change of roughly half a metre in the relative heights could change that last answer. The centimetre search step is numerical precision only. Sediment, erosion, relative sea level, local water dynamics and errors in either surface matter. Equal shifts of both thresholds cancel in the gap.

A path above water could still be muddy, dangerous or too briefly exposed to cross. A shallow break might allow wading. People might also carry stone to the basin before separation and use it much later. The finds have no direct date placing transport within the interval. I would retain earlier overland supply and later tide-dependent access as live histories. Establishing that watercraft became indispensable would require evidence about timing, crossing conditions and alternative sources.

## Reproduce

Run `sh replay_islandcut.sh` here with curl, uv and Lean via elan. The [script](replay_islandcut.sh) requests two AusSeabed coverage windows and a NOAA tile. For cached inputs set `ISLAND_DATA` to a directory with the three files named there. [Code](islandcut.py) checks regional grid geometry and hashes of little-endian float32 elevations, plus the NOAA file hash. [Results](islandcut.txt) use centimetres for the threshold brackets. Connectivity 1 uses shared sides, 2 also allows corners. True restricts flooding to northern marine connections. [Tests](test_islandcut.py) cover a detour, diagonal paths and a basin. [Lean](IslandCut.lean) checks the tidal condition and two scenarios conditional on the heights.

Data credit to Lebrec, Paumard, O’Leary and Lang, [North West Shelf elevation data](https://doi.org/10.26186/144600), [methods](https://doi.org/10.5194/essd-13-5191-2021), via [Geoscience Australia and AusSeabed](https://researchdata.edu.au/a-high-resolution-basin-20210025c/3440976), CC BY 4.0, and [NOAA NCEI ETOPO 2022](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ngdc.mgg.dem%3Aetopo_2022). New connectivity calculations. No find positions or source maps reproduced.
