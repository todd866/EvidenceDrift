# What is it worth to stay and watch a food request?

> **Working reanalysis · open for review.** AI-assisted sensitivity analysis of [Samuni and colleagues](https://www.nature.com/articles/s42003-018-0142-3). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Watching%20food%20requests). Observations of who could see each handoff would help most.

[A bonobo experiment](BONCHOICE.md) asks whom a witness approaches after seeing a transfer interrupted.

A chimpanzee arrives after a hunt and sees another animal asking for meat. If the witness wants to know who helped hunt, the most informative part of the encounter may come at the end. Walking away early can change what an empty hand means.

In Taï Forest, 97% of hunters who begged received meat, compared with 70% of bystanders who begged. Given a **known unsuccessful request**, the odds that the requester was a bystander rather than a hunter multiply by 0.30/0.03 = 10. A witness who sees half the successful transfers gets a multiplier of only **1.26** when it sees no handoff.

## When could the inference reverse?

Condition on seeing the request, with the published success rates assumed to apply to that subset. Let h and b be the probabilities of noticing an actual transfer to a hunter and bystander respectively. Assume no false sightings. The multiplier on prior bystander-to-hunter odds after seeing no handoff is

    (1 − 0.70 b) / (1 − 0.97 h).

If hunters get served out of sight more often, an apparent failure can favour the hunter. That happens when h is below 70/97 of b. For instance, detection of 60% for hunters and 90% for bystanders gives 0.885. The same calculation applies to an observer coding partial footage.

I ran the [54 possible pooled tables](TAISHARE.md) for the two reported sample sizes under nearest percentage rounding. These are alternatives, with repeated individuals and hunts. The paper's other summaries do not all fit one table. If the rates are averages over hunts, the pooled reconstruction may be inapplicable.

| Equal detection of real transfers | Multiplier after no visible share | Expected loss saved per request |
|---|---:|---:|
| 50% | 1.25–1.27 | 0–0.073 |
| 90% | 2.80–3.04 | 0.125–0.154 |

Doubling the odds takes 79.8–81.4% detection and multiplying them fivefold takes 95.8–97.0%. The reversal in the unequal example survives [wider rounding bands](missedshare.txt).

For the last column, imagine deciding whom to credit for work. Missing a hunter costs two units and crediting a bystander costs one. Take the cheaper guess separately after each observed outcome and compare with the cheapest constant guess. Raising visibility from 50% to 90% is worth at least 0.052 units per request across these tables, before any cost of staying. The costs, visibility and decision are illustrative. No individual cognition or intentional display was measured here.

## The resource and the audience

A food holder can feed a partner and simultaneously change what others believe about the pair. If later access depends on remembered contributions, the location of distribution, the ability to keep watching and who gets to interrupt matter politically. A secluded handoff could sustain a relationship while leaving bystanders ignorant. A public one might help people maintain obligations across long absences, including [rights held by people ashore](ABSENTSHARE.md). Kinship, coercion and opportunities to take food could all shape the same sequence.

An informative primate record would follow the witness from before the hunt through its next choice of partner. Separate witnesses who saw the work from late arrivals, record view interruptions and displacement, and compare the same witness and requester across occasions. A request followed by taking food, a gift, and a refusal all deserve separate codes. [An experiment with unfamiliar donors](WITNESS.md) illustrates why even confirmed attention need not produce a common response. At [Klasies River](SEALVISITS.md) even abundant food remains leave the audience almost entirely unknown.

## Reproduce

Run `python3 -B missedshare.py` here for the [calculation](missedshare.py). Run `sh replay_taishare.sh` for the upstream source check and `sh replay_sealvisits.sh` for both reports and tests. [Lean](SealVisits.lean) checks the fixed-rate inequalities in thousandths. At equal visibility the first thousandth that doubles the odds is 807.
