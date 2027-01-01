# Which islands matter for a chain of local carriers?

> **Working simulation · open for review.** AI-assisted scheduling experiment on fixed southern Red Sea routes. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Red%20Sea%20relays). All cargo, staffing and waiting rules are hypothetical.

**The islands that shorten the water crossings differ from those that save a crew.** On the six-leg route, islands three and five were important for keeping [individual gaps below 4 km](MANDEBGAP.md). In the schedule below, islands two and four matter most for dividing the work. Number the five intermediate islands in order from Africa to Arabia.

Imagine a load going east every two tidal periods (24.84 hours). Each crew serves one continuous stretch, turns back and must get home before its next pickup. Three crews suffice. Each crosses two channels in each direction. The load arrives after 25.83 hours. The next shipment has already left.

| Where is exchange prohibited? | Minimum crews, one per stretch |
|---|---:|
| Nowhere | 3 |
| Island 1, 3 or 5 individually | 3 |
| Island 2 or 4 individually | 4 |

The crews may still land and walk across a restricted island. Only transferring the load there is forbidden. We tested all 32 divisions of the six crossings, allowing up to two hours of goods storage and two hours of optional waiting per stop. Each result holds at 150, 300 and 600 time bins per tidal period.

The earlier geography experiment removed whole islands as landing options and allowed rerouting. Here we hold the route fixed and change who can pass goods to whom. A community that could refuse an exchange might increase the labour others need to keep moving goods. We cannot infer that anyone controlled these places or that an alternative route was unavailable.

## When does storage help?

Double the frequency to one shipment per 12.42 hours, still assigning just one crew to each stretch. At 300 bins the six-leg route needs all six crews. Immediate handoffs fail even when the recipient can wait with the goods before launching. Permitting delayed pickup at **any one** of the five islands makes the schedule feasible at all three resolutions. The storage location is flexible. This result gives little reason to infer a unique centre controlling storage.

![The goods pass through six crews over almost 26 hours. Each crew returns to its own station before the next pickup.](mandebrelay.png)

The plotted example permits storage everywhere. Delivery takes 25.83 hours and requires 41.69 crew-hours including walking, waits and returns. Each black mark is that crew's next scheduled pickup. The examples describe a repeating pipeline. Several loads may be in transit at once. A deposit can be a cache or custody by others. We omit the labour and risks of guarding it.

At the slower frequency, immediate handoffs already work. Allowing storage reduces duty from 53.28 to 47.78 crew-hours for the fastest three-crew schedule at 300 bins. In this example the goods and carriers can keep different schedules.

## Could the same crews just take turns?

Allow multiple crews on a stretch, rotating at the same pickup phase. A stretch taking 1.4 shipment intervals now needs two crews. Each roster stays assigned to its own stretch. The table gives minimum crews for one shipment per 12.42 hours, with up to two hours of storage and no required recovery beyond getting home.

| Scenario | Six legs, any division | Six legs, through crews | Four legs, any division | Four legs, through crews |
|---|---:|---:|---:|---:|
| Base tide | 6 | No schedule | 4 | 4 |
| Peak current 0.2 m/s | 3 | 3 | 3 | 3 |
| Travel through water 0.75 m/s | 3 | 3 | 3 | 3 |
| Peak current 0.6 m/s | 6 | No schedule | 4 | No schedule |

**Four crews rotating along the entire four-leg route match the best staffing on that route in the base case.** Through crews can also match the six-leg relay when the tide weakens. At the base tide with six hours of required recovery, six rotating crews still suffice on the six-leg route with storage. With immediate transfers, that route takes seven at 300 bins and fails at 600. Treat the exact timing of immediate transfers as unresolved. These are operational constraints under different assumptions, with no estimates of actual human endurance.

## What was counted

We use the [earlier synthetic tide](MANDEBFLOW.md) on the [55 ka geography](MANDEBGAP.md), with a 0.5 m/s peak and 0.5 m/s powered speed, a three-hour water-leg cap, 4 km/h walks and one hour to turn around. The same tide acts everywhere. A receiver picks up at the arrival beach, walks to the next launch and may wait there. Every crew retraces its stretch, including the walk home. The sender deposits on reaching the last beach of its stretch and starts turnaround immediately. Once the load is deposited the receiving crew can act independently. The analysis assumes local crews and equipment are already in place, an exact timetable, instant unloading and intact cargo. It ignores provisioning, daylight, weather, variable phases, fatigue and the cost of founding and maintaining bases. Small changes in those conditions can change rankings.

For each possible stretch we compute the earliest delivery for each pair of pickup and deposit phases plus the earliest return. For fixed phases a later delivery by a whole period cannot improve a repeating schedule. We join stretches backwards, minimising crews, then delivery time, then crew duty for the single-crew cases. A separate calculation minimises rotating roster size. The [Lean proof](MandebRelay.lean) checks when one fewer crew cannot cover a fixed duty and recovery interval. It does not establish historical feasibility.

Run `sh replay_mandebrelay.sh` here with curl, uv and elan. The [replay](replay_mandebrelay.sh) uses the [same hashed relief and sea levels](tihama.py). The [code](mandebrelay.py) prints [results and pickup schedules](mandebrelay.txt) in tide bins. In the first tables each row gives periods per shipment, storage cap in hours, feasible divisions, minimum crews, delivery hours, crew-hours and the last leg of each stretch. The [tests](test_mandebrelay.py) check each handoff and return in the plotted schedule, enumerate waits on a small example and compare the unbroken route with the earlier solver.
