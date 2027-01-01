# Did the Cape flood coincide with a genetic merger?

> **Working analysis · open for review.** AI-assisted comparison of published models. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20merger).

**Almost the whole old shore disappears while much of the opportunity to live near the sea survives.** The timing is less favourable to an immediate genetic response. In this reconstruction most land loss occurred thousands of years before the main southern merger date.

[Ragsdale and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC10208968/) suggest that rising seas could have driven people inland from the Palaeo-Agulhas Plain. Their genetic analysis supplies no coordinates for that movement. We can still ask what a population living there would have experienced.

![Area lost across the Cape shelf and ten alternative dates for a southern genetic merger](capemerger.png)

## A moving coast and a disappearing plain

From 136 to 120 thousand years ago (ka), about 45,400 km² of formerly dry terrain in the study window becomes sea connected to the open ocean. Only 17% of this area started within 10 km of the sea. Nearly half ends up more than 40 km from the remaining mainland. West of 23°E the fraction is 58%, east of it 24%.

| Land within reach of the sea | 136 ka | 120 ka |
|---|---:|---:|
| Within 1 km | 1,074 km² | 659 km² |
| Within 5 km | 4,241 km² | 3,420 km² |
| Within 10 km | 7,771 km² | 6,775 km² |

At five kilometres, **81% as much area is available at the end, on essentially different ground**. The initial belt and the part of it underwater at the end both round to 4,241 km². A population could pass on skills along a moving shore and leave successive camps offshore. Others could lose grazing grounds, river crossings and meeting places far from any beach. A coastal and an inland population might even be the same families at different times of year. See [the grazer record](../ecology/GRAZERS.md).

This matters for political organisation. If access to new fishing places depended on partners who already held inland water sources, obligations to those partners could become more valuable. If the new shore was open to everyone, families might simply move. The same topography permits both histories. Shore area says little about shellfish productivity, safe landings, population density or who could exclude whom.

## How long after the flood?

The seven-record reconstruction loses 45,484 km² by elevation threshold. The fastest sampled interval runs from 132 to 131 ka. By its end 73% of net loss has happened. The primary genetic estimate is 119.5 ka, about 400 generations later at 29 years per generation. At that date the model shows net loss of 5,524 km² over ten millennia, just 105 over five, and a **gain** of 134 over one. These small differences near high water are sensitive to dating and elevation errors.

Nine of ten [released fits](https://github.com/apragsdale/african-structure-paper/tree/1abc7eebce673f26d9dd80c3a0c34399677fedf4/demes_models) place the event after half the land loss. The fit allowing additional migrations puts it at 124.1 ka, with 41,849 km² lost over the preceding ten millennia. Fixing deeper divergences differently puts it at 150.1 ka, before this episode. Six fits show net land gain over the preceding five millennia. These are related sensitivity runs on overlapping genetic evidence. Counting fits yields no probability.

Persistent rearrangement of contacts fits the main timing better than an immediate response to peak flooding. A fitted merger can also compress gradual exchange into one date. Rainfall and inland corridors could independently reorganise contacts. The model has no direct evidence of coastal residence. This is the start of the branch labelled Nama with parents stem1S and stem2 in one model family. It is distinct from the [deeper 80/20 inference](STEMDECODE.md) and the [later Eurasian hub question](OOAHUB.md).

## How much depends on the reconstruction?

- Applied [Spratt and Lisiecki's global sea levels](https://cp.copernicus.org/articles/12/1079/2016/) as published to present [NOAA ETOPO relief](../ecology/SHELFAREA.md) at 15 arc seconds, 20–26°E and 33–37°S. The two overlapping stacks and their pointwise low and high curves give 30,000–56,000 km² lost. Half is first reached at 133–129 ka. The bounds are stress tests, without joint confidence coverage. Five other endpoint pairs give 131 ka on the main curve. Moving the genetic dates together by five millennia either way leaves the main ordering intact.
- [Regional sea-level evidence](https://essd.copernicus.org/articles/13/953/2021/essd-13-953-2021.html) supports high water during the last interglacial. A +8 m endpoint gives 45,785 km² connected loss versus 45,414 at +2.68 m. Local sediment, uplift and changing relative sea level could shift the entire trajectory. The global curve cannot date a particular inundation here.
- The time series counts all cells crossing water level, including isolated depressions. Shore distances use only water connected to the southern edge and mainland connected to the northern edge by shared cell sides. Distances use straight lines at 35°S with a half-degree margin. Narrow channels and islands are resolution sensitive. Heights at genetic dates use linear interpolation between millennial samples. Reported digits support replication.
- Run `sh replay_capemerger.sh` here with uv, Lean via elan, curl and sha256sum. [Code](capemerger.py), [input hashes](stem-inputs.tsv), [tests](test_capemerger.py), [full results](capemerger.txt). [Lean](CapeMerger.lean) checks only conditional bounds on years and area given rounded inputs. It cannot establish migration or transmission of knowledge.
