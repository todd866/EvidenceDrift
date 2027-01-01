# Did one coastal trip supply two inland sites in Jordan?

> **Working source audit · open for review.** AI-assisted measurements of a published chronology chart. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Wadi%20Aghar). The original C24 dating record, its taxonomic assignment and the spatial relationship of the dated sediment samples would sharpen this comparison.

**One collection of fresh shells fits poorly across these sites.** If the marine shell dated at Wadi Aghar and three scallop fragments at [Tor Fawaz](TORFAWAZ.md) were collected together, some shell material would already have been at least about 1,160 years old. That estimate assumes the plotted and printed date ranges hold. Someone could still have picked up old shells on a beach.

[Modern seabed samples](BEACHAGE.md) show that shells separated by this much time can occur locally. The dates alone cannot rank a single collection of older material against separate journeys. The dates leave open how often people visited a shore, whether objects passed through intermediaries and whether the same coast supplied both sites.

## What connects the sites to the sea?

[The Wadi Aghar team](https://pubmed.ncbi.nlm.nih.gov/31450172/) identifies Red Sea shells including *Canarium fusiforme* and *Canarium cf. mutabile*. They consider both travel and exchange. This gives Wadi Aghar a clearer regional source than the genus-level scallop identification at Tor Fawaz. We could verify the regional attribution in the original abstract. We could not independently link either species to the particular dated sample JQ18-C24. We therefore treat C24 only as marine shell.

The chronology comparison comes from [Kadowaki et al. (2022), Figure 15, page 43](https://d-nb.info/1255645202/34#page=43). It plots both sites together. The shell dates measure when the sampled carbonate formed. The sediment luminescence dates estimate burial after exposure to light. Neither gives the day of a visit.

## How old would the shell material have to be?

The oldest end of the C24 bar is about 40,240 calendar years before present. Any shared collection would have to occur at or after formation of that shell. Even at that earliest possible collection, the youngest ends of the Tor Fawaz ranges force these minimum delays.

| Measurement used for Tor Fawaz C20 | Fragment imposing the limit | Minimum age of oldest material at collection |
|---|---|---:|
| First | C20, at least 41,800 years BP | 1,560 years |
| Repeat | C19, at least 41,400 years BP | 1,160 years |

A collection here means one common time of acquisition from the shore. Gathering previously collected items inland is another possibility. Moving the whole C24 range 1,000 calendar years older reduces the two limits to roughly 560 and 160 years. That shift is a sensitivity test. Different marine reservoirs and laboratory offsets deserve particular attention given the discordant [repeat measurements at Tor Fawaz](TORFAWAZ.md). No shared source or common marine correction is established.

## Does the Wadi Aghar shell fit its sediment?

![The central age for layer C lies earlier than the D1 shell. Only the wider intervals permit the shell to have formed before the overlying sediment was buried.](wadiaghar.png)

The chart puts C24 in layer D1. Sediment sample OSL-62 from overlying layer C centres near 45,500 years BP, about 5,800 years older than the shell beneath it. The plotted bars allow the expected order. They do so near the younger end of the sediment range. In the left panel, thin lines show the full measured bars, thick lines half their widths and green shading the gap between the youngest allowed cover and oldest allowed shell.

If these deposits are in order and the shell belongs in D1, its formation must precede its burial, which must precede the cover. The cover can be as young as about 39,030 years BP. The shell can be as old as about 40,240. **At most about 1,210 years could elapse between C24 formation and D1 burial** within these bounds. That delay applies to C24. The longer minimum delays above apply to older Tor Fawaz material. A negative value in the right panel means the assumed order is impossible within those ranges.

We also checked the complete plotted sequence B, C, D1, D2. For each bar, take the midpoint plus or minus a common fraction of its half-width. Require every date in a lower layer to be at least as old as every date above. Treat shell formation as a proxy for immediate deposition in this comparison. Allowing a delay makes the conflict with C harder to resolve.

| Inputs | Smallest fraction that permits the order | Pair setting the limit |
|---|---:|---|
| All eight | 82.6% | OSL-62 and C24 |
| Sediment alone | 35.4% | OSL-62 and OSL-27 |
| Without OSL-62 | 0% | Midpoints suffice |

Requiring all dates within each layer to coincide leaves the first two results unchanged. Without OSL-62 it raises the third to 66.6%. A single age per layer is a strong assumption for a shelter used over time.

These fractions measure interval widths. They have no confidence interpretation. For a separate illustration, approximate the two critical bars by independent normal distributions with standard deviations equal to half their half-widths. About 3.8% of draws put shell formation before the cover. The figure alone cannot establish normality, shared dating errors, local disturbance or exact correspondence between excavation areas. The calculation gives no probability that the shell moved between layers.

## Reproduction and limits

Run `sh replay_wadiaghar.sh` here with curl, uv and Lean via elan. The [reader](torfawaz.py) verifies the paper and calibration file. The [analysis](wadiaghar.py) reads the dark horizontal bars from the embedded figure at 19 pixels per thousand years. Row names and layers were assigned visually. We use the chart’s common time axis without an additional reference-year shift. These are approximate readings.

Varying the ink threshold moves midpoints by at most 27 years. Against Tor Fawaz Table 4 the largest shell endpoint difference is 64 years rounded up. Against Table 2 the ten luminescence midpoints and half-widths divided by two agree with the reported ages and errors within their half-millennium rounding. This checks the chart scale using Tor Fawaz. It cannot verify the original Wadi Aghar assays.

[Report](wadiaghar.txt) · [tests](test_wadiaghar.py) · [Lean checks](WadiAghar.lean). The tests compare the interval calculation with linear programming on 100 synthetic cases. Lean checks the timing inequalities conditional on rounded bounds. Chart and measurements adapted from [Kadowaki et al., 2022](https://doi.org/10.1007/s41982-021-00107-3), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
