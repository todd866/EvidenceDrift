# Who could see a boat master's generosity?

> **Working reanalysis · open for review.** AI-assisted audit of reported aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Lamalera%20sharing%20margins). The original fitted model output and the scale of the shares variable would help resolve a discrepancy.

A boat master might need to hold a crew together through poor seasons. A carpenter might have a secure position because replacing years of knowledge takes time. Both households could have unusually large catches to distribute. To judge whether political obligations help explain their giving, we need to know how much sharing their productive positions already predict.

**Boat-master households named or were credited with about 22 recipient households each, against about nine for the rest.** I could reconstruct recipient counts for all five groups from the baseline models in [Nolin's Lamalera study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3398706/). I could not reconcile the adjusted boat-master result with those counts under the manuscript's stated model and share distribution.

## What survives the audit

In 2006, 317 households reported recurrent food transfers during the hunting season. Either side could report a relationship. There were 3,111 directed ties. One tie records a recurring relationship, regardless of quantity. Households could hold multiple roles. Each row below comes from a separate model.

| Household group | Households | Ties given | Ties received | Mean recipients | Mean for others |
|---|---:|---:|---:|---:|---:|
| Boat master | 25 | 549 | 343 | 21.96 | 8.77 |
| Harpooner | 36 | 539 | 398 | 14.97 | 9.15 |
| Master carpenter | 19 | 331 | 236 | 17.42 | 9.33 |
| Senior official | 13 | 317 | 222 | 24.38 | 9.19 |
| High wealth | 32 | 387 | 414 | 12.09 | 9.56 |

These are inferred aggregate margins. The paper's Table 2 uses one logistic model per status with an intercept, sender status and recipient status. For a group of n households there are n(317−n) possible outgoing ties to outsiders and n(n−1) within the group. Multiply each count by its fitted probability and add. At a finite maximum likelihood solution, this expectation equals the observed outgoing count. Repeat for incoming ties. Allow every coefficient to vary by 0.0005 for rounding. In each case exactly one integer remains for each margin.

As a check, hold those two margins and 3,111 total ties fixed. Solve for the expected within-group count that makes the four fitted logits additive. This recovers all 15 printed coefficients to three decimals and all five rounded Akaike information criteria. The method recovers no household identities or particular relationships.

## Where the adjustment breaks down

The [archived manuscript, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3398706/) shows negative status coefficients for giving by boat masters, harpooners and senior officials. The discussion describes positive effects. The [author manuscript copy](https://www.academia.edu/80281028/Food_sharing_networks_in_Lamalera_Indonesia_status_sharing_and_signaling) also displays those negative signs. These may share a transcription history. I have not verified the typeset journal table against the model files.

The paper counts entitlements in active boats and active male crew members as a proxy for productivity. Assume raw nonnegative shares with mean 2.98 and standard deviation 0.81 as reported, binary status coded one for membership, one mutual term per reciprocal pair, and the same complete network as Table 2. The following are conservative upper limits on expected outgoing ties, rounded **up** to whole ties. They allow for rounding of the inputs.

| Group | Reconstructed outgoing | Table 3 signs | Reverse giving sign only |
|---|---:|---:|---:|
| Boat master | 549 | 167 | 527 |
| Harpooner | 539 | 279 | 633 |
| Senior official | 317 | 123 | 354 |

A fitted network model with a free group giving coefficient should reproduce that group's outgoing count in expectation at an exact likelihood optimum. Simulation-based estimates can miss the target. For boat masters the gap is large with the displayed signs. Changing the sign alone still falls short. Raising the assumed share standard deviation ceiling to 1.20 lifts the boat-master ceilings to about 216 and 683 respectively. Clearing an upper bound does not establish a fit. The [full sensitivity results](boatledger.txt) include carpenters and the reverse receiving sign for wealth.

This check cannot identify whether the problem is transcription, covariate scale, model specification, sample differences or estimation. It gives a reason to keep the adjusted leadership interpretation provisional. Even a reconciled fit would leave open whether office encouraged generosity, generosity helped secure office or prior ties shaped both. The paper also describes choosing political and wealth cut points after inspecting giving patterns.

## How to check the bound

For a pair of households let A and B be the two directed linear predictors before reciprocity and M the mutual coefficient. The relative weights for no tie, forward only, reverse only and both are 1, exp(A), exp(B) and exp(A+B+M). The forward probability is at most exp(A)+exp(A+B+M), since the normalising sum is at least one.

Write a, g, r for intercept, giving and receiving status terms, b and c for sender and recipient share coefficients, and h = b+c. For a group sender the first weight is at most exp(a+g+b times sender shares) multiplied by exp(r) if the recipient belongs to the group. This drops the nonpositive recipient share term. The mutual weight uses exp(2a+g+r+M), an extra exp(g+r) for a group recipient, and exp(h times the sum of both share counts). The program allows self-pairs in these upper sums and ignores status discounts on group recipients. It rounds each coefficient toward larger weights.

To bound the sum of exp(t times shares) over any k households, centre all N = 317 share counts at their true mean. Their deviations sum to zero and their squared sum is at most R² = N × 0.815². Cauchy–Schwarz applied to the centred group indicator bounds the group's deviation sum by 0.815√(k(N−k)). For each deviation d, the exponential series after its linear term is bounded above by (d/R)² times (exp(tR)−1−tR), since |d| ≤ R and t is positive. Sum over the group, then multiply by exp(2.985t). This deliberately permits extreme concentration of shares.

## Implication for older shores

A leader could reach many households through private deliveries without staging a public feast. A network of recipients might carry information about reliability well beyond the boat. It could also reflect many small obligations that consumed the leader's surplus. To distinguish these histories, connect amounts, rights to shares, [days absent from the crew](CREWCALENDAR.md), changes of office and [what observers could learn](RECEIVERCHANGE.md). The recipient counts alone cannot measure political support or the number of people who saw a gift.

## Replay

Run `sh replay_boatledger.sh` here with Python 3.10+ and Lean 4.36.0 via elan. The [calculation](boatledger.py) uses manually transcribed inputs from the methods and Tables 2–3. [Tests](test_boatledger.py) check fit statistics, exponential bounds and direct dyad sums on invented share distributions. [Lean](BoatLedger.lean) checks integer counting steps only. The exponential bounds and model interpretation remain outside the proof. [Replay script](replay_boatledger.sh).
