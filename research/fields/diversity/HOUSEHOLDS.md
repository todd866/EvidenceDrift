# Which way did the families go?

[Did the people and the pots arrive together?](SHELLMOUNDS.md)

[How much of a family survives in one patch of a cemetery?](GURGY.md)

> **Working model · open for review.** AI-assisted, entirely synthetic. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Family%20movement%20and%20sampling). The calculations concern one generation. No ancient rates are estimated.

A family loses its claim to a fishing place and moves upriver. Another inherits a house on the shore and returns. A third has children in both places. If we could identify the coastal ancestors of every child in the next generation, would we know which way more families moved?

**Even perfect counts of children by parental origin can leave the direction of family movement open.** The missing quantity is how many children each family contributed. Here two extra families move inland, two extra families move coastward, or movement balances. Each destination receives exactly the same number of children of coastal origin in all three histories. Even the total numbers of sibling pairs and triples agree.

This matters for the idea that a productive shore supplied families to the interior. Rights to a house and to a fishing place can [follow different succession rules](../ecology/SUCCESSION.md). Losing one claim might shift where a couple lives, how many of their children survive locally, or who gets buried there. These changes could reinforce or offset each other. [Ancient pedigree reconstruction at Gurgy](https://www.nature.com/articles/s41586-023-06350-8) illustrates the kind of evidence that can link relatives across generations. That Neolithic case supplies no parameters for this exercise.

## Three histories of two settlements

Begin with 22 unrelated couples from each place. Couples stay together, settle once and raise all their surviving children in one place. Every couple contributes at least one child. Exclude half-siblings and any later movement. These strong assumptions let us isolate the effect of family size.

| Schedule | Families with 1, 2, 3, 4, 5 children respectively | Couples | Children | Full-sibling pairs | Full-sibling triples | Full-sibling quartets |
|---|---|---:|---:|---:|---:|---:|
| L | 7, 0, 3, 2, 0 | 12 | 24 | 21 | 11 | 2 |
| S | 0, 8, 1, 0, 1 | 10 | 24 | 21 | 11 | 5 |

A family of four contributes six pairs and four triples. I deliberately searched for the widest gap in couple counts with matching children, pairs and triples. Across all 333 unordered partitions of 24 into families of one to five children, the largest gap is two. With at most three children it vanishes. With up to seven it rises to three. [Lean](Households.lean) proves the upper bound for five from the counts alone. The table attains it.

| History | Coast to interior | Coast stays | Interior to coast | Interior stays | Net couples inland |
|---|---|---|---|---|---:|
| A | L | S | S | L | +2 |
| B | S | L | L | S | −2 |
| Balanced | L | S | L | S | 0 |

Every cell contains 24 children. Both settlements have 48 children, 42 sibling pairs and 22 sibling triples. In A the interior has 24 couples raising those children, in B it has 20, and in the balanced history 22. Counting resident parents would settle this example immediately. It would take birth and death histories to decide which place produced a demographic surplus.

## What could a sample distinguish?

Suppose we know exactly which sampled children are full siblings. We see how many sibling groups appear once, twice and so on, including singletons. We do not observe parental origins for individual groups. Draw children uniformly without replacement, independently at each sampled site. For each comparison give the two histories equal prior weight, then choose the one making the observed grouping more probable.

| Children per sampled site | A vs B, inland only | A vs B, both sites | A vs balanced, inland only |
|---|---:|---:|---:|
| 8 | 50.7% | 50.9% | 50.3% |
| 16 | 57.2% | 59.8% | 53.5% |
| 24 | 72.2% | 80.1% | 61.4% |
| 32 | 94.4% | 99.0% | 77.4% |

These are best possible average accuracies **for the specified observation and alternatives**. The two-site comparison uses twice as many children. For samples of up to three per site, the entire grouping distribution agrees. For four or more, the schedules start to separate. Other information such as individual origins, older relatives, genetic segments or isotope histories could change the result. DNA sequences are not simulated.

## What survives together matters

Now expect eight sampled children inland and let the actual count vary. Each family enters the sampling pool independently with probability k/6. Within an included family each child is recovered independently with probability 1/k. Every child's overall chance stays at one sixth. The observer knows the rule and sees both sample size and sibling grouping.

| Recovery within included families | A vs B accuracy |
|---|---:|
| All children | 98.8% |
| Half | 62.9% |
| One third | 55.1% |
| One sixth, independent sampling | 51.0% |

The spectacular first value comes from a deliberate feature of the schedules. Only S contains families of two or five, and only L contains families of one or four. Partial recovery quickly blurs those distinctions. If a collection retained exactly one child per represented family and we fixed the number represented, every grouping would consist entirely of singletons and accuracy would return to chance.

For a drowned landscape, I would ask which families could be recovered together before treating a count of genomes as a measure of how much movement we could detect. The [older lineage comparison](LINEAGES.md) addresses another uncertainty, how much the history of genetic exchange itself can be recovered. The ambiguity here survives even when the totals by origin are supplied. None of these calculations establishes an ancestral coastal source.

## Reproduce

Run in this directory with Python 3.11+ and Lean via elan.

```sh
python3 -B -m unittest test_households
python3 -B households.py | diff -u households.txt -
lean +leanprover/lean4:v4.36.0 Households.lean
```

[Code](households.py) · [all sample sizes](households.txt) · [tests](test_households.py). The calculation enumerates outcomes by adding one family at a time, weighting each possible number drawn by the number of subsets. It sums half the larger probability under the two alternatives for every outcome. The two-site calculation sorts likelihood ratios to sum the shared probability mass without forming every pair of outcomes. Tests check it against direct enumeration on the smaller schedules and check recovery probabilities and total mass.
