# When does it help to change partners?

> **Working analysis · open for review.** AI-assisted reanalysis of community totals with a hypothetical game. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Catch%20timing).

A network can make a living across many habitats while each crew learns one difficult trade. But the partner with food today may be someone you rarely meet. What happens when access depends on keeping a particular relationship alive?

**Across 17 years, changing partners allowed 20 potential matches against 15 for the best permanent pairs. Requiring each partnership to sustain a particular reciprocal bargain reduced both to seven.** The second result depends strongly on what counts as an unusual catch and how long obligations last.

## What the counts measure

I used [Table 1, printed p. 3 of the 2018 sharing report for the Alaska Eskimo Whaling Commission](https://www.north-slope.org/wp-content/uploads/2022/03/Braund_AEWC16_Bowhead_Sharing_Report_5-23-18.pdf#page=9). The seven communities selected for the interview study account for 687 of 695 bowheads landed across eleven communities in 2000–2016. They are Gambell, Savoonga, Point Hope, Wainwright, Utqiaġvik, Nuiqsut and Kaktovik. The study concentrated on active harvests. The script checks every annual and community total. It treats early Point Lay dashes as zero for addition only and verifies the blank Gambell entry against the [2014 season account, p. 3](https://www.north-slope.org/wp-content/uploads/2022/03/SC-66a-BRG06.suydam.pdf#page=3).

A match connects a place above its own usual count to one below in the same year. Each place can participate once that year. A tie sits out. Each match counts once regardless of volume or distance. We allow all routes and assume the current year's counts are visible before matching. These are optimistic bounds within that rule. A place could actually help several others, or none.

The report describes crews joining hunts elsewhere. Weather, quotas, effort, catch size, storage, other foods and household needs can all separate local counts from available food. No row establishes hunger, surplus, a journey or a transfer. See the separate evidence on [distribution by households](../diversity/WHALESHARES.md) and [reported destinations](../diversity/WHALEREACH.md).

## Changing the definition of usual

Compare all 105 ways to form three fixed pairs and leave one place out. A fixed pair scores whenever its two members fall on opposite sides of their baselines. With free annual choice, the smaller of the high and low counts is achievable each year.

| Local baseline | High / low / tied place-years | Best fixed | Free choice | Fixed with pact | Free with pact |
|---|---:|---:|---:|---:|---:|
| Median | 30 / 42 / 47 | 15 | 20 | 7 | 7 |
| Mean | 49 / 70 / 0 | 32 | 39 | 32 | 39 |

All 47 median ties become directional under the mean. For example, 15 of Kaktovik's 17 counts are three. Its average is 53/17, so all fifteen now count as low. Excluding deviations within half a whale of each mean leaves 17 versus 24 matches, falling to 17 versus 17 with the pact. A small numerical difference can generate an entire series of supposed needs.

Dropping any single year and refitting baselines leaves a gain of 3–6 matches for the median and 5–7 for the mean before imposing agreements. Freeze baselines and choose the best fixed pairs using 2000–07 alone. In 2008–16 the four tied median winners score 6–11 against a hindsight best of 12 and free choice of 14. The two mean winners score 12–14 against 18 and 20. This split illustrates hindsight advantage. It gives no independent estimate of future performance.

## The cost of keeping a relationship alive

Use the [landing game](LANDINGPACT.md) with an invented net raid payoff of two. This is a thought experiment about cooperation. It makes no claim about violence in these communities. Draw one of the 17 calendar rows independently with replacement forever. Assign a public schedule contingent on the draw. Unassigned pairs have no encounter. Payoffs add across partners. A deviation ends cooperation forever for that pair alone. It still occupies the scheduled slot. Require at least one match in each direction per active pair by design.

Relative to withholding and raiding, cooperation gains four for the holder and two for the visitor. The maximum immediate temptation is two for the holder. If one side holds the catch in a assigned rows and visits in b, future gains must cover that temptation for both sides. With effective discount d the conditions are

    d (2a + b) ≥ 17 (1 − d)
    d (2b + a) ≥ 17 (1 − d).

At d = 0.75 each active pair needs at least four visits, and three in one direction plus one in the other fails. Only two median pairs can qualify even with all their possible visits. Savoonga and Point Hope have five opportunities, all contained in the seven for Savoonga and Wainwright. Both need Savoonga. Eight visits cannot fit. The seven alone work with a 4–3 split.

The [Lean proof](CatchTiming.lean) checks that arithmetic conditional on the capacity and inequalities. The [Python analysis](catchtiming.py) extracts the years and optimises binary assignments subject to site capacity and both inequalities. It checks the rounded solution against the constraints and the original game with exact fractions. Optimality in the general case relies on the solver. At d = 0.90 the median comparison becomes 15 versus 18. At 0.50 both definitions give zero sustainable matches.

## Which part of the network remembers?

[Singh and Glowacki's diverse histories](https://pure.psu.edu/en/publications/human-social-organization-during-the-late-pleistocene-beyond-the-/) and [Roberts and Stewart's generalist specialist](https://doi.org/10.1038/s41562-018-0394-4) suggest asking where flexibility resides. Imagine a coastal crew, an inland hunting group and relatives who move between them. The crew can keep specialising if relatives can call in a debt at a third settlement. If debts stay with the original partners, exactly the same landscape can reward fewer, more durable ties. Access rules change which habitats are good, and movement changes who remembers a debt.

The calculation covers bilateral obligations only. A wider system of credit could also spread the costs of a local dispute. The record needed to distinguish these histories would link the timing of need, aid and later obligations across households and destinations. Annual landings alone cannot recover that structure or establish the geography of human origins.

Run `sh research/fields/ecology/replay_catchtiming.sh` from the repository root with curl, uv and elan. The [replay](replay_catchtiming.sh) downloads both reports, verifies hashes, compares [all results](catchtiming.txt), runs [tests](test_catchtiming.py) and checks Lean.
