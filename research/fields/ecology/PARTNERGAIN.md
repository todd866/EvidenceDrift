# Did choosing a generous partner pay?

> **Working reanalysis · open for review.** AI-assisted analysis of published experimental data. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Partner%20choice%20returns). Especially useful would be the scoring rule for unequal donations and confirmation of which session version entered the choice tally.

A family deciding which crew to join could learn something from how each crew shares its catch. Joining the most generous crew might also mean contributing more work or supplies. We need to count both sides of the exchange to understand why someone would pay attention in the first place.

**In two laboratory studies combined, choosers received 1.25 extra lab dollars per decision relative to a coin flip between their candidates, holding offers fixed.** Compared with the separate condition where participants saw donations but partners were assigned randomly, choosers ended up only 0.17 lab dollars ahead on average. They gave more themselves. The two comparisons answer different questions.

## A rare chance to observe the alternative

In [Barclay and Barker (2020), studies 3 and 4](https://doi.org/10.1016/j.jenvp.2020.101441), two candidates could donate to an environmental charity. A third player could subsequently exchange money with one of them. Each side started that exchange with 10 lab dollars. The experimenter doubled transfers. Both candidates recorded how much they would give if paired, even though only one offer would be implemented. The same people experienced all three conditions with different groups. There were 12 sessions of nine participants and 36 receiver decisions per condition.

If the selected candidate offers 6 and the other offers 4, the receiver gets 12. A fair draw would give 10 in expectation. The gain of 2 equals the difference between offers. Summing selected offers and subtracting the sum of unselected offers therefore recovers the aggregate gain even without knowing which two candidates competed. It says nothing about how offers would change if random matching were announced in advance.

| Mean per receiver in lab dollars | Expected receipts from fair draw | Actual receipts minus draw | Receiver gave | Receiver ended with |
|---|---:|---:|---:|---:|
| Random, donations hidden | 7.361 | +0.611 | 4.182 | 13.790 |
| Random, donations visible | 7.458 | +0.458 | 4.404 | 13.513 |
| Choice, donations visible | 8.056 | +1.250 | 5.626 | 13.679 |

Each final balance equals 10 plus the first two columns minus the third, up to rounding. Moving from visible random assignment to visible choice, the available pool added 0.597, the realised selection increment rose by 0.792 and the receiver gave an extra 1.222. The difference in balances was +0.167. Against hidden random assignment it was −0.111. Chance produced positive increments in both random conditions. The 1.25 within choice cannot all be credited to superior judgement.

The choice increment was **−0.333 in study 3 and +2.833 in study 4**. Recruitment framing differed. Six sessions per study cannot disentangle framing, composition and chance. Nine sessions had positive increments. Omitting any one session left a pooled increment between 0.848 and 1.667. This sensitivity check is descriptive. Decisions within sessions share conditions, and deleting one session leaves both studies represented.

## A discrepancy in who was chosen

The [article, section 4.2.3](https://doi.org/10.1016/j.jenvp.2020.101441) and [supplement, pages 11 and 23–24](https://osf.io/download/5ef2c3c176ebd8028dcd8e14/) imply seven ties and one choice of the lower donor. **The archived workbook requires at least three choices of the lower donor** under the following reading.

Use the charity amount and selection flag from each choice block. Within each nine-person session, count rejected candidates donating at least a given threshold. Each needs a different selected candidate donating at least as much to avoid a lower-donor choice. Any excess forces that many lower choices. Taking the largest excess over whole-dollar thresholds per session and summing gives three. This argument allows any pairing within sessions.

I also enumerated every matching of selected to unselected candidates within each session and combined their counts across sessions. Requiring one A and one B in each pair permits 22–31 choices of the higher donor out of 36, counting ties separately. The selected candidate would transfer more than the alternative in 16–21 decisions and less in 8–13. Allowing any pairing still rules out the published combination of seven ties and one lower choice. These ranges allow pairings that other design details could exclude. No individual choice is reconstructed here.

The candidate correlations between charity and partner transfers reproduce at 0.590, 0.653 and 0.493 in table order. Selected offers reconcile with receiver records in every session, including the joint charity and transfer amounts in the choice condition. The methods mention a replacement session after a recording problem. I cannot tell whether data versions, coding or another issue explain the disagreement. The payoff calculation uses the archived selections and does not require the published choice tally.

## What travels to an ancient landing?

[Fish transfers](FISHBREADTH.md) can extend access beyond what a household harvests. Here the charity gift went to a third party, yet an observer could use it when selecting a partner. Together they suggest tracking three distinct flows on a coast. Who saw a distribution? Who gained access to the next trip? What did membership cost? A crew's generosity could attract helpers who then make larger catches possible. A small immediate gain to a helper could coexist with substantial benefits from reliable access across seasons. These one-shot monetary exchanges measure neither long-run insurance nor the origin of communication.

## Reproduction

Run `sh replay_partnergain.sh` here with curl, uv and elan. An optional first argument accepts the absolute path to the [studies 3–4 workbook](https://osf.io/download/5ef2c0936598280273cf493b/) from the [authors' archive](https://osf.io/3agx5/). The [analysis](partnergain.py) verifies the SHA-256 digest, uses cached cell values and checks session structure and payment identities. It outputs [aggregates](partnergain.txt) only. The oracle total is the sum of absolute offer differences in lab cents, the gain over a fair draw if every higher transfer were known in advance. [Tests](test_partnergain.py) check matching, pooling and coin arithmetic. [Lean](PartnerGain.lean) checks the monetary identities and threshold inequality given the counting premises. It does not check the workbook. [Replay script](replay_partnergain.sh).
