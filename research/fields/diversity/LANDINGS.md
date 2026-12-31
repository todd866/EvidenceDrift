# How many people had to cross to Sahul together?

> **Working note · open for review.** AI-assisted audit of a published simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sahul%20arrival%20schedules). This reconstructs the distribution of scheduled arrivals before population growth or loss.

[How local losses and regional persistence can move in opposite directions](PERSISTENCE.md)

**The model gives a reason to consider sustained maritime coordination. It gives little basis for a minimum boat capacity.** In its irregular schedule, just 1.28% of histories have at least 130 people in every arrival episode. Yet 99.74% have at least one episode above 310. The model puts arrivals into annual population totals. Several crossings can enter the same total.

The [founding population study](https://doi.org/10.1038/s41559-019-0902-6) relates a low risk of falling below a population threshold to an estimated founding census of 1,300–1,550 people. Its [abstract](https://pubmed.ncbi.nlm.nih.gov/31209287/) describes repeated voyages of at least 130 people over roughly 700–900 years as a possibility. How closely do the two schedules in the [methods](https://globalecologyflinders.com/wp-content/uploads/2020/01/bradshaw-et-al.-2019-nat-ecol-evol.pdf) resemble that scenario?

## The two schedules answer different questions

In the [regular schedule](https://github.com/cjabradshaw/SahulHuman/blob/be4a1bc311be35a4eb753f3cabf3f1a63ae262e2/humanpopmodel.github.R#L475-L549), the first group and nine subsequent additions each draw roughly a tenth of the founding range. The lower limit of 65 females, equivalent to 130 people under equal numbers of both sexes, is an **input**. The first draw is made once per interval setting and reused across iterations. The later draws vary. Their sum need not equal a single target total.

Ten episodes have nine intervening gaps. For nominal spacing of 70 years, the code schedules additions at 70, 141, 212 and so on through 638 years after the first group. At 90 the span is 818 years. Ten full interval windows would instead cover 700 and 900 years. These are extensions of the indexing rule to the paper's scenarios. The pinned regular loop itself selects only 110 and 120 years.

In the [irregular schedule](https://github.com/cjabradshaw/SahulHuman/blob/be4a1bc311be35a4eb753f3cabf3f1a63ae262e2/humanpopmodel.github.R#L623-L675), the code draws a target of 650–775 females. It draws the first group uniformly from 25 to half that target, then repeatedly draws from 25 to the entire remainder while more than 25 remain. These continuous draws are rounded to the nearest integer. The Gaussian variation applies to **time between groups**. This follows the methods and code where the description of group sizes in the results differs.

| Irregular schedule before demographic filtering | Result |
|---|---:|
| Mean number of arrival episodes | 5.30 |
| Mean first arrival, doubling female counts | 381 people |
| First arrival below 130 | 11.96% |
| At least one arrival above 310 | 99.74% |
| Every arrival at least 130 | 1.28% |
| Final addition of just 1–24 females | 92.89% |

The small final episode typically comes from assigning the leftover number to one last arrival. It would be a mistake to treat that as evidence for tiny prehistoric crews. The frequent large episodes also reflect the choice to sample up to the entire remaining target. The two features arise together without any assumption about the capacity of watercraft.

## How long does the irregular series last?

The code rounds a normal draw with standard deviation 10% of its mean and adds one year to each gap. These are first-to-last spans of scheduled arrivals, before any projection horizon. Percentiles describe the model distribution.

| Nominal interval | Mean span | Median | 5th–95th percentiles | Chance of spanning at least 700 years |
|---|---:|---:|---:|---:|
| 70 years | 306 years | 292 | 148–470 | 0.019% |
| 90 years | 392 years | 375 | 190–602 | 1.06% |

A small edge case matters for exact reproduction. When exactly 25 females remain, both the loop and the final addition skip them. This happens in 2.25% of schedules and lowers the mean scheduled census by about 1.12 people. Including the missing group raises the two mean spans to 307 and 394 years. It barely changes the contrast with a regular schedule.

## Could successful settlement select very different schedules?

Suppose at least 90% of random schedules and demographic draws at a particular interval avoid the model's low-population threshold. Even if every history with all arrivals at least 130 succeeds, these histories can comprise at most **1.42%** of successes. Even if every history with no episode above 310 succeeds, at least **99.71%** of successes include a larger episode. The bound divides each rare event probability by 0.90. It requires no independence between success and arrival pattern.

This is conditional. I have not rerun fertility, survival, carrying capacity or catastrophe sampling, or independently established the reported low-risk interval. The result leaves the founding population estimate open. It specifically checks what sizes and spans one could infer from a high success rate under this arrival generator.

## A political history consistent with the arithmetic

A departure community could pool vessels for one season. Several households could also make separate trips over that year, with relatives at the landing supplying food and local knowledge. If the total ages and numbers arriving at the same annual update agree, the [population update](https://github.com/cjabradshaw/SahulHuman/blob/be4a1bc311be35a4eb753f3cabf3f1a63ae262e2/humanpopmodel.github.R#L685-L696) cannot distinguish those arrangements. The model adds a stable age distribution. It does not record vessel losses, kinship, departures that failed to arrive or a return passage.

For reconstructing the coast, I would allow a network of landing places and repeated household movements alongside organised fleets. Both could sustain large annual inflows. Political centralisation, craft capacity and the ability to pass on route knowledge remain separate questions. [Maternal lineage dates](LANDFALL.md) and [later movement through Wallacea](WALLACEA.md) constrain other parts of the story. Sahul is a later case of successful movement across water. It cannot date the emergence of seafaring in Africa.

## Reproduce

[Independent Python calculation](landings.py) · [Output](landings.txt) · [Tests](test_landings.py) · [Lean](Landings.lean). The code propagates probability over remaining target sizes using the length of each rounding interval, then convolves gap distributions conditional on episode count. It omits normal tails beyond nine standard deviations or farther and checks mass conservation. A seeded simulation of 300,000 schedules checks the recurrence and timing. Tests independently derive the two-episode probability and check rounding and timing. Lean verifies the conditional bounds from rounded-out probabilities and the regular indexing arithmetic. It does not certify the input distributions.

The [source snapshot](https://github.com/cjabradshaw/SahulHuman/tree/be4a1bc311be35a4eb753f3cabf3f1a63ae262e2) is a public implementation. Which revision produced each published curve remains uncertain. The analysis below needs no external files.

```sh
export OPENBLAS_NUM_THREADS=1
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python landings.py > /tmp/landings.out
diff -u landings.txt /tmp/landings.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_landings
lean +leanprover/lean4:v4.36.0 Landings.lean
```
