# What keeps a landing peaceful?

> **Working simulation · open for review.** AI-assisted analysis of a hypothetical game. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Landing%20agreements). All payoffs, contact rates and selection effects are invented.

A boat lands with enough food to share. Inland families have little today, but in another season they may have meat when the boats cannot launch. Both camps have reasons to keep an agreement alive. One reason might disappear when the landing becomes easy to defend.

**In the model, better defence first makes sharing sustainable and then removes one reason to share.** At intermediate defence, a breakdown in relations leads to costly raids. With strong defence, even camps that refuse each other food can live peacefully. Both arrangements can leave exactly the same history of blows and inherited traits.

This is one possible history for a connected shore and interior. [Fishing rights and political leadership](RUNS.md) can belong to different people. [Households outside a hunt](../diversity/WHALESHARES.md) can distribute its catch. [Duels, raids and organised war](FEUDS.md) can give different impressions of the same places. These comparisons motivate the distinctions below. They supply none of the numerical values.

## The bargain

In each round there is a 40% chance that one camp has a surplus and the other needs food. Each camp is equally likely to hold that surplus. Otherwise there is no decision. The holder chooses whether to send food while the visitor simultaneously chooses whether to raid. Payoffs below are changes from keeping the catch and leaving peacefully, in holder and visitor order.

| Holder | Visitor leaves peacefully | Visitor raids |
|---|---|---|
| Keeps food | 0, 0 | −6, R |
| Sends food | −2, 4 | −8, R |

The last cell assumes an attempted transfer still costs the holder and brings no extra benefit to a raider. A raid inflicts a loss of six and its net return R falls as defence improves. Keeping food always pays in a single round. Against that choice the visitor raids if R is positive. Repeating these choices is therefore a credible fallback, even after an agreement breaks down.

Both camps promise to share and refrain from raids. Everyone observes departures from the agreement. After one departure they revert permanently to the fallback while the relationship lasts. With effective discount d = 0.75, the value of future cooperation is d × 0.4 / (1 − d) times the average gain per mismatch. The current temptation is the larger of 2 for withholding and R − 4 for raiding. Each camp must prefer compliance in either role.

| Defence | R | Gain per mismatch over fallback | Future value | Largest temptation | Outcome if camps coordinate whenever possible |
|---|---:|---:|---:|---:|---|
| Weak | 6 | 1 | 1.2 | 2 | Raids |
| Intermediate | 2 | 3 | 3.6 | 2 | Sharing |
| Strong | −1 | 1 | 1.2 | 2 | Peace without transfers |

The fallback is always available. The model tests one agreement and assumes people choose it whenever sustainable. Other agreements, enforceable debts, bargaining after arrival or side payments could change the result. The equal endpoint gains follow from setting the weak raid payoff equal to the loss.

Give the sender one unit of standing for sharing, reducing its net cost to one. Strong defence now permits the agreement. But if the shore holds 80% of surpluses, its gain per mismatch is 0.8 × (−1) + 0.2 × 4 = 0. It has no reason to absorb even a one-unit cost today. Unequal habitats can matter as much as the ability to keep outsiders away.

## Changing the assumptions together

I crossed 10 shore ownership probabilities (50–95%), 10 mismatch rates (5–50%) and 10 effective discounts (50–95%), all in five-point steps. With no standing reward and loss six, **410 of 1,000 settings** sustain the agreement only at intermediate defence. Another 34 sustain it at all three levels and 556 at none. Changing the loss to three or nine leaves 204 or 396 intermediate-only settings respectively. These counts describe the chosen grid. They are no estimate of historical prevalence.

Now consider whether obligations follow families that move. Set ordinary discount to 0.9 and let a fraction m of each camp exchange places per generation. Suppose personal commitments lose the same fraction of their continuation value, giving d = 0.9(1 − m). Alternatively, let the office or family retain its obligations through moves, giving d = 0.9. The first rule couples movement and social memory by assumption. In both cases each new relationship starts with the same opportunity to make a pact.

Under intermediate defence, balanced holdings, no reward and loss six, sharing requires d ≥ 5/8. With personal commitments the critical exchange fraction is 11/36. The change between 30% and 31% below is deliberately close to this threshold. A distribution of payoffs across households would likely smooth the transition.

## What might an inherited trait reveal?

Suppose a hypothetical variant protects against some facial impacts and costs a little to carry. Begin at 50% in both equally sized camps. Multiply the odds each generation by exp(s), then exchange fraction m of the resulting pools. Use s = 0.02 × (local contest exposure + raid exposure) − 0.004, with an additional 0.001 cost on shore for water work. Inland contest exposure is 0.35. Shore exposure is 0.05 unless stated otherwise. Raiding adds 0.4 in both camps when the fallback involves attacks. The game is held stable across generations and the trait has no effect on political choices.

| Defence and obligations | Exchange | Sharing | Raid exposure | Variant after 300 generations | With shore remains recovered 1/20 as often |
|---|---:|---|---:|---:|---:|
| Intermediate, personal | 1% | Yes | 0 | 46.43% | 50.25% |
| Intermediate, personal | 30% | Yes | 0 | 46.26% | 46.31% |
| Intermediate, personal | 31% | No | 0.4 | 90.45% | 90.46% |
| Intermediate, retained | 31% | Yes | 0 | 46.26% | 46.31% |
| Strong, personal | 31% | No | 0 | 46.26% | 46.31% |

The final two rows agree at every generation because raid exposure, contests, water work and movement agree. Their transfer histories differ. Raising shore contest exposure to 0.35 in both takes the final pooled frequency to 67.92% in both. The first row shows a different ambiguity. A real decline in the simulated population would look like a small increase after unequal recovery. With the water cost removed and low shore contest exposure, the two peaceful selection scores are exact opposites and the equal-population frequency stays at half.

No known allele or human population is represented here. The [CT load comparison](../face/BROWPAIRS.md) shows why even the sign of a mechanical benefit needs checking. There is no drift, population growth, injury measurement or direct inference from skull shape in this exercise.

## What would change the reconstruction?

I would look for transfers that changed direction after local shortages and for evidence that newcomers retained claims on a landing. A camp that regularly supplied unrelated visitors through bad seasons could have maintained obligations beyond immediate defence. One that rarely supplied outsiders might also have been peaceful. [Comparing two records of food distribution](../diversity/WHALEREACH.md) illustrates how many destinations can be absent from one account. Even a surviving landing can lose the evidence of who was owed a share.

Run `sh replay_landingpact.sh` here with Python 3 and Lean 4.36.0 via elan. The [simulation](landingpact.py) uses fractions for the game and floating point for inheritance. [Output](landingpact.txt) · [Tests](test_landingpact.py) · [Lean checks](LandingPact.lean) of the scaled incentive thresholds and a necessary condition for reversal under unequal recovery. The proofs assume the model equations.
