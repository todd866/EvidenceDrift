# Who could afford to stay by the sea?

[What did the hearth add to a coastal camp?](ROOTS.md)

[Could you inherit a place to go?](HOSTS.md)

> **Working reconstruction · open for review.** AI-assisted analysis of published experimental summaries and invented landscapes. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20patches)

Consider two groups visiting the same reef on the Cape south coast around 100,000 years ago. Both know the tide. One has relatives across several stretches of productive ground. Its children can spend the weeks between good tides near experienced collectors. The other has to leave once the water comes back. Both could deposit shells on the same ten days.

**A large gathering at the water's edge could depend on who was welcome away from it.** This gives a mobile network a place in the history of coastal complexity. It can keep people together through bad weeks or bring them back often enough to teach another generation. A rival possibility is that a few households control the best ground, and others visit on their terms. Each history has room for expert collectors, large gatherings and elaborate obligations. They differ over who could walk away from a dispute and still eat.

## Two clocks on one landscape

[Intertidal experiments from Blombos to Pinnacle Point](https://pubmed.ncbi.nlm.nih.gov/26989020/) measured experienced collectors near low tide on 41 days over three seasons. The overall rate was 1,492 kcal/h. The authors put high returns within reach roughly ten days a month for two to three hours each. Applying the overall rate to every such hour is my scenario. Conditions at the best tides could raise it and waves or missed trips could lower it.

[Plant gathering in seven vegetation types](https://www.sciencedirect.com/science/article/abs/pii/S027737911930798X) involved 68 knowledgeable participants in 451 half-hour bouts, usually in pairs, over two years. They lacked advance knowledge of local food density. The reported rate averaged 141 kcal/h with SD 221 and range 0–2,079 ([published summary, p. 83 of PDF](https://sasqua.co.za/wp-content/uploads/2020/12/sasqua-newsletter-2020.pdf#page=83)). Winter returns were higher in renosterveld. The study detected no seasonal difference in the other vegetation types. A [separate survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC4768670/) found spring peaks in edible species richness. Counting visible species and measuring food brought back answer different questions.

These are two regional experiments. Coastal vegetation itself can supply plants. Neither experiment measures the returns of people displaced inland. Neither gives paired observations of what the same party could obtain from both activities on a bad day.

## What would access to good ground be worth?

Give an imaginary collector 180 gathering hours in a month. Treat each published hourly figure as a rate on the same labour basis for this exercise. Party composition, search and processing could break that equivalence. Start everyone at the plant mean. Replacing 25 hours with shore collection adds **33,775 gross kcal**. To match that gain entirely on land takes an average of **328.64 kcal/h**. At 20 or 30 shore hours the target becomes 291.11 or 366.17.

Suppose a visitor has accurate directions to the best of several independent patches for each bout. How much could perfect information buy? Construct three artificial landscapes with exactly the same mean, SD and endpoints as the rounded plant summary. Each has empty ground, an intermediate yield and an exceptional yield of 2,079. The probabilities are fixed by the two moments once we pick the intermediate yield.

| Intermediate kcal/h | Empty | Exceptional | Best of two, mean kcal/h | Best of four | Best of eight |
|---:|---:|---:|---:|---:|---:|
|141|16.7%|1.21%|184|233|321|
|300|57.2%|0.71%|227|318|396|
|480|70.7%|0.03%|241|362|454|

In the last landscape ordinary productive ground is good enough and common enough to be worth knowing. Four options beat the 25-hour shore gain if the visitor can use that knowledge for about 85% of gathering hours or more, falling back to random collection otherwise. In the first landscape even eight options fall short. These examples match moments only. The final row makes the observed maximum particularly rare. Bout frequencies, maps and repeat visits could distinguish these worlds.

There is also a result independent of these three examples. For two independent draws X and Y from the same distribution, choosing the larger adds E|X−Y|/2 to the mean. By Cauchy–Schwarz this is at most SD/√2, about 156.3 kcal/h. That falls short of the required 187.64. This bound assumes the reported SD exactly describes the available choices. Deliberately travelling between complementary habitats could break independence.

A household with both options gets the improved plant rate for **155** hours if it spends 25 at the shore. Counting the whole plant gain alongside the whole shore gain spends the same hours twice. Additional people can relax that constraint, although [work at the hearth](LIDS.md) also uses time.

## What survives the comparison

I would put a recurring circuit between shore and terrestrial food grounds ahead of a year-round settlement supported by shellfish alone. The comparison gives little reason to choose between a resident mixed economy and visitors who periodically assemble from far apart. Hunting, storage, transport, depletion and the cost of searching for new ground could change the ordering. The calculation measures expected gross energy. It cannot say which group survived a run of bad weeks.

That distinction matters for reconstructing bodies too. A child could grow up eating marine food, learning inland routes and rarely entering deep water. An adult who settles disputes at the gathering may spend little time collecting. Access enforced by kin could reduce everyday confrontations within a camp while raising the stakes at its boundaries. Inferring swimming exposure or recurrent blows from a coastal diet would erase those differences.

The most informative missing record would follow the same parties across spring and neap tides, including days when they left, where they were admitted, what each person did and what reached other households. Even a perfect excavation of the reef visits would omit much of that history.

## Reproduce

Run `sh replay_tides.sh` here with Python 3 and Lean 4.36.0 via elan. The [calculation](tides.py) sums each yield times the increment in the cumulative probability raised to the number of choices. The [tests](test_tides.py) enumerate small cases and check the moments and the exchange of hours. [Output](tides.txt) includes thresholds above 100%, meaning unattainable. [Lean](Tides.lean) checks the two-choice arithmetic for rational absolute differences given the second-moment inequality, and the hours identity for whole-number rates. The probabilistic argument above and the historical interpretation sit outside that proof.
