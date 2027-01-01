# How much reciprocal sharing leaves room for boat masters?

> **Working reanalysis · open for review.** AI-assisted checks on published aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Lamalera%20sharing%20balance). Role-specific reporting rates would be particularly useful.

**A reconstruction in which 99.1% of food ties had a return fits four village totals but fails two further checks.** It leaves too little room for the difference between how widely boat masters gave and how widely they received. It also predicts too little difference in the spread of giving and receiving across households.

The [earlier reconstruction](BOATRECALL.md) allowed a household to recall both directions of an exchange together. It matched reports of giving, reports of receiving, agreement about the same transfer direction and recorded reciprocity. I now ask whether the same reporting process can reproduce two other features of the same season. These checks use the data twice for different questions. They provide no independent replication.

## The imbalance that a village total hides

In [Nolin's status analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC3398706/), the [reconstructed baseline counts](BOATLEDGER.md) give 549 outgoing and 343 incoming relationships for 25 boat-master households. That leaves a surplus of 206. Giving within this group cancels out, as does every reciprocal relationship with an outsider. Even if every one-way tie favoured this group, there must be enough of them to account for the difference.

Suppose a real recurrent relationship enters the survey with probability s and an absent one enters with probability g, with s greater than g. These probabilities refer to accepting either household's report. Assume both rates apply equally across roles and directions. Let T be the expected number of real directed ties and M the expected number with a reverse. The two directions of a mutual pair count separately. Write d = s − g.

* Equal numbers of possible directions cross the group boundary each way. Background reports therefore cancel in expectation. The expected surplus cannot exceed d(T − M).
* Matching the survey total requires dT + 100,172g = 3,111. Matching the group surplus requires d(T − M) ≥ 206.
* Together these imply **M/T ≤ 1 − 206/3,111 = 93.38%**. The bound also holds when recall of the two directions is linked.

This is a limit on matching expectations exactly. A single observed season can differ from its expectation. A tendency to remember a prominent donor more readily than an ordinary donor would also change the argument.

## A check that does not require the status labels

The [village survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014574/) reports standard deviations of 8.26 recipients per giving household and 4.48 donors per receiving household. The means are identical because each tie has two ends. Even using the smaller sample divisor and allowing rounding, the sum of squared outgoing counts exceeds the sum of squared incoming counts by at least 316 × (8.255² − 4.485²), about 15,177.

For each household add its outgoing and incoming counts to get H. The difference of squared counts is H times the outgoing surplus. Summing over households gives a contribution of H at the source minus H at the destination for each directed tie. Reciprocal contributions cancel. For a one-way tie, its source has at most 631 incident directions because the reverse is absent. Its destination has at least one. Each contribution is at most 630.

Assume additionally that reporting errors for distinct household pairs are independent conditional on the real network. The expected squared-count contrast in the survey is then d² times the underlying contrast. To see why, each observed degree has conditional mean 316g plus d times its true degree. The constant and linear terms cancel when summing the differences of squares. The conditional variances also cancel because each directed tie contributes its variance once to each side. The resulting ceiling is 630d²(T − M).

| False report rate per prompt | Shared recall setting | Underlying reciprocal share | Maximum expected boat surplus | Upper bound on squared-count contrast |
|---:|---:|---:|---:|---:|
| 0.2% | 0% | 90.0% | 271 | 144,753 |
| 0.4% | 0% | 99.1% | 21 | 11,722 |
| 0.6% | 50% | 80.0% | 382 | 226,139 |
| 0.6% | 80% | 60.6% | 754 | 446,394 |

The other three rows clear both necessary checks. A full network meeting every published constraint may still be impossible. The contrast bound is deliberately loose. A household that forgets many partners together would violate the additional independence assumption.

## Where the original survey choice holds up

I reran the [reporting grid](boatrecall.py) with separate false report rates for giving and receiving, each from 0 to 0.99% in steps of 0.01 percentage points and sensitivities at least 55%. With independent answers, 2,490 settings fit the original totals, 2,180 also clear the variation check and 563 clear both new checks. **Accepting either report minimises expected errors in all 563** among four rules, counting missing and spurious ties equally. Allow 25 ties of slack on the group surplus and four of 720 settings favour the giving report alone.

With a shared recall setting of 80%, 6,341 settings clear both checks. Of these, 1,741 favour either report, 1,640 giving alone, 1,280 receiving alone and 1,680 confirmation by both. Grid counts measure sensitivity to assumptions. They carry no probability weights.

For a coastal political economy, the distribution of obligations among offices can rule out histories that look plausible from the village average. A surplus in food relationships could accompany returns in labour, repair or access to crews. Neither check identifies why boat masters supplied so many households or how much food changed hands.

## Replay

Run `sh replay_boatbalance.sh` here with Python 3 and Lean 4.36.0. [Code](boatbalance.py) imports the [status calculation](boatledger.py) and [recall model](boatrecall.py). [Output](boatbalance.txt) includes four slack settings. [Tests](test_boatbalance.py) check all 4,096 directed four-household graphs and enumerate all true and observed three-household graphs at one reporting setting. [Lean](BoatBalance.lean) checks the scaled ceiling arithmetic and endpoint subtraction. [Replay script](replay_boatbalance.sh).
