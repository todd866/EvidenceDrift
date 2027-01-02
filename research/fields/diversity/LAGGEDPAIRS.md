# Two observations can beat every simultaneous pair

> **Working mathematical extension · open for review.** AI-assisted, with a separate Gemini enumeration of the useful lags. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new).

**In a six-oscillator example, every simultaneous pair has the same distribution in two configurations. Delaying one reading by one eighth of a cycle distinguishes them perfectly.** The claim requires a known relative delay, the same system at both readings and noiseless sensors. It illustrates how a study design can change the information available at fixed measurement count.

## Which pairs carry the relationship?

Start with Todd's [RayBeat example](https://github.com/todd866/workshop/blob/bcbe4f47ce39b5a9291aa03b385054b29b44d186/checks/shared-clocks/CLOCK_RAY_BEAT.md). Draw a uniform slot t from 0 to 15. Write its binary digits as a,b,c,d, most significant first. The six readings are (a, b, c, a⊕b, b⊕c⊕q, c⊕d), with ⊕ denoting addition modulo two. The configuration bit q is fixed. Time repeats after 16 slots.

The second reading b changes every four slots. Moving forward two slots toggles b exactly when c is one. Hence reading 5 now, XOR reading 2 two slots later, equals q. The [enumeration](laggedpairs.txt) checks all 480 ordered distinct pairs and delays. Only the two orders of channels 2 and 5 separate the configurations perfectly, at delays 2, 6, 10 and 14. Some orders and delays require inverting the answer.

| Actual delay for 5 then 2 | Correct using the two-slot decoder |
|---|---:|
| 0 or 4 slots | 50% |
| 1 or 3 slots | 75% |
| 2 slots | 100% |

At a fixed one-slot error, nine independent uniform starts give 95.1% correct by majority vote. Repeating the same phase nine times still gives 75%. This distinction between elapsed time and fresh attempts also appears in [RegistrationHorizon](https://github.com/todd866/coherence-time-biosystems/blob/c426dd8fd565ecc9eba1287250b8c1b9d1336ed2/formal/RegistrationHorizon.lean).

## What survives aggregation?

A simultaneous triple also works. Channels 2, 3 and 5 have parity q on every trial. Even when the rows have been discarded, add their three exact column totals modulo two. If the columns cover the same n trials, the result is n × q modulo two. Every odd sample size reveals q perfectly. With two independent starts the best equal-prior decision using just these totals is 62.5% correct. With 32 it is about 54.4%. This parity effect depends on exact integer totals and shared trials. It need not survive rounding, missing records or measurement error.

Thus a claim of invisibility to a single simultaneous pair does not cover the joint fluctuations of several summaries on the same sample. Whether aggregation conceals or preserves the relation depends on precisely what was retained.

## Translation to study design

In a study of conflict and cooperation around a seasonal resource, the same frequency of sharing and conflict could reflect aid after a dispute, conflict following a failed transfer or a shared response to shortage. Preserve event order, group membership and the resource cycle. Compare candidate delays against simultaneous and time-shuffled controls on new groups. Time order can distinguish candidate histories without establishing causation. The oscillator example does not imply parity rules in social behaviour. [A dog behaviour and injury audit](BITECOUNTS.md) illustrates a separate failure mode when different outcomes are treated as interchangeable.

Run `sh replay_laggedpairs.sh` here with Python 3, curl, sha256sum and elan. [Replay](replay_laggedpairs.sh) checks [enumeration](laggedpairs.py), [tests](test_laggedpairs.py), the companion table audit and [Lean](LaggedPairs.lean). Lean verifies the delayed decoder, the aggregate identity for arbitrary slot lists and one arithmetic bound. The exhaustive lag search and equal-prior decision rates are Python calculations.
