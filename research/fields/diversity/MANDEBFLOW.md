# Could people make the return journey across the southern Red Sea?

> **Working source audit and simulation · open for review.** AI-assisted check of a published drift table and a separate experiment on coordinated travel. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Red%20Sea%20return). The most useful additions would be dated local channel profiles and a current field for the same shoreline.

[Could local carriers keep shipments moving?](MANDEBRELAY.md)

**A route with shorter individual crossings can take longer to repeat.** In one scenario the six-leg chain takes at least 63 hours out and back, compared with 38 hours for four legs. Both estimates depend strongly on when neighbouring channels change direction. The result changes if travellers can sustain a different speed or spend longer on the water.

## What the published drift experiment counts

[Sea-level change, palaeotidal modelling and hominin dispersals](https://www.sciencedirect.com/science/article/pii/S027737912200350X) models a **21 ka** landscape. The authors simulate eight tidal constituents, release passive particles and count approaches within 500 m of the opposite coast. Section 3.3 and Table 2 give 13 releases of 100 particles per site.

| Calculation from Table 2 | Site 1 | Site 2 |
|---|---:|---:|
| Approaches within 500 m | 213/1,300 | 149/1,300 |
| Share | 16.38% | 11.46% |
| Highest single release | 34/100 | 20/100 |
| Mean days, equal weight per release | 3.88 | 3.80 |
| Mean days, weighted by successful particles | 3.83 | 3.60 |

The overall rates closely match the paper. Its 3.9 and 3.8 days follow from giving each release equal weight. Weighting by count instead estimates the mean for a successful particle, using rounded printed means. The difference matters when a fast release supplies many successes.

**The conclusion's 32% maximum is hard to reconcile with the table.** Release 498 gives 34 and 8 approaches. The peak pooled result is 42/200 (21%). Every printed row total adds up. Site 3 had no successes. Neither the per-site nor pooled maximum yields 32% from these rows. The trajectories would help resolve this discrepancy. A near approach does not demonstrate a landing. The authors also discuss directed travel, which could work where drift fails.

## A separate 55 ka experiment

We reuse the fixed endpoints from the [island reconstruction](MANDEBGAP.md). What happens if the same party must return along the same route? We give it a 0.5 m/s speed through water, the illustrative powered speed in the paper. We impose a single reversing current peaking at 0.5 m/s, toward 30° west of north and back, with a 12.42-hour period. The paper reports shallow flows around 0.1–0.5 m/s in its different landscape. Our timing and axis are scenarios. We have no measured tide for these legs.

| Route each way | Gaps combined | Island walking | Outward alone | Out and back |
|---|---:|---:|---:|---:|
| Six legs | 14.78 km | 23.68 km | 25.63 h | 62.68 h |
| Four legs | 14.11 km | 29.77 km | 14.86 h | 38.17 h |
| Direct | 8.08 km | 0 | No schedule | No schedule |

Times are minima over launch phases with at most four hours of optional waiting per stop, three hours per water leg, 4 km/h on land and one hour for turnaround plus optional waiting. Island walking connects successive landings by shortest paths along dry grid edges. This grid can lengthen diagonal paths. We ignore terrain difficulty, rest, daylight, carrying costs and weather. Comparing these fixed routes leaves open whether different landing points could do better.

![Round-trip schedules by permitted wait and initial tide phase. The six-leg schedule needs more flexibility in the common-phase example.](mandebflow.png)

Allow just two hours of extra waiting at each stop. The six-leg itinerary admits outward trips at 6 of 300 starting phases and independently admits homeward trips at 8. **None fit together.** The four-leg chain permits 53 round-trip starting phases. The six-leg result persists at 150 and 600 bins. These are counts of schedules under prescribed rules. They give no historical success probability.

### How fragile is this result?

* Offset each leg's current by up to about an hour in either direction, keeping its local phase the same on return. In 63 of 128 seeded scenarios the six-leg party can now return under the two-hour waiting cap. All 128 four-leg cases permit returns. With offsets up to about three hours those counts become 125 and 124. Independent phase shifts are stress tests, with no assigned oceanographic likelihood.
* At 0.75 m/s through water, the six-leg route permits a 26-hour round trip without optional waits. At 0.35 m/s the base tide prevents completion even with a full period of waiting per stop. In still water at 0.5 m/s the shortest round trip takes about 30 hours.
* The same party returning is only one form of exchange. Local carriers could pass goods along, store them or wait for another group. The timing constraint would then move from a traveller's endurance to the availability of people, provisions and agreed meeting places. This is one way a coast could support specialisation even if a single crossing needed little equipment. Evidence of movement alone cannot distinguish such arrangements from one-way dispersal.

## Reproduce

Run `sh replay_mandebflow.sh` here with curl, uv and elan. The [calculation](mandebflow.py) uses hand-entered Table 2 summaries and the earlier [hashed relief and sea levels](tihama.py). See [full results](mandebflow.txt) and [tests](test_mandebflow.py). The replay checks row totals, numerical results, chart and proof. It cannot verify the transcription against particle trajectories.

Each step uses the current at its midpoint. To hold a straight track the traveller cancels cross-flow using part of the available speed. The remaining forward speed is the square root of speed squared minus cross-flow squared, plus the along-track current. Impossible compensation or nonpositive progress rules out that launch. The model excludes drifting off track, reversing and waiting afloat. Times round up to a bin, and caps round down. A backwards calculation chooses the shortest remaining itinerary for each departure phase over all allowed waits. Tests compare it with exhaustive enumeration on a small example and check the half-cycle reversal symmetry. [Lean](MandebFlow.lean) proves that extra allowed waiting preserves an existing connection and gives a counterexample to joining independent windows. It makes no claim about ancient behaviour.
