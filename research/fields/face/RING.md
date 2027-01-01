# Do wider faces predict fewer knockout losses?

[How timing changes the record of tactics, and what predicts wins for unseen pairs](REMATCH.md)

> **Working analysis · open for review.** AI-assisted reanalysis of an open contest archive. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Facial%20ratios%20and%20stoppages). Independent checks of inclusion and dependence across bouts would help.

One way to earn standing in public fights is to win. Another is to survive a hard blow and come back. A society could reward both. The distinction matters for a history in which [organised contests](CONTESTS.md) helped maintain facial reinforcement even after weapons changed lethal conflict.

In this archive the clearest association with winning comes from a manually measured ratio of face width to facial height using the eyebrow landmark. **Fewer knockout losses account for about half the estimated win advantage. Fewer losses by decision or submission account for the rest.** The automated version gives little sign of a win advantage. None of the four measurements clearly separates resistance to blows from other ways to win.

## Both opponents count

The [published study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9544882/) reports no clear association with individual victories in Study 3 and a more consistent link with grappling accuracy. I asked a different question of its [open data](https://osf.io/scde7/). For every appearance, what fraction of bouts end in a knockout or technical knockout loss? Restricting the denominator to losses would discard fights where a fighter won before the opponent could land a decisive blow.

I find 1,365 of 4,566 rows with all four ratios for both opponents, two fewer than the stated 1,367. I have no explanation for this small difference. Excluding 116 without one of the three method codes leaves 617 decisions, 425 knockout or technical knockout finishes and 207 submissions. The 1,249 bouts involve 498 distinct participant keys. Knockout or technical knockout losses account for 17.01% of appearances.

Each row below describes a one standard deviation increase in the indicated ratio, keeping the opponent's ratio and both fighters' age, height, reach and weight fixed. Values are percentage point differences with approximate 95% intervals. Each measurement gets a separate linear probability model.

| Landmark and method | Win | Lose by knockout or technical knockout | Lose another way |
|---|---:|---:|---:|
| Eyebrow, manual | +2.64 [0.75, 4.54] | −1.23 [−3.02, 0.56] | −1.41 [−3.36, 0.53] |
| Eyelid, manual | +2.14 [0.09, 4.20] | −1.21 [−3.03, 0.62] | −0.94 [−2.99, 1.11] |
| Eyebrow, automated | +0.26 [−1.72, 2.25] | −0.51 [−2.44, 1.41] | +0.25 [−1.73, 2.23] |
| Eyelid, automated | +0.52 [−1.53, 2.56] | −0.55 [−2.38, 1.28] | +0.03 [−1.84, 1.90] |

The three coefficients must sum to zero before rounding because the outcomes exhaust the possibilities. The split describes the fitted association. Neither component is estimated precisely enough to assign a specific share to protection.

## Which results travel across choices?

* With just the two eyebrow ratios measured by hand, the knockout loss estimate is −0.26 points. Adding body dimensions and ages moves it to −1.23. Adding red versus blue corner moves it to −1.26.
* Removing bouts in which either manual eyebrow ratio lies over three standard deviations from the mean leaves 1,232 bouts. The adjusted win estimate falls to +1.96 [−0.20, 4.11]. Including all 1,365 face-complete contests regardless of method gives +3.03 [1.31, 4.75].
* The original analysis used mixed models. Here each appearance has equal weight, so frequent competitors matter more. The model allows dependence for shared participants when estimating uncertainty but leaves skill, selection into repeated competition and matchmaking in the association. The estimates are exploratory, with no multiple-testing adjustment. The difference from the published win result merits comparison of specifications. It does not establish a mistake.

## Could some fighters simply get hit less often?

For 833 bouts with action counts the manual eyebrow estimate is **0.87 fewer significant strikes received** per standard deviation [−2.41, +0.67]. The automated eyelid estimate points the other way at +1.22 [−0.21, +2.65]. The manual eyebrow estimate for takedowns landed is +0.12 [−0.01, +0.24]. Counts and accuracy answer different questions.

These totals include strikes away from the head. An early stoppage shortens the time available to accumulate strikes. Dividing knockouts by strikes or controlling for final strike count could make a fighter stopped early look unusually vulnerable by construction. A technical knockout need not involve loss of consciousness. A protective rim might save an eye without changing the result of a bout. The photographs give no bony projection or wall thickness.

I would keep two histories in play. A build or style suited to control and grappling can produce victories across several routes. Local protection could also reduce injuries on the subset of contacts where the rim intervenes. The informative bridge to [contact simulations](CONTACTMAP.md) is a time-ordered record of impacts by location, with eye injury and stoppage recorded separately. [Sparring video](SPARRING.md) already illustrates the importance of counting contacts that leave no injury.

## Reproduce

Run `sh replay_ring.sh` with curl, sha256sum, uv and elan. The [replay](replay_ring.sh) checks a temporary download against its hash and compares [aggregate results](ring.txt). The [code](ring.py) checks winners against corner assignments and uses two perspectives per bout. For a slope, sum its observation-level influence values within each participant and square the sums. Add those squares, then subtract the analogous sum for unordered pairs so rematches and both perspectives count once. This allows dependence whenever observations share a fighter and assumes independence across disjoint pairs. Intervals use 1.96 standard errors without small-sample correction. The [test](test_ring.py) compares that calculation with direct enumeration. [Lean](Ring.lean) checks the overlap counting rule and the zero-sum identity in integer units. Neither check validates the historical interpretation.
