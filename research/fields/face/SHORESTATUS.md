# What would make protection against blows less valuable on a busy shore?

> **Working simulation · open for review.** AI-assisted exploration with invented parameters. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Work%20and%20contest%20exposure). No measurements or genetic variants are assigned to living communities.

A navigator might gain standing by bringing crews home. A successful diver might earn the right to teach. Either achievement could displace a public fight as a way to win respect. Or a valuable landing could attract challengers and fund more contests. The same families might teach children in another harbour, marry inland and compete at home.

These possibilities change how we read a gracile face. Imagine for now that a particular inherited feature protects against blows and carries a small maintenance cost. It might become rarer because it hinders aquatic work. It could also become rarer **with no aquatic disadvantage at all**, if the work changes who gets hit. The effects can coexist in any proportion. In one case below even a complete record of inherited frequencies at every site and date could never separate them.

Actual brow projection involves anatomy and development that this model leaves open. Protection, a cost during [swimming or diving](TRIM.md), and a link between status and impacts each need separate evidence. A skull alone cannot tell us whether someone fought or how their community resolved disputes.

## A history with three places

Two equal-sized ports A and B connect in a chain to an equally large inland community I through B. A teaches maritime work. The extent to which B adopts it can vary independently of the exchange of parents. On Jeju, [UNESCO describes](https://ich.unesco.org/en/RL/culture-of-jeju-haenyeo-women-divers-01068) instruction through families, senior divers, schools and cooperatives with fishing rights. [Bajo genetic comparisons](../diversity/BAJOLINKS.md) illustrate how recent family connections coexist with local differentiation. These observations motivate separate channels. They supply none of the numerical effects.

Begin with a hypothetical protective variant P at 50% everywhere. Both ports practise water work for 120 generations. The work then ceases for 60 generations, as might happen after a shift in the resource or route. At each step 1% of the post-selection pool moves in each direction across each link. People stay in place when work ceases in the sense that there is no evacuation. Ordinary exchange continues.

| History | P at A after 30 generations | After 120 | After 180 | All places after 180 |
|---|---:|---:|---:|---:|
| Direct cost during water work | 46.50% | 38.69% | 50.55% | 55.32% |
| Immediate drop in exposure to blows | 46.50% | 38.69% | 50.55% | 55.32% |
| Slow drop in exposure | 50.46% | 42.81% | 49.79% | 55.34% |
| Half direct cost and half slow drop | 48.48% | 40.73% | 50.16% | 55.32% |
| Work leaves exposure and costs unchanged | 54.49% | 67.26% | 74.65% | 74.65% |
| Work gradually increases exposure | 56.48% | 77.26% | 83.44% | 81.69% |

In the slow decline, protection initially gains at A. Exposure takes time to fall. The initial advantage then turns into a disadvantage. When work ceases, the new customs persist for a while. A late census largely misses that sequence.

**Training at one port changes outcomes at another.** If B never adopts the work, A ends the first 120 generations at 49.02% in the slow case. Full adoption at B brings A to 42.81%. Without family exchange A stays at 40.82% under either arrangement. The assumed rate of exchange is identical across the two training policies within each comparison. With exchange, the neighbours sending parents to A have themselves changed.

## Why some histories coincide exactly

Let x measure work intensity from zero to one. Each generation, a local custom n starts from its previous value and closes a fraction r of the gap to x, starting at zero. Relative exposure to blows is 1 − 0.9 q n. Positive q shifts prestige away from contests by assumption. Negative q allows the opposite response. Exposure is an index and may exceed one. The log relative contribution of P to the next generation is

    s = 0.012 × exposure − 0.006 − c × x

The first term represents the benefit of protection, the second a standing cost, and c the extra cost during water work. Update frequency p to p exp(s) / (1 − p + p exp(s)), then mix with immediate neighbours. The slow rows use r = 0.05. The exposure increase uses q = −0.5 and c = 0.

When r = 1, n equals x. Set c = 0.0108 × (1 − q). For every q between zero and one the same expression remains, s = 0.006 − 0.0108 x. Equal frequencies therefore give equal next frequencies under shared exchange. This remains true if training responds to past frequencies in the same way. The equality comes from assuming linear effects and matching their combined sizes. It gives no reason to expect the coefficients to match in nature.

## How much information does a late sample retain?

I treated the slow social history as a simulated observation and fitted only the direct cost in a second history with constant exposure. I matched the final pooled P frequency by bisection. The fitted cost was 0.0107883 in the main case. The largest local difference was 4.56 percentage points at generation 62 and 1.23 points at generation 180. Giving each port only 5% of the inland recovery weight changed the fitted cost to 0.0100586. The largest remaining local difference at the end rose to 2.54 points.

Across the grid, the table counts fits where every local endpoint differed by less than one percentage point. The last column also requires an earlier difference above two points somewhere.

| Fraction of gap closed each generation | Fits | Close at end | Close at end despite earlier difference |
|---|---:|---:|---:|
| 5% | 54 | 39 | 31 |
| 20% | 54 | 54 | 9 |
| 100% | 54 | 54 | 0 |

These are sensitivity counts with illustrative cutoffs. The grid crosses three adoption rules at B (full, half, or 0.5 × (1.5 − previous local P frequency) during work), exchange of 0%, 1% or 10% per link, multiplication of all log effects by 0.5, 1 or 2, and recovery weights of 0.05 or 1. The fitting target is one pooled endpoint, so matching it is expected. The local and earlier observations were held out. The model omits drift, changes in population size, household sorting, and developmental responses.

## What might survive?

A dated transition in work is especially informative if the older and younger deposits preserve evidence of how people competed. Look for changes in injury patterns alongside changes in access to work, including people who stayed inland. A decline in observed fractures can itself follow better protection or different survival and burial. [Who actually faced the blows](ROLES.md), [what a contest records](REMATCH.md) and [where remains survive](TIDEORDER.md) matter together. A [date for ancestry mixing](../diversity/PORTDATES.md) cannot substitute for the date a custom changed.

Run `sh replay_shorestatus.sh` here with Python 3 and Lean 4.36.0. The [replay](replay_shorestatus.sh) compares [simulation output](shorestatus.txt), runs [tests](test_shorestatus.py) and checks [two Lean identities](ShoreStatus.lean) for the scaled selection score and conservation under exchange. The [simulation](shorestatus.py) computes the histories and fits. Lean does not validate the proposed physiology or social responses.
