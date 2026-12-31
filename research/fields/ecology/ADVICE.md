# Who could still get fishing advice when the crew sailed?

> **Working comparison · open for review.** AI-assisted analysis of a published aggregate and constructed networks. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fishing%20advice%20and%20absence). The departures are hypothetical. All connections in the simulation are invented.

A skilled fisher takes a place on a long voyage. Twenty-one people at home would have gone to that person with a question. Does the village lose an irreplaceable teacher for the season?

**The same pattern of popularity can leave anywhere from zero to 21 people without another named adviser.** I constructed all 22 outcomes while holding fixed how many people each person names and how many times each is named. Making the choice of who goes away at random hides the entire difference in average loss from a single absence.

## Where the numbers come from

In Fiji, [Henrich and Broesch, pp. 1141–43](https://www2.psych.ubc.ca/~henrich/pdfs/henrichandBroeschPTRSB.pdf) asked whom people would approach for advice. The authors describe marriages across communities while nominations in Teci and Dalomo stayed within those two villages. The two share a political unit, a yavusa. Bukama, nearby, has its own. Someone marrying in could bring knowledge from elsewhere and subsequently become a local adviser. A local nomination would then conceal a much longer journey.

The interviews measured stated choices. The authors explicitly distinguish them from observed teaching. Their [supplement, Table 1A, p. 11](https://www2.psych.ubc.ca/~henrich/pdfs/henrich%26broesch%20esm.pdf#page=11) gives 67 nodes in the Teci–Dalomo fishing network. The average number of nominations received was 2.075, the standard deviation 4.556 and the maximum 21. I use this table for the network size. The paper also describes an approximate regression sample of 65.

Assuming whole counts and rounding to the displayed precision, the mean implies **139 nominations**. Using 67 as the variance denominator implies a sum of squared counts of 1,679. Using 66 gives no compatible integer sum with the required parity. The usual directed centralization calculation (67 × 21 − 139) / 66² gives 29.11%, matching the table.

Even the number of people receiving any nomination is uncertain from those summaries alone. An exhaustive calculation finds every value from 13 to 60 possible for lists of incoming counts. It reserves one count of 21 and adds positive counts up to 21 while tracking both the total and the sum of squares. This first check considers count lists only. The next check constructs actual directed networks.

## Keep the same people equally popular

I chose one possible list of incoming counts. Six people receive 21, 20, 19, 18, 7 and 3 nominations respectively. Another 22 receive two each, seven receive one and 32 receive none. For the outgoing choices I assumed 21 people name one adviser, 20 name two and 26 name three. These are illustrative lists, within the reported range of up to five. I did not fit the published diagram, regression coefficients or any household relationships.

I varied how many of the 21 people naming the most popular adviser had no alternative. Everyone else naming that adviser had two alternatives. A maximum flow calculation assigned the remaining nominations, prohibiting self-nominations and duplicate choices. The code checks every person's incoming and outgoing totals after each assignment.

A person loses access in this calculation if they stay home and all their named advisers go away. The model allows no new introductions, no messages back and no substitution beyond the original list. The most frequently named person need not command the boat or hold any office.

| People away | Random party | Top adviser aboard, all 21 have alternatives | Top adviser aboard, none of 21 has an alternative |
|---:|---:|---:|---:|
| 1 | 0.31 | 0 | 21 |
| 3 | 0.94 | 0.65 | 20.37 |
| 7 | 2.19 | 2.03 | 19.23 |
| 14 | 4.36 | 4.60 | 17.57 |

Entries are exact expectations rounded to two decimals. In the last two columns the remaining travellers are drawn uniformly from everyone else. Some people dependent on the top adviser can themselves leave, explaining why the final column declines. The contrast is immediate access to advice among those remaining. It says nothing about whether apprentices aboard become the next teachers.

For a uniform party of size k and a person naming d advisers, choose the remaining k − d travellers from the 66 − d other people, excluding the learner. Divide by the number of ways to choose k from 67. Sum over learners. This depends only on the lengths of the lists. For a party containing the top adviser, include that person in the required set, skip that learner and divide by the number of ways to choose k − 1 from 66. Now the overlap of names matters.

## Who could bargain for a place?

A family could hold an exclusive right to fish a reach yet depend on a visitor for the knowledge to use it safely. A powerful household could recruit that visitor, or other families could jointly support several apprentices. Both arrangements could produce a celebrated fisher. They would give the fisher different bargaining power when two crews wanted to sail at once.

This changes how I would reconstruct a lost shore around 100,000 years ago. A place that repeatedly sent out its best teachers could be a regional source of skills even as it became locally dependent on visitors. An inland family hosting several teachers could acquire influence without taking over a landing. Conversely, if most people already had alternatives, a voyage might have few immediate costs at home. No Fijian institution or numerical estimate here is projected back to that period.

[Who allocates fishing rights?](RUNS.md) · [Who gets taught?](APPRENTICES.md) · [What can ancestry tell us about continuity?](../diversity/KILIFI.md)

## Reproduce

[Analysis](advice.py) · [Results](advice.txt) · [Tests](test_advice.py) · [Lean](Advice.lean). The script checks the supplement hash and fishing row in memory. It writes no interview or network data. Tests compare the counting method with exhaustive small lists and compare the absence formula with every travelling party in a five-person example. Lean checks the rounding implications and a single-absence fact given distinct alternatives. It does not validate the social assumptions.

Run with uv, curl and Lean via elan.

```sh
uv run --python 3.13 --with pymupdf==1.28.2 --with networkx==3.7 python -B -m unittest test_advice
uv run --python 3.13 --with pymupdf==1.28.2 --with networkx==3.7 python -B advice.py | diff -u advice.txt -
lean +leanprover/lean4:v4.36.0 Advice.lean
```
