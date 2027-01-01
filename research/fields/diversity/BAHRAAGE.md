# Were Gulf potters and boat users contemporaries?

> **Working reanalysis · open for review.** AI-assisted check of published calendar ranges. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Bahra%20chronology). The original calibration commands or a documented reason for different shell corrections would help resolve this.

[How closely do the Kuwait contexts overlap with fruit use on Dalma Island?](DALMA.md)

**Overlap between activity at Bahra 1 and H3 in Kuwait remains plausible even if we set aside every shell.** Its timing matters because [local pottery production](BAHRA.md) and [seagoing boats](https://doi.org/10.1017/S0003598X0009325X) together could support repeated exchange. The available dates come from archaeological contexts. They cannot place a specific potter aboard a boat or establish that two households met.

## Why revisit the shells?

The [published supplement](https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS0003598X25000134/resource/name/S0003598X25000134sup001.docx) to the [excavation study](https://doi.org/10.15184/aqy.2025.13) specifies Marine13 with a local reservoir correction of 230 ± 65 radiocarbon years for shell. Marine organisms can take up carbon of a different apparent age from the atmosphere. The marine curve models the general effect. The local adjustment, ΔR, accounts for regional differences.

Two shells in Table S2 both measure 6830 ± 40 radiocarbon years BP. The table gives **5335–4976 BC** for Poz-112732 and **5474–5314 BC** for Poz-112731. One row names the species and one simply says marine shell. For the same input, curve, offset and independent calibration rule, the endpoints must agree. Rounding cannot account for 338 years at the younger end.

![Published ranges for two identical radiocarbon measurements over two calibration curves, then Bahra charcoal and three H3 ash contexts](bahraage.png)

I recalculated all 33 shells in table order. The single charcoal entry separates the two sets.

| Shell rows | Both endpoints within 3 years using stated ΔR | Both within 3 years using ΔR = 0 with zero local uncertainty |
|---|---:|---:|
| First 18 | 18 | 0 |
| Final 15 | 0 | 15 |

The largest endpoint discrepancy under the closer setting is two years. Applying only the uncertainty or only the 230-year offset matches neither set at this tolerance. The split is a property of the published numbers. It cannot tell us whether the cause was a setting, a table assembly issue or a deliberate distinction between samples. Several identified shells of the same species occur in both sets.

**The printed shell limits span 5742–4849 BC.** The accompanying prose ends at 4890 BC, but Poz-112634 extends to 4849 BC. Applying the stated correction uniformly gives outer limits of about **5628–4850 BC**. The oldest limit moves 114 years later. None of these limits estimates the start or end of occupation.

## A check without marine shells

Bahra has one charcoal determination of 6240 ± 40 BP. Table S1 lists five H3 ash contexts. Two date much later. For the three older contexts, I calculated the fraction of independent pairs of calibrated dates falling within 100 calendar years of one another.

| H3 conventional age BP | Bahra charcoal, IntCal13 | Bahra charcoal, IntCal20 | Random Bahra shell, stated correction | Random Bahra shell, mixed settings |
|---|---:|---:|---:|---:|
| 6135 ± 50 | 41% | 43% | 40% | 23% |
| 6160 ± 40 | 50% | 52% | 46% | 26% |
| 6480 ± 45 | 5% | 5% | 15% | 38% |

The shell columns give each sample equal weight and use IntCal13 for H3. The mixed calculation uses the two settings that reproduce the table. Which H3 context looks closest changes. The charcoal comparison independently favours the two younger of these three contexts. Tightening the window to 25 years reduces the IntCal13 charcoal comparisons to 8.8%, 11.4% and 0.07% respectively.

Treating H3 ash as terrestrial material is an assumption. Old wood, redeposition, unknown fuel mixtures, related calibration errors and the absence of a joint stratigraphic model limit the comparison. The shell sample is uneven across sectors. These figures describe date proximity under a model, with no estimate of contact probability or annual activity. The neighbouring communities could have produced and exchanged goods in overlapping centuries. An uninterrupted maritime network extending back to the [Pleistocene population hub](HUBTIME.md) would require separate evidence.

## Reproduce

Run `sh replay_bahraage.sh` here with curl, sha256sum, uv and Lean via elan. The script verifies the supplement and [IntCal curves](https://intcal.org/curves/). The annual grid covers 1800–6500 BC with a uniform calendar prior. At each year I linearly interpolate curve mean and standard deviation, add the local offset to the mean and sum measurement, curve and offset variances. I normalise the Gaussian likelihood across years. Reported envelopes use the outermost years in the highest-density 95.4% set, which may contain gaps. The chart scales each curve to its own peak.

This approximates individual calibrations independently of OxCal. I retained Marine13 because the [local adjustment depends on the curve](https://www.cambridge.org/core/journals/american-antiquity/article/dating-marine-shell-a-guide-for-the-wary-north-american-archaeologist/063B237610397B559D7393A03843A442). [Code](bahraage.py) · [Results and sensitivities](bahraage.txt) · [Tests](test_bahraage.py) · [Lean](BahraAge.lean). Lean checks only the minimum rounding tolerance needed to reconcile the printed endpoints.
