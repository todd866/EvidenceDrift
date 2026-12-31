# A coast at 100,000 years ago and the severity of the last glaciation

> **Working note · open for review.** AI-assisted reconstruction. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Glacial%20comparison).

Start around 100,000 years ago with people combining materials and storing a prepared mixture in abalone shells at [Blombos](https://pubmed.ncbi.nlm.nih.gov/21998386/). Picture a moving coastline. A landing, a nearby freshwater outlet and a hunting ground can come together, then separate as sea level falls. Skills for moving people and maintaining alliances between such places could persist even as the sites change. The shells establish technical preparation. The proposed network and the scale of seafaring at that date remain inferences.

## Which changes could come first?

* **120–115 thousand years ago.** [Glacial inception modelling](https://cp.copernicus.org/articles/20/597/2024/) places initial northern ice expansion here. Weak northern summer sunlight, snow reflectivity and changes in vegetation can initiate growth. This predates the proposed expansion from 100 thousand years ago.
* **Around 60 thousand years ago, with disputed timing.** A [genetic reconstruction](https://pubmed.ncbi.nlm.nih.gov/41313774/) supports settlement of Sahul by this time. [Shorter chronologies](https://onlinelibrary.wiley.com/doi/10.1002/arco.70002) remain in contention. Reaching Sahul required water crossings. Arrival supplies a latest demonstrated capacity for those crossings, with earlier development possible. It cannot date the invention of boats.
* **Around 45 thousand years ago.** In [southwestern Australia](https://www.nature.com/articles/ncomms14142) a regional megafaunal decline followed a vegetation transition around 70 thousand years ago. In [another Australian record](https://pubmed.ncbi.nlm.nih.gov/22442481/) vegetation changed after herbivore loss. A regional ecological cascade is credible. A single order everywhere is hard to sustain. Elsewhere, [ancient genomes](https://www.nature.com/articles/s41586-024-08420-x) document interbreeding with Neanderthals. Competition, absorption and demographic decline can coexist. Attribution of every disappearance to killing goes beyond the evidence.
* **Around 25–18 thousand years ago.** The most extreme portion of the last glaciation depends on the measure below. Earlier human impacts could by then have altered vegetation, methane, fire and carbon storage. [Loss of herbivore emissions](https://www.nature.com/articles/ngeo877) could cool climate while [woody expansion over snow](https://doi.org/10.1029/2010GL043985) could warm it. These mechanisms come from other regions and periods. A global cooling contribution requires dated changes of sufficient area, sign and persistence.
* **Around seven thousand years ago.** [Skateholm](LAGOON.md) illustrates how even a well-excavated lagoon loses evidence. It is far too late to estimate political arrangements during the initial dispersals.

## Was the last maximum the most severe in a million years?

I compared complete even-numbered marine isotope stages (MIS), including cold intervals within larger glacial cycles. MIS 2 contains the last maximum. MIS 12 and 16 peaked roughly 430 and 630 thousand years ago. For each stage I found the most extreme five-thousand-year average.

| Measure | Complete stages | MIS 2 | Most extreme stage | MIS 2 rank |
|---|---:|---:|---:|---:|
| [LR04 benthic oxygen isotope ratio](https://www.lorraine-lisiecki.com/stack.html), ‰ | 13 | 4.95 | 12 at 5.06 | 3 |
| [Modelled global sea level](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=noaa-recon-11932), m | 13 | −122.58 | 12 at −126.12 | 3 |
| Same model, northern land temperature anomaly, °C | 13 | −15.14 | 12 at −16.08 | 3 |
| [Sea level from a stack of reconstructions](https://doi.org/10.5194/cp-12-1079-2016), m | 9 | −125.45 | 2 | 1 |
| [Antarctic Dome C temperature anomaly](https://www.ncei.noaa.gov/pub/data/paleo/icecore/antarctica/epica_domec/edc3deuttemp2007.txt), °C | 9 | −9.51 | 2 | 1 |

The last maximum was unusually severe. Its rank is stable within each record at one, five and eleven thousand years. The two shorter series span about 800 thousand years. The marine record mixes ice volume and deep-water temperature. The northern model uses that record, and the sea-level stack includes the model, shares age constraints and uses the last maximum in calibration. Counting rows as independent votes would be misleading. Dome C is one site. Its reference is the last thousand years, while the model uses present temperatures over northern land above roughly 45°N. The small differences between sea-level minima are within typical reconstruction uncertainty. These rankings cannot assign a human contribution.

## Where to look for missing shores

In the long sea-level stack the central estimate at 100 thousand years ago is −17 m. At 65 thousand years it is −79 m. The −50 m contour would therefore switch from submerged to exposed under a static-land approximation. Counting millennial samples at or below each elevation gives the following.

| Interval in thousands of years ago | −20 m | −50 m | −80 m | −100 m |
|---|---:|---:|---:|---:|
| 100 to 65 | 33/35 | 7/35 | 2/35 | 0/35 |
| 65 to 45 | 20/20 | 20/20 | 2/20 | 0/20 |
| 45 to 25 | 20/20 | 20/20 | 16/20 | 6/20 |

At −80 m in the middle interval, shifting the whole curve by one pointwise standard deviation in either direction gives 0 to 11 exposed samples. The −50 m count remains 20. These global screens ignore local uplift, subsidence, ice loading, sedimentation and erosion. Exposed land can be well inland. A survey should reconstruct the moving waterline and river mouths before labelling a cave coastal or inland. The youngest endpoint is included and the oldest excluded.

## Reproduce

The [script](glacial.py) checks five source file hashes. It integrates the piecewise linear series over bins centred at integer millennia and averages adjoining bins, retaining centres inside [LR04 boundaries](https://www.lorraine-lisiecki.com/LR04_MISboundaries.txt). It assigns bins by centre, allowing half a millennium of overlap at stage edges. Differing age models, smoothing of older ice and measurement errors remain. The [output](glacial.txt) includes point values and all rankings.

```sh
uv run --python 3.13 --with numpy==2.6.0 python glacial.py > glacial.tmp && diff -u glacial.txt glacial.tmp
```
