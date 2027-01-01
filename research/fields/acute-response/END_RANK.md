# What does an antidepressant win mean?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FEND_RANK.md). Please use public evidence only.

Amitriptyline beats fluoxetine for response in a reconstruction of a head-to-head network. Fluoxetine beats amitriptyline for avoiding withdrawal due to adverse events. Both calls survive requiring a 95% interval that excludes equal odds. But the response advantage rests largely on indirect comparisons, while the withdrawal disadvantage is clearest in trials that actually compared them.

## Ten trials that compared the drugs directly

These ten study IDs include 369 amitriptyline and 357 fluoxetine assignments. Odds ratios below compare amitriptyline with fluoxetine. Higher means more of the stated event. The indirect fit excludes all ten trials. Each fit estimates heterogeneity separately.

| Event | Direct only, OR (95% interval) | Indirect only | Combined |
|---|---:|---:|---:|
| Response | 1.09 (0.79–1.49) | 1.38 (1.10–1.73) | 1.28 (1.06–1.54) |
| Withdrawal due to adverse events | 3.21 (1.87–5.51) | 1.09 (0.79–1.51) | 1.46 (1.09–1.95) |

The response estimates are statistically compatible (approximate difference z = −1.20). The withdrawal estimates diverge (z = 3.36). We selected this example after screening 153 pairs. Four of the ten IDs have imputed response counts.

**The original investigators reported this problem.** Their [head-to-head split](https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf#page=225) gives adverse-event withdrawal odds ratios of 2.92 directly and 1.18 indirectly after reversing the published orientation (nominal p = 0.005). The [global inconsistency tests](https://rcastoragev2.blob.core.windows.net/8ad9d9b084fd047cabeced50bc3d49f9/mmc1.pdf#page=139) give p = 0.0034 for head-to-head and 0.0008 for all trials on that endpoint. The corresponding head-to-head response test gives p = 0.3182. Different trial mixes and models can produce different estimates. These tests do not identify the cause.

### Did more people both respond and stay?

Weighting each direct trial by its combined size and using the same weights for both arms gives amitriptyline 1.9 percentage points more response, 8.7 points more withdrawal and 10.9 points more adverse-event withdrawal. The last difference exceeds the total because other exits offset it.

The workbook lacks the joint counts. With a shared roster and time window, R responses and D withdrawals among N assignments permit between max(0,R−D) and min(R,N−D) responses without withdrawal. Applying that within arms gives an amitriptyline advantage anywhere from **−21.4 to +20.5 percentage points**. Even assuming response is no more frequent among those leaving than among those staying gives −11.0 to +10.2 points. These are logical bounds conditional on the entered margins, including imputed counts. Actual missing-data rules could narrow them. They exclude sampling uncertainty.

## Holding the study set fixed

Of [179 matched IDs](ARM_GAP.md), 171 have numeric remission counts throughout, 163 all withdrawals and 146 adverse-event withdrawals. Of 136 with all four, one has no withdrawals in either arm. Removing it leaves 135 IDs with 26,053 summed assignments across 18 drugs. [Two IDs overlap](C1763.md). The workbook flags at least one response count as imputed in 30 IDs and at least one remission count in 57. Excluding the latter loses nefazodone entirely.

| Outcome favoured | Leader by net wins | Pairs with a preference out of 153 |
|---|---|---:|
| More responses | Vortioxetine | 37 |
| More remissions | Bupropion | 33 |
| Fewer withdrawals | Vortioxetine | 59 |
| Fewer withdrawals attributed to adverse events | Agomelatine | 77 |

Only ten pairs favour the same drug across all four outcomes. Another 44 tie throughout. Just two pairs favour opposite drugs on different outcomes. The second, amitriptyline versus citalopram, has no direct trial here. Changing response to remission changes 34 calls, all between preference and tie. The rankings are particularly thin for vortioxetine (one study) and bupropion (three). Dropping ID 279 makes agomelatine and escitalopram joint leaders for adverse-event withdrawals.

[Analysis code](endrank.py) links the [workbook](https://doi.org/10.17632/83rthbp8ys.2) to the [tutorial reconstruction](RANK_TRIAL.md), rounds pooled fractional event counts and refits each outcome using randomised denominators. The same 1.25 preference rule is a controlled comparison. Its clinical value need not be equal across endpoints. At thresholds 1.10 through 1.50 tested here, zero to eight pairs show opposing preferences. The [2018 review](https://pubmed.ncbi.nlm.nih.gov/29477251/) distinguishes these outcomes. These rankings are our sensitivity analysis, with no inference about which treatment a patient should choose.
