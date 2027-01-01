# Would inland demand draw a maritime network toward Mesopotamia?

> **Working simulation · open for review.** All partners, prices and exchange benefits are hypothetical. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Inland%20exchange%20demand).

**Mesopotamia can be part of the best pair of meeting places even when the best single location is near the Indus.** The reason is that two places can serve different partners. This result is sensitive to the value households attach to a shared meeting place. Several alternatives perform almost as well.

Suppose that households can exchange directly, or detour to a familiar landing where someone can arrange credit, vouch for a stranger or store goods. A single household may use different landings for different partners. A host's ability to charge for access depends on whether those households can meet elsewhere.

We extended the [one-location comparison](GULFMARKET.md) in three ways. Three inland partners join the six coastal partners. Households may bypass shared locations entirely. We search jointly for the two locations with the highest combined benefit, allowing each exchange to choose either one. There is no requirement for traffic between those locations.

![Best individual sites and jointly selected pairs under different benefits](gulfrelay.png)

## What changes when inland households participate?

At −65 m with discounted movement along mapped rivers, suppose a meeting place offers a benefit worth 10% of each pair's cheapest direct journey. A 6% detour leaves a 4% benefit. A detour of 10% or more leads to direct exchange. The table averages net benefits across equally weighted pairs, before any fixed costs of maintaining the sites.

| Partners | Best single location | Best two locations | One | Two |
|---|---|---|---:|---:|
| Six coastal, 12 exchanges | Gulf of Aden | Gulf of Aden and Hormuz region | 5.60% | 8.93% |
| Add three inland, 33 exchanges | Near the Indus delta | Gulf of Aden and Euphrates region | 4.74% | 7.69% |

In the expanded case 29 of 33 exchanges use a shared location. A second location adds 2.95 percentage points. The benefit of having two available can be much larger than the benefit of controlling a particular one. Forbidding meetings within 300 km of the Euphrates optimum and solving again reduces the score by just 0.20 points. The same holds for excluding the Aden optimum separately. **Transit remains allowed** in these tests. Blocking movement or destroying settlements would be different interventions.

## How much do the assumptions matter?

* At 3% benefit the pair moves to Mesopotamia and the Nile. At 25% it moves to the Indus and Nile regions. Respectively 21 and 32 exchanges use a meeting place. These are three scenarios, with no estimate of the historical value of trust.
* At 10%, making exchanges involving any one of the three inland partners four times as important as the others moves the single optimum toward that partner's river. Unknown demand alone can change which place looks central.
* With mapped rivers and equal inland participation the Euphrates and southern Red Sea or Gulf of Aden regions recur at −31, −65 and −85 m. Adding the speculative Gulf valley at −85 m moves the pair to Hormuz and the Nile. Giving rivers no discount at −65 m instead favours the Indus region and southern Red Sea.
* By default a meeting place must be at least 150 km from all nine target cells, including in the coastal-only comparison. This isolates intermediary locations. Allowing meetings at home moves the single optimum into Mesopotamia at −65 m. Increasing the exclusion to 500 km removes the Euphrates region from the winning pair.

A defensible landing might support durable obligations, shelter and shared provisioning without giving its hosts much power to extract payment. The exclusion test captures one geographical condition for that outcome. It assumes alternatives can organise immediately with equal trust, and likely understates the cost of losing long-standing relationships.

## Reproduction and limits

Run `sh replay_gulfrelay.sh` here with curl, uv and elan. [Code](gulfrelay.py) uses the [same graph](gulfmarket.py) and [input grids](GULFMARKET.md#reproduction-and-limits). The inland targets at 26° N 32° E, 33° N 44° E and 28° N 69° E snap to dry cells. The [report](gulfrelay.txt) calls these 6, 7 and 8. All 21 additional pairs have at least one inland partner. They receive zero weight when inland participation is off. Each exchange carries the same weight by default, regardless of journey length, cargo, season or population. Places are approximate geographic descriptions of model cells.

For each one-degree block, take the best benefit available to each exchange separately. Combining two such envelopes bounds what any one pair of cells from the blocks can achieve. We skip block pairs that cannot improve the current score, with a numerical tolerance. [Tests](test_gulfrelay.py) compare the search with exhaustive enumeration on 36 small inputs and include a case where retaining the best single location is suboptimal. [Lean](GulfRelay.lean) checks the per-exchange upper bound and the marginal-cost inequality. Neither test establishes that the simulated exchanges occurred. The model estimates no trade volumes, political borders or date for the first network.

[How many relationships could disappear?](GULFTRACE.md) · [What can a shared calendar coordinate?](GULFPHASE.md)
