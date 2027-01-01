# How secure is the winter signal on the Cape coast?

> **Working reanalysis · open for review.** AI-assisted check of the known-month shells and archaeological counts in [Loftus and colleagues](https://doi.org/10.1016/j.jhevol.2018.12.009). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20shell%20calibration). Unrounded measurements, the boundary rule and the February assignment would help most.

[A separate check](SEALVISITS.md) asks how precisely bones of young seals can date coastal visits.

**All three Klasies contexts contain shells classified as winter. Four changes in a direction seen in the modern calibration would remove winter from all three.** By contrast, the later Pinnacle Point group has nine winter labels and the earlier group has none. Keeping the published season table intact, the later winter excess survives until all nine are changed under the same restricted error model.

These are counts of changes needed to alter a conclusion. They do not estimate how many labels are wrong.

## What happened when the month was known?

I matched all ten modern Mossel Bay rows of [Table 1 in the archived PDF](https://nora.nerc.ac.uk/id/eprint/522049/1/Loftus_etal_postreview.pdf#page=12) against the [Cambridge manuscript](https://www.repository.cam.ac.uk/handle/1810/288504). The two copies agree. The printed quarterly reconstruction gets seven right and the separate half-year procedure gets eight right.

| Actual season | Number collected | Quarterly labels |
|---|---:|---|
| Spring | 1 | 1 spring |
| Summer | 4 | 3 summer, 1 autumn |
| Autumn | 3 | 1 autumn, 2 winter |
| Winter | 2 | 2 winter |

The two winter specimens were correctly identified, yet only two of the four winter labels came from winter. The distinction matters when reconstructing a calendar from labels alone. These ten examples cover nine collection months with two specimens from January. Neither that mix nor the modern temperature history need resemble the archaeological sample.

There is a reproducibility issue. The paper describes dividing the middle isotope range by the direction of temperature change. February's edge value of −0.07‰ falls inside that range and its trajectory is marked warming. The stated rule gives spring, while the row says autumn. Either misses summer. March lies at the printed −0.35‰ boundary. Putting the tie in the middle range reproduces March and yields seven correct overall. Giving it to summer yields six. Rounding or additional judgement could matter. Agreement on the overall score conceals the February difference.

## What changes at Klasies?

For a stress test I allow each archaeological autumn label to have come from summer and each winter label from autumn. A specimen can move only once. This follows the printed modern errors in reverse. Other errors remain possible.

| Context, approximate age | Shells | Winter labels | Fewest changes to lose any season |
|---|---:|---:|---:|
| MSA I, 115–120 ka | 6 | 1 | 1 |
| MSA II lower, 90–95 ka | 12 | 2 | 2 |
| MSA II upper, 80–85 ka | 12 | 1 | 1 |

Under those moves each layer retains at least three seasons. Allowing spring labels to come from summer too, as suggested by the literal reading of February, reduces the floor to two. The layers bracket different periods. Even perfect labels would leave the timing of individual years and the identity of visiting households unknown.

## What happens when several snails arrive together?

At Pinnacle Point 5–6 the earlier layers LBSR and ALBS have more autumn labels proportionally. The later SADBS and OBS1 layers have more winter labels. Using the [trip bounds](SHORESEASON.md), I minimised the number of season changes needed to erase each direction separately, including ties. Each trip is confined to one layer and season. The cap counts sampled specimens per represented trip.

| Cap | Autumn, printed layers | Winter, printed layers | Autumn, two shells moved | Winter, two shells moved |
|---|---:|---:|---:|---:|
| 1 | 7 | 9 | 7 | 4 |
| 2 | 5 | 9 | 3 | 1 |
| 3 | 3 | 9 | 2 | 0 |
| No cap | 1 | 9 | 0 | 0 |

The last two columns allow the [two-shell discrepancy](SEASONS.md) between Tables 2 and 3 to be resolved by moving two specimens from SADBS to ALBS before changing labels. The move itself is excluded from the cost. No isotope corrections are recalculated. The zeroes show where an allocation of trips alone can remove the contrast after that move.

At one specimen per trip it takes eleven label changes to erase both directions together with the printed layers. After moving two winter shells, eight suffice. Change four early autumn labels to summer and four late winter labels to autumn. The early group now has four autumn and two winter among thirteen, the late group seven autumn and three winter among twenty. Both comparisons reverse, the winter difference by just 1/260.

A crew could return across much of the year while avoiding the coldest water. A winter label alone gives limited reason to put people in that water, much less to infer prolonged immersion. The earlier evidence for repeated coastal use remains compatible with several schedules of collecting, teaching and sharing food.

## Reproduce

Run `sh replay_shellclock.sh` here with curl, uv and Lean 4.36.0. [Replay](replay_shellclock.sh) · [enumeration](shellclock.py) · [results](shellclock.txt) · [tests](test_shellclock.py) · [Lean](ShellClock.lean). Lean verifies the eight-change lower bound after a two-shell transfer under the stated directional constraints and checks the example. The analysis uses two hash-checked copies of the accepted manuscript. The [individual archaeological workbook](https://doi.org/10.17632/b9mr2chsgs.1) remains unverified. Applying modern error directions across sites and periods is a sensitivity assumption.
