# How long did people stay at Blombos?

[What changed when people brought more shellfish home at Klasies River?](ESTUARY.md)

[What could a coastal camp do that an inland camp could not?](INLAND.md)

> **Working reconstruction · open for review.** AI-assisted comparison of stone counts and excavated floors. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Blombos%20stays)

**I would put a camp where people sometimes settled in for a stretch ahead of a succession of brief collecting stops.** At Blombos Cave on the South African coast, people reused substantial fires, worked stone and ochre, brought in shellfish and left heavily trodden surfaces. There is room in that history for children to watch a task several times, try it and return to the same teacher. We cannot tell whether the same people came back the following year.

That is a modest but consequential distinction for the history of the coast. If people could stay together long enough to finish demanding work, a network of such places might maintain skills even while households moved. A permanent settlement, a seasonally assembled camp and a place shared in succession by different families would have very different politics.

## Read the floor before counting the stones

[Haaland and colleagues, M3 CI discussion and figures 26–28](https://doi.org/10.1017/qua.2020.75) describe extensive layers of human debris, fires built over earlier fires, signs of cleaning and relatively little intervening natural accumulation. Lower M3 includes more intact surface crusts. That contrast favours some prolonged stays in M3 CI. Rapid returns before a new surface formed could also blur the breaks. No calendar converts the thickness of this floor to nights.

The dates matter. [The stone study](https://doi.org/10.1371/journal.pone.0142151) used roughly 105–90 thousand years ago for M3. The later floor study places the particular M3 CI interval around **88–82 thousand years ago**. I use the latter placement here. The earlier ochre processing kits from lower M3 belong to a different part of the sequence. Combining every remarkable find into one scene at 100,000 years ago would invent a household we have never observed.

## What changed when the cave filled with debris?

I joined the large stone counts in Table 1 to the [small pieces in supplementary Table S1](https://doi.org/10.1371/journal.pone.0142151.s001) by layer. The 2010–11 sample comes from five half-metre squares. Large and small follow the study's greater-than and less-than 2 cm categories. Cores are pieces from which flakes were struck. Retouched blanks are pieces subsequently shaped by removing more stone. Both are included among the large pieces here.

| Layer | Large | Small | Cores | Retouched | Small per large |
|---|---:|---:|---:|---:|---:|
| CIA | 312 | 485 | 8 | 5 | 1.55 |
| CIB | 1,584 | 8,445 | 12 | 34 | 5.33 |
| CIBh2 | 1,154 | 4,481 | 12 | 30 | 3.88 |
| Three combined | 3,050 | 13,411 | 32 | 69 | 4.40 |
| Other eight layers | 354 | 1,073 | 18 | 10 | 3.03 |

The three named layers contain 92% of all 17,888 pieces in this sample. They have 45% more small pieces per large piece than the rest, yet only about a fifth as many cores per hundred large pieces. Simply multiplying a fixed assemblage by more days or more workers preserves both ratios.

The floor study also includes CI. The stone table has a mixed CH/CI row and no separate CI row. I put CH/CI outside the three, dropped it, then included it. With each choice I also omitted each of the eleven layers in turn. The direction held throughout. Omitting CIB with the original grouping reduced the small-piece excess to 12%. The comparison pools very different layers and gives more weight to those with more large pieces. These are counts from excavated material, without adjustment for sediment volume or years represented.

## Could two familiar kinds of visit explain a third layer?

Treat CIA and CIB as reference compositions. Imagine any combination of the two, allowing fractional amounts and weighting by large pieces. Matching CIBh2's small pieces requires 61.7% of the large pieces to come from a CIB-like assemblage. It predicts about 17 cores and 22 retouched pieces against 12 and 30 observed.

Even choosing the proportions freely gives at most 24.77 retouched pieces for 1,154 large ones. Six target classifications would have to change to bring the integer count inside that range with the references fixed. The contrast is fragile in the other direction. Just four extra retouched classifications in CIA would raise its rate above CIBh2's. That would remove this particular ceiling objection without necessarily fitting the other counts.

These are checks of exact proportions. A single knapping episode can produce many related fragments. Ordinary variation between episodes, changing raw materials, removal of usable cores, breakage underfoot or cleaning could all change the counts. I would draw no conclusion about a third population, a new industry or a minimum number of visits from the mismatch.

## What this changes in the coastal reconstruction

The strongest case for staying comes from how the floors formed. The stone evidence adds a warning about how much apparent growth can come from the kind of work and what survived. Trampling itself could generate both a conspicuous floor and many small pieces. Counting those as two independent signs of population growth would exaggerate the case.

I would reconstruct a succession of places where people could spend time together, some close to the water and others connected by visits. The later [decline in shell density at this same cave](BLOMBOS.md) can coexist with continued use. The [cost of feeding guests](HOSTS.md) and [time needed to teach](CAMPS.md) give reasons for households to gather and separate. A rival history of local families returning without wider networks fits the floor too. The cave does not establish a landing, a boat, inherited authority or the likelihood of injury in a dispute.

## Reproduce

Counts regrouped from Douze, Wurz and Henshilwood (2015), [Table 1 and S1](https://doi.org/10.1371/journal.pone.0142151), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). S1 DOCX SHA-256 `059b3ad12e771ccdb72ec5600524c1e6c5a824f6736b82d20a2fb3deb85734ef`.

Run `sh replay_stays.sh` here with Python 3 and Lean 4.36.0 via elan. The [calculation](stays.py) uses fractions. [Output](stays.txt) lists the boundary choices and omissions. [Tests](test_stays.py) check totals, direction and a second solution of the mixture equations. [Lean](Stays.lean) checks the fixed-reference ceiling and the target count bound. It assumes the counts and says nothing about the duration of a stay.
