# Was Skhul on the way to the sea from Qafzeh?

> **Working reanalysis · open for review.** AI-assisted route modelling and figure audit. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Skhul%20shells). Dated shell beds along western Carmel and Haifa Bay would help distinguish these histories.

[Can the routes distinguish Skhul from neighbouring caves?](CARMEL.md)

**The answer changes with what people wanted from the coast.** When the sea was low, visiting the Skhul area added little distance to a trip from inland Qafzeh to the nearest shore. When the sea rose, a shorter option opened toward Haifa Bay. Yet if people specifically sought the western Carmel shore, the Skhul area stayed close to the cheapest route in both scenarios.

A household could carry news, gifts or obligations on a journey it already had reason to make. At a convenient stop, repeated contact could be cheap even when the trip itself was long. A local host offering water, shelter or access to a productive patch might influence where visitors went. The same geometry also permits travellers to gather shells without meeting anyone. We cannot infer who controlled access from transport costs.

## Two destinations, two histories

![Changing shore distance and extra distance for a Skhul stop](skhul.png)

| One-way model in km | Lower sea, −46 m | Higher sea, +3 m |
|---|---:|---:|
| Qafzeh to nearest shore | 38.1 | 26.5 |
| Skhul area to nearest shore | 7.4 | 3.1 |
| Qafzeh to Skhul area and on to sea | 38.9 | 34.6 |
| Extra distance for the stop | 0.8 | 8.1 |
| Extra if both routes target western Carmel | 0.8 | 0.8 |
| Extra for two parties to reach one shared shore point | 0.5 | 7.3 |

The last row compares the shortest combined travel to one destination with each party taking its own shortest trip. The two parties can meet at the shore without visiting either cave. This excess cannot exceed the detour for a stop, since the Qafzeh party could always pass Skhul on the way to the other party's preferred beach. [Lean checks this bound](Skhul.lean).

The two water levels approximate the [global central curve](https://cp.copernicus.org/articles/12/1079/2016/) at 109 and 121 thousand years ago. At one-thousand-year steps from 100 to 135 thousand years ago, the extra distance for the western shore alone ranges from 0.4 to 1.3 km. The unrestricted detour rises to 8.1 km. At the lower and upper global curves for 121 thousand years ago (−17 and +15 m), it varies from 3.4 to 12.7 km. [Local last-interglacial beach deposits](https://www.sciencedirect.com/science/article/abs/pii/S0277379107001898) provide an independent reason to examine higher shorelines. Deposit tops need not mark mean water level.

### Was this location unusual?

We compared dry cells within 0.30° latitude north or south of the Skhul area and within 0.5 km of its distance to shore. At −46 m, 6.6% of 411 such cells give an equally short or shorter detour. At +3 m, 37.0% of 470 do. Allowing one extra kilometre gives 15.1% and 46.2%. Changing the latitude window to ±0.15° or ±0.45° gives 4–14% at low water and 26–39% at high water before that allowance. These are shares of neighbouring terrain cells. They have no sampling interpretation as independent settlements.

We used the [Qafzeh terrain model](QAFCLOCK.md), an approximate [Nahal Me'arot vicinity](https://mapcarta.com/W117880693) location, and two positions 0.005° east and west. The western destination spans ±0.05° latitude around that point, west of 34.99° E. This is a hypothetical target. We used eight directions across dry land on [15-arcsecond ETOPO relief](https://doi.org/10.25921/fd45-gt74) with diagonal corner cutting excluded. Distance estimates around a kilometre are only a few cells. Adding five or ten metres of cost per vertical metre up or down gives detours of 0.5–1.6 equivalent km at low water and 12.2–14.6 at high water at the central position. Actual routes depend on ancient relief, estuaries, freshwater, food and social access.

## Could the visitors have met?

The [Skhul shell analysis](https://doi.org/10.1126/science.1128139) ties the sediment attached to **one** pierced shell to layer B. The sediment tests did not separate B1 from B2. The [dating paper](https://pubmed.ncbi.nlm.nih.gov/15970310/) makes the 100–135 thousand year estimate conditional on the burials spanning a relatively short period. It allows material associated with Skhul IX to be older than that from II and V. The [pigment study](https://www.sciencedirect.com/science/article/pii/S0305440310002438) lacks precise associations between the pigment finds and ornaments.

In Qafzeh layer XXI, one of three plotted flint age centres lies inside that interval, as do two of five early-uptake, four of five linear-uptake and four of five combined animal-tooth estimates. These [alternative estimates](QAFCLOCK.md) reuse material. Counting centres ignores dating uncertainty and cannot measure the probability of meeting. Skhul has *Nassarius* and Qafzeh has worn *Glycymeris*. No shell connects the sites directly. A shared regional practice across generations and separate traditions using different coastal resources both remain plausible.

## How unusual were the two Skhul shells?

The 2006 study already warns that the ancient size distribution is unknown. We checked how much the length comparison depends on its modern reference. We read the visible bars of [Figure 3](https://in-africa.org/wp-content/uploads/2012/12/Vanhaeren-et-al-2006-Science-MP-shell-beads-Israel-and-Algeria.pdf#page=4) from the embedded image. Three strip widths and three darkness thresholds gave the same rounded totals.

| Panel | Visible bars | Printed sample |
|---|---:|---:|
| A, Djerba lengths | 297 | 341 |
| B, Haifa lengths | 312 | 312 |
| C, Djerba widths | 323 | 329 |
| D, Haifa widths | 308 | 312 |

The differences could reflect plotting limits, labels or how observations were included. We do not know their cause. The local length comparison is the one that reconciles exactly.

We placed the two arrows in the 18–18.5 and 18.5–19 mm bins and allowed every ordering within a bin. Under exchangeable continuous lengths we enumerated all pairs of ranks among the modern sample plus two. We counted pairs with at least as large a rank sum as the observed pair. This is our one-sided check. The original paper reports a threshold without specifying this calculation.

- **Haifa** gives a tail fraction of 0.00012–0.00114. Both shells stand out even under the least favourable within-bin ordering.
- **Djerba** gives 0.000045–0.000269 from visible lengths. Treating the 44 unaccounted observations as having unrestricted ranks widens that range to 0.000034–0.03846.
- Shifting the Haifa reference lengths up by 1 mm gives 0.0108–0.0733. This is a sensitivity scenario. We have no estimate that ancient shells actually differed by that amount.

Two unusually large shells could reflect collecting preferences, different source habitats, preservation or recovery. The result strengthens the modern size comparison while leaving the social history open. For the [Out of Africa question](OOAHUB.md), a route that facilitates recurrent contact in the Levant need not have supplied most of the ancestry of a later expansion.

## Replay

Run `sh replay_skhul.sh` here with curl, uv and elan. The [script](replay_skhul.sh) downloads and verifies inputs through [Python](skhul.py), reuses the [Qafzeh figure reader](qafclock.py) and checks the [numerical report](skhul.txt), chart, [tests](test_skhul.py) and Lean proof. Source artwork is excluded.
