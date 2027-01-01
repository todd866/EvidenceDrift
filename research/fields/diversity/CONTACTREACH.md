# Who had time to reach a meeting place?

> **Working reanalysis · open for review.** AI-assisted check of sediment ages and movement constraints. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Contact%20approach).

**The same Neanderthal genetic history can make Carmel, the Zagros or the Caucasus look like the easiest place to meet early humans.** Which one leads depends on how long people had to get there. Three published treatments of the sediments around a set of Arabian footprints illustrate how easily the ordering changes.

Our [land model](CONTACTLAND.md) followed ancestry from an encounter through a shared Neanderthal branch to later finds in Siberia and Croatia. For a hypothetical encounter 100,000 years ago, that favoured the Caucasus. Now suppose a population also had to spread from the vicinity of Alathar in northern Arabia to the encounter. We treat the [identity of the trackmakers](ALATHAR.md) and their connection to the participants as assumptions. The lake could equally have been one stop on an existing network.

## A laboratory decision changes the map

[Stewart et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7500939/) dated sediment below and above the tracks using optically stimulated luminescence. [Supplementary Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7500939.1/aba8940_SM.pdf#page=16) compares three ways of excluding measurements near saturation. Here ka means thousands of years ago. The arithmetic midpoint is a scenario for starting movement. Neither sediment sample directly dates a print or a departure.

| Treatment | Above PD62 | Below PD61 | Midpoint | Least demanding of six locations at 100 ka |
|---|---:|---:|---:|---|
| 2, stricter cutoff | 97 ± 10 | 115 ± 10 | 106 | Carmel |
| 3, published choice | 112 ± 10 | 121 ± 11 | 116.5 | Zagros |
| 1, all finite estimates | 118 ± 11 | 130 ± 12 | 124 | Caucasus |

The two [genetic fits](CONTACTMAP.md) agree on these rankings. The sediment treatments use overlapping measurements. The authors regard the first approach in S1 as prone to overestimation and the second as potentially excluding valid high doses. We give their preferred third approach priority. Under that treatment 16 of 48 measurements below and 32 of 48 above survive screening. The script checks S1 against S2 and S4 and verifies that all nine pairs of rounded doses and rates admit the printed ages.

Even **within the preferred 112–121 ka central bracket**, the leading site switches from the Zagros to the Caucasus at a start around 117.2–117.4 ka. The printed dating uncertainties are larger than the distance in time to this switch. Under treatment 2 some starts would fall after the assumed encounter and could not supply it.

![Required peak net displacement for six meeting points starting at two locations](contactreach.png)

Dotted lines mark illustrative starts. Lower curves require less displacement. Values above six are clipped. At a start of 116.5 ka the Alathar model needs about 2.56–2.59 km per generation for the Zagros and 2.70 for the Caucasus. The Arabian side of the Gulf is slightly closer to Alathar than the Zagros, but reaching the later caves from there requires more movement.

## Other histories that change the ranking

* For [Qafzeh](QAFCLOCK.md), using 109.2 ka from layer XXI puts Carmel first. The site-wide 121 ka estimate gives the Caucasus. A 93.7 ka flint estimate is too recent for this sequence. These are associated materials. We have no date for a migrating population.
* From a hypothetical lower Nile point, the reference model favours Carmel with 10,000 years available and the Caucasus with 20,000. These invented departure times test sensitivity to geography.
* From Alathar at 116.5 ka, halving the allowed approach rate relative to later movement favours Carmel. Doubling it favours the Caucasus. Prohibiting terrain above 1,500 m favours the Iranian side of the Gulf under equal rates. Lowering the Caspian to −60 m gives the Arabian side a brief advantage with about 9,000 years available.
* A meeting at 117 ka leaves just 4,000 years after a 121 ka Qafzeh start. The earlier tie among all six locations then disappears. Carmel alone attains the minimum under equal rates.

## A lake visit and a population history

Water could repeatedly draw people, prey and predators into the same patch. A footprint surface may record one visit exceptionally well while revealing little about the parties' home ranges. The [supplement, pp. 25–27](https://pmc-oa-opendata.s3.amazonaws.com/PMC7500939.1/aba8940_SM.pdf#page=25) reports much older uranium-series estimates for animal teeth. The authors favour redeposition of older fossils. Animal tracks give more immediate evidence of lake use than a pooled bone inventory, though even tracks need not be simultaneous.

A network reaching from an inland lake to coastal settlements could move information through many short visits. Gene flow requires an additional history of reproduction. Neither process has to begin on the day someone left tracks. An established population at several candidate locations could remove the approach constraint entirely. This is why the exercise cannot identify the centre of innovation or the origin of the later [Eurasian expansion](OOAHUB.md).

## Calculation

We use [Alathar's approximate location](https://whc.unesco.org/document/219021#page=65) at 27.52°N 39.40°E, Qafzeh at 32.68°N 35.30°E and a synthetic point at 30.1°N 31.25°E. For each of six fixed meeting points we reuse the [terrain graph and two genetic fits](CONTACTLAND.md), dropping the movable underwater Gulf point. The reference surface remains static. Neither freshwater availability, boats, routes into the starting region nor population densities enter the calculation.

For approach distance D km and lead L thousand years, the added rate is D divided by 40L generations. Take the larger of that and the required onward rate. If the approach can proceed at twice the rate for the same cost, halve its contribution. Pairwise ordering can change only where an approach curve crosses a constant onward rate. We check the intervals between all such crossings. Exact ties at isolated boundaries are omitted. Net displacement per generation is a geometric cost, with no measured probability attached.

Run `sh replay_contactreach.sh` here with curl, uv and elan. [Code](contactreach.py), [full results](contactreach.txt), [tests](test_contactreach.py) and [replay](replay_contactreach.sh) accompany the [footprint analysis](ALATHAR.md). [Lean](ContactReach.lean) checks the ordering of two alternatives and minimisation with a fixed incoming cost in integer units. It makes no claim about the empirical inputs.
