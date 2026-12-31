# What did people bring to a shellfish camp?

> **Working reconstruction · open for review.** AI-assisted reanalysis of an open archaeological inventory. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=El%20Mnasra%20shell%20distribution). I would particularly welcome the excavation team's interpretation of surface condition and the pigment counts.

[How many different shores do thirty dated entries represent?](RANGES.md)

[Which shells travelled inland?](CARRIED.md)

Picture a visiting party dividing its time between exposed rocks, a sandy beach and a hearth. Someone carries shellfish back alive. Someone else has brought small empty shells that have already rubbed against something long enough to develop flat facets. Perhaps people arrived wearing them. Perhaps people gathered, sorted and worked them on this very trip. A meal could be over in an hour. The relationships signalled by what people wore could outlast a lifetime.

At El Mnasra on Morocco's Atlantic coast, **even a place used for short visits could have been part of an elaborate social world**. I favour people bringing some already used objects to a recurring stopping place. So far I see little reason to make this cave the centre of production or political authority. People could have met here from several territories, or one mobile community could have kept returning with its own possessions.

## The setting around 100,000 years ago

The [2026 shell study](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0338785) describes limpets and mussels collected for food, small gastropods often collected dead, hearths, stone working and bone tools. Different parts of the shore supplied meals and potential ornaments. One trip could serve both purposes. A division of labour between collectors, or separate visits by people with different interests, would also fit.

The [chronology, Table 4](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0261282#pone-0261282-t004) places subunit 8b at 108–86 thousand years ago in the combined 95% model interval. The corresponding ranges for 8c–d and 8a are 115–94 and 102–74 thousand years ago. These ranges express dating uncertainty. They cannot tell us how long a party stayed. The [faunal inventory, S9](https://doi.org/10.1371/journal.pone.0261282.s009) places wild cattle, equids, gazelles and a fox in 8b. Large terrestrial animals were part of the landscape available to people using the shore. Their presence in the deposits does not establish how each animal got there.

## Could one lost ornament dominate the record?

The excavators report a group of five shells in square G11. I asked how much of the evidence for use and colour could fit in one small patch. Among the 272 shells catalogued as *Tritia gibbosula* (the article qualifies this identification with *cf.*), 17 have both a recorded wear facet and pigment. Sixteen have positions, across seven squares. Five of those sixteen are in G11. The five meeting my criteria need not be the same five recognised in the field.

The two farthest are **4.10 metres apart**. I divided the sixteen finds into as few sets as possible while limiting the maximum distance between any two finds in each set. For every row I also found an equal number of mutually separated shells, certifying that fewer sets cannot suffice.

| Maximum span of a patch | Minimum patches at recorded positions | Lower bound allowing 5 cm movement per shell |
|---:|---:|---:|
| 10 cm | 14 | 11 |
| 20 cm | 11 | 9 |
| 40 cm | 9 | 9 |
| 1 m | 6 | 6 |
| 2 m | 3 | 3 |

At 40 cm the same nine-point lower bound holds using horizontal positions alone. Restricting the search to the eleven positioned double-marked shells in **8b alone**, five are mutually more than a metre apart. Pooling adjacent deposits cannot fully explain the spread.

These are measurements of scatter. One broken strand could scatter across the floor, a hide could be large, and runoff, burrowing and trampling could move shells substantially. Five centimetres is a scenario, with no measured displacement distribution. A compact object dropped once and left nearly undisturbed is hard to reconcile with the full pattern. The minimum number of owners could still be one.

## How closely do colour and wear travel together?

I used the two whole-shell flags in [S1](https://doi.org/10.1371/journal.pone.0338785.s007), treating blanks as no recorded mark. Facets occur on 17 of 47 pigment-positive shells (36%) and 33 of 225 others (15%). The paper's pigment discussion gives 28% and 11%. I could not recover those exact percentages. [S4](https://doi.org/10.1371/journal.pone.0338785.s010) reports 46 pigment-positive shells of this taxon. Counting any recorded pigment location in S1 gives 48, including one with a blank overall flag. The direction survives all the S1 choices tested. The paper may have applied additional eligibility rules.

How often would pigment and facets coincide if pigment labels were interchangeable between comparable shells? I held pigment and wear totals fixed within each group and counted all allocations exactly. The last column is the chance of at least the observed overlap under that specific shuffle.

| Comparisons among 260 positioned shells | Observed | Expected | Upper tail |
|---|---:|---:|---:|
| All together | 16 | 8.12 | 0.0015 |
| Same excavation square | 16 | 9.17 | 0.0030 |
| Same surface condition | 16 | 9.93 | 0.0111 |
| Same square and surface condition | 16 | 13.41 | 0.1575 |

Omitting G11 still leaves eleven double marks against 6.43 expected in a pooled shuffle. Omitting both G11 and G10 leaves eight against 4.97. I chose these squares after seeing the concentrations. These are exploratory checks. The output also gives every single-square deletion's tail range.

The interpretation hinges on **why a shell is shiny**. Preservation could make both marks easier to see. Alternatively, people might have chosen shiny shells, or handling might have changed their finish. Matching could then remove evidence of the very practice we are trying to understand. Small groups also leave few possible rearrangements. Several shells from one garment would break the exchangeability assumption. The pooled result supports investigating shared use. The tighter comparison leaves the cause open.

## A coast people could carry inland

The nearby [evidence for working skins](HIDES.md) invites a reconstruction in which people carried decorated clothing or bags between camps. A strand, a painted cord and handling with pigmented hands remain alternatives. No surviving join ties a shell here to a hide there. [Marine shells carried inland elsewhere](QAFZEH.md) show how the social reach of a shore could extend beyond the places people obtained meals.

For political history, I would ask who could wear or distribute these things. Exclusive access to a landing, gifts between visiting relatives and ordinary family dress would imply different relationships. Abundant ornaments in a cave cannot rank them. What would change my assessment is finding a recurring way of attaching shells across independently dated inland and coastal contexts, alongside evidence about where shells were selected and finished. A family could have carried a distinctive practice through many changes of residence. That makes the geography of learning as important as the geography of food.

## Reproduce

Run `sh replay_mnasra.sh` here with curl, uv and elan. The [runner](replay_mnasra.sh) downloads S1 or accepts an absolute MNASRA_BOOK path. The [analysis](mnasra.py) pins the workbook digest, uses three-dimensional metres and combines the two 8c–d spellings. Unspecified or other subunit labels remain in the overall sample only. In the [full output](mnasra.txt), square comparisons on unfiltered data pool unlocated shells under their common placeholder. The table above excludes them. [Tests](test_mnasra.py) check both spatial bounds in integer micrometres and compare the shuffle calculation with direct enumeration on a small example. [Lean](Mnasra.lean) proves distinct patch labels given pairwise separation and a within-patch distance bound. It assumes that bound and does not verify the excavation or estimate movement.
