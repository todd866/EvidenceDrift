# Could crews carrying wallabies break the journey into short crossings?

> **Working landscape analysis · open for review.** AI-assisted reconstruction using public relief data. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fordata%20crossings). Unsuitable for navigation.

A boat carrying an animal can put in at a reef, but keeping that animal alive may require shade, water and somebody willing to receive it. A landing that helps a paddler may do very little for a crew trying to establish a breeding population. The distinction matters for reconstructing what early island communities could do together.

[Kaharudin and colleagues](https://doi.org/10.1126/science.aeh5214) report agile wallaby and pademelon remains associated with early human occupation at Elivavan on Fordata, Tanimbar, around 42,000 years ago. They infer deliberate transport from Sahul across over 100 km of sea. The [team's account](https://www.anu.edu.au/news/all-news/wallabies-the-first-animals-humans-carried-across-the-sea-42000-years-ago) identifies the Aru shelf as part of western Sahul. I took the published association as given and asked what geography alone requires **if the animals came by way of the land containing central Aru**. The abstract and team account do not suffice to audit the dating, identification or taphonomy independently.

## One small patch changes the answer at 100 km

I lowered water over modern relief and searched all chains of land within a regional window. Each column gives kilometres. A direct gap runs between the closest shores of the endpoint land masses. Minimum total allows intermediate stops. The final two columns minimise the longest leg, even when that increases total travel.

| Water relative to modern grid | Direct gap | Minimum total | Longest leg required, any stop | Longest leg required, stops ≥500 cells |
|---|---:|---:|---:|---:|
| 0 m | 221.2 | 221.2 | 110.1 | 130.7 |
| −50 m | 148.9 | 143.6 | 102.5 | 109.4 |
| −70 m | 136.3 | 132.2 | 98.8 | 109.4 |
| −90 m | 111.8 | 109.7 | 98.4 | 100.7 |
| −120 m | 102.1 | 99.0 | 88.4 | 100.2 |

At −70 m a chain of **9.2, 9.7, 18.3 and 98.8 km** totals 136.0 km. Its last stop covers three cells, roughly 0.64 km², peaking 17 m above the imposed water level. Exclude only that stop and search again. The best possible longest leg rises to **100.7 km**. Every chain keeping each leg at or below 100 km therefore depends on that patch in this graph. Even the most generous route still exceeds 100 km in total at this level. Reading the paper's distance as a total or as one uninterrupted leg makes a difference.

If intermediate land must cover at least 500 cells (about 106 km²), minimising the longest leg at −70 m takes **199.9 km** over water. A direct crossing saves 63.6 km but extends the hardest leg by 26.9 km. This is a trade between endurance and time spent travelling. The area threshold is a sensitivity test. A small freshwater island might be more useful than a large dry one. At −90 m the largest minimum stop size compatible with 100 km legs is five cells. At −120 m it rises to 122. The particular three-cell dependency belongs to one scenario.

## What kind of history could leave this record?

Consider a small group of navigators drawing on inland hunting knowledge, households able to provision a departure and people at the destination who protect animals long enough to reproduce. If local prey becomes more reliable, it could support longer stays, change who controls access and reduce the need for repeat trips. Another community could use the same skills to maintain frequent crossings and exchange animals between islands. An initial introduction could even have been incidental to taking food aboard. These histories differ in how the landscape changes the next generation's opportunities. The bones alone cannot tell us whether anyone planned a release or controlled a landing. Poor natural dispersal and two Sahul taxa make human carriage credible. The distance model cannot assign odds to rafting, unsampled former ranges or human agency.

The [Tanimbar estimates](../diversity/islanddates.txt) from [eight matched genetic comparisons](../diversity/ISLANDDATES.md) span roughly 2,071–2,216 years ago. Those estimates concern later mixing. A few crews could transform an island's fauna while contributing little ancestry. Conversely widespread later ancestry could travel over a route reopened after a long interruption. Neither record establishes continuity between the two times. And this case documents a much later possibility than proposed coastal histories around 100,000 years ago.

## What the calculation assumes

* [NOAA ETOPO 2022](https://doi.org/10.25921/fd45-gt74) 15 arc second surface tiles N00E120 and N00E135, clipped to 129–138° E and 4–10° S. Anchors are 134.5° E, 6.2° S and the rounded [Indonesian gazetteer entry for Fordata](https://sinar.big.go.id/assets/document/gazeter/gazeter_1643095453.pdf#page=373). The model permits departure and arrival anywhere on their connected land. Paths outside the window or from other sources could change the result.
* Cells strictly above each level connect by sides, then by sides or corners in a repeat. The displayed distances survive that change at one decimal. The grid joins Fordata to Yamdena even at modern level, missing a real channel. Tiny banks and narrow straits deserve independent survey checks. Modern relief shifted vertically omits uplift, reef growth, sediment and local sea-level history. These levels probe sensitivity without assigning any one level to 42 ka. Tenths show computational differences, well beyond defensible historical precision.
* Each edge is the shortest spherical arc between boundary cell centres, Earth radius 6,371 km. Land movement costs zero. We ignore intervening obstacles, currents, visibility, season and the ability to beach or relaunch. Dijkstra's algorithm minimises total distance. Binary search over edge lengths finds the smallest feasible leg cap. Separate scans raise minimum area or peak height until no route survives a 100 km cap. Zero in those columns means no feasible route even unrestricted. The two thresholds need not use the same route.
* Run `sh research/fields/ecology/replay_fordata.sh` from the repository root. The [replay](replay_fordata.sh) downloads both tiles. [Code and SHA-256 pins](fordata.py) regenerate the [30 scenarios and removal checks](fordata.txt). [Tests](test_fordata.py) compare with exhaustive enumeration on 32 small graphs. [Lean](Fordata.lean) checks constraint relaxation and the logic of a necessary stop conditional on exclusion, leaving the grid, search and historical interpretation outside the proof.
