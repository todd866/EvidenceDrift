# How much of the meeting ground is open water today?

> **Working reconstruction · open for review.** AI-assisted comparison of modern satellite classifications with the Témara shore model. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Temara%20satellite%20water). A dated shoreline survey would help separate tides, classification and mapping differences.

The field account places Contrebandiers Cave about 250 metres from the Atlantic. [Two earlier map calculations](SHOREDGE.md) put it 670–790 metres away. **Using the same published cave coordinates, the nearest ocean-connected water in two satellite land-cover products is 220–225 metres away.** This makes the earlier maps a less convincing guide to exposure today. I kept the original coordinates.

## A check against the field descriptions

Distances in metres from the published points to the nearest centre of a pixel classified as permanent water and connected to the Atlantic by pixel sides. Single metres distinguish calculations and exceed the accuracy of the maps.

| Locality | Field description | WorldCover 2020 | WorldCover 2021 | Using inventory position, 2021 |
|---|---:|---:|---:|---:|
| [Contrebandiers](https://pmc.ncbi.nlm.nih.gov/articles/PMC8478944/) | about 250 | 220 | 225 | 1,385 |
| [El Mnasra](https://doi.org/10.1371/journal.pone.0261282) | about 500 | 400 | 400 | 436 |
| El Harhoura 2 | — | 253 | 272 | 263 |
| Dar es-Soltan locality | — | 230 | 227 | 58 |

The [two position sets](TEMARAFAMILIES.md) disagree most at Contrebandiers. The reported distance favours the excavation position there. At El Mnasra the inventory point comes a little closer to the description. Neither comparison identifies a coordinate datum error. Permanent water, the edge of a beach and a particular tidal line can differ. The two products share satellite sources and changed algorithms between years. Their agreement cannot establish positional accuracy alone.

## A patch of dry ground or an entire cell?

Consider the [four-locality chain](SHORECUTS.md) at 100 thousand years ago. Keep the ancient terrain, sea-level scenarios, five-kilometre one-way travel limit and meeting places within one kilometre of the reconstructed water. Change only how we determine what is underwater today. Each fine terrain cell contains 2,500 WorldCover pixels and each coarse cell contains 10,000.

At the central estimate of −19.49 m all 71 fine-grid candidates at the excavation positions are classified entirely as ocean today. The same holds for all 18 coarse candidates. Across all eleven central snapshots from 105 to 95 thousand years ago, neither satellite product shows even a single non-ocean pixel in any qualifying cell, using either position set and either triangulation. This is a result about the modelled cells. We have no observations of encounters there.

At the higher water estimate of −9.29 m, the two grids give different answers. Each entry below gives the number of retained cells followed by whether the four localities remain connected by separate possible meetings.

| Modern retention rule | Fine, 77 candidates | Coarse, 20 candidates |
|---|---:|---:|
| At least one non-ocean pixel | 22–23, yes | 9, yes |
| Majority non-ocean among four central pixels | 7–8, yes | 0, no |
| Majority non-ocean over the cell | 5–7, yes | 0, no |
| Entire cell outside ocean | 0, no | 0, no |

The earlier mainland outline put eight coarse cell centres on land and allowed a chain there. The satellite centre check reverses that conclusion. Some of those coarse cells still contain patches outside the ocean. A link through a mixed cell is speculative because the model assigns travel and shore distance to the centre. It does not show that the surviving portion was the part within reach. Even pixels outside the connected ocean can include water, wet ground or modern construction.

## What changes in the historical account?

If distribution took place farther inland than collection, how far would the meeting area have to extend for a chain through mostly non-ocean cells? At the central estimate the threshold rises to **1.93–2.02 km on the finer grid and 2.19–2.36 km on the coarser grid**. The earlier outline and centre rule gave 1.42–1.70 km across grids. Both the coastline source and the definition of surviving ground matter.

A family carrying shellfish inland could leave evidence of consumption while the places where collectors taught one another, negotiated access or exchanged news now lie underwater. A different history could place those conversations at the caves. This analysis improves the modern end of the comparison. It cannot resolve ancient erosion, uplift, tides, the accuracy of offshore depths or which social history occurred. Archaeological deposits can survive underwater.

[A water-carrying scenario](SHORECARRY.md) asks how provisioning by one party could change which locations stayed connected.

## Sources and replay

Derived aggregate analysis of ESA WorldCover, © ESA WorldCover project, contains modified Copernicus Sentinel data (2020, 2021). See Zanaga et al. [2020 v100](https://doi.org/10.5281/zenodo.5571936) and [2021 v200](https://doi.org/10.5281/zenodo.7254221), [product information](https://esa-worldcover.org/en/data-access) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The calculation selects class 80 in tile N33W009, floods from the western edge of a regional crop and aligns whole pixel blocks to [ETOPO](https://doi.org/10.25921/fd45-gt74). The ancient scenarios use the same [sea-level series](https://doi.org/10.25921/rd66-5820) and [interpolated edges](shoreedge.py) as before.

Run `sh replay_shorewater.sh` here with uv and Lean 4.36.0. [Replay](replay_shorewater.sh) checks five input hashes. [Code](shorewater.py) · [results](shorewater.txt) · [tests](test_shorewater.py) · [Lean](ShoreWater.lean). Cases 0, 1 and 2 denote central, lower and higher water. Output widths use the any, majority and entire-cell rules in that order. Tests check geographic alignment, crop bounds, ocean connectivity and aggregation. Lean checks the ordering of those three rules and retention of crossing witnesses when a rule is relaxed.
