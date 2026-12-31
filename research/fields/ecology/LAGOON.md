# Whose childhood survives at Skateholm?

[Childhood diet and possible movement at Yoshigo](YOSHIGO.md)

> **Working note · open for review.** AI-assisted analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Skateholm%20sampling). Especially welcome are updated excavation reports and comparisons with known childhood residence.

**The human enamel came from two cemeteries on islands in a coastal lagoon in southern Sweden.** The [comparison on pp. 58–59](https://d-nb.info/1262944198/34#page=5) reports strontium ratios for 21 people at Skateholm I and 18 at Skateholm II, around 5200–4800 cal BCE. The means and standard deviations were 0.7107 ± 0.0004 and 0.7106 ± 0.0003. That is a narrow spread in one chemical measurement. It says little directly about adult travel, genetic diversity, political organisation or communities absent from both cemeteries.

## Where the sampling frame broke

The [excavator's account, pp. 175–176 and Fig. 1](https://lup.lub.lu.se/search/files/66259656/13_Larsson_1.pdf#page=3), describes a lagoon that eventually reached nearly four kilometres in length. The following sites illustrate four different histories of recovery.

| Place | What happened | Consequence for the enamel comparison |
|---|---|---|
| II, the older island site | Later completely submerged. Excavators found 22 graves. | Submergence can leave recoverable graves. |
| I, on higher ground | 65 graves excavated. Rising water washed away refuse layers according to the excavator. | Evidence for people and evidence for daily activities can survive differently at the same place. |
| III, a sandy headland about 300 m west of I | Gravel extraction exposed skeletons in the 1930s. Several graves were recognised and one excavated. The date suggests a later phase. | A nearby part of the sequence barely survives. It cannot simply be counted as a contemporary missing village. |
| IX, eastern lagoon | Excavation was limited by landowner access. A pit with human bone suggests a possible cemetery around the time of I. | A potentially contemporary comparison remains uncertain. |

The 87 graves at I and II include ten dog graves according to the [isotope paper, p. 55](https://doi.org/10.1515/opar-2022-0229). Dividing 39 people by 87 graves, or even by 77 human graves, would mix units. Some burials contain more than one person. Neither count gives the number who lived around the lagoon, were buried elsewhere, or left no recoverable tooth.

## How much life did the teeth record?

I joined the [formation ages](https://link.springer.com/article/10.1007/s12520-022-01640-0/tables/1) and [sequential measurements](https://link.springer.com/article/10.1007/s12520-022-01640-0/tables/2) in a [separate study](https://doi.org/10.1007/s12520-022-01640-0). Possible overlap with the 39 people precludes adding these samples together.

| Cemetery | Teeth | Measurements | Median within-tooth range in millionths |
|---|---:|---:|---:|
| I | 5 | 74 | 520 |
| II | 6 | 95 | 280 |

The estimated deposition windows for the sampled enamel lasted a median **2.1 years**. Ten ended by age seven. One extended to 11.2 years. The 169 measurements resolve parts of childhood, with variation in the number of measurements per tooth. The study describes exceptions to the overall low variation. A household that raised children locally and regularly sent adults away by boat could leave exactly this kind of evidence. A household staying close throughout life could too.

## How many places fit?

A simple check uses the study's [reference workbook](https://static-content.springer.com/esm/art%3A10.1007%2Fs12520-022-01640-0/MediaObjects/12520_2022_1640_MOESM1_ESM.xlsx). Skåne has 107 readings at 67 distinct coordinates and Gotland has 22 at 16. For each tooth I asked whether at least one reading in **each** region fell within the stated distance of its reported mean. Gotland provides a geographically distinct comparison with similar geology. This check uses neither travel costs nor prior odds of migration.

| Tolerance in ratio units | Skateholm means matching both regions | Expected matches to both with 16 locations per region |
|---|---:|---:|
| ±0.00005 | 3/11 | 1.09 |
| ±0.00010 | 6/11 | 2.99 |
| ±0.00020 | 9/11 | 7.31 |

The last column averages uniformly over subsets of coordinates without replacement. If m of N locations match, the chance of no match in 16 draws is C(N−m,16)/C(N,16). Averaging readings at each coordinate first changes the middle row to 6/11 and 2.57. At the middle tolerance the reverse comparison also overlaps, with 12 of 19 tooth means from Västerbjers on Gotland matching both regions. For Norje Sunnansund in Blekinge the count is zero of five.

These are deliberately varied tolerances, without a calibrated error model. Reference materials differ, adjacent points share geology, and people's diets combine sources. A match does not establish residence. Sparse coverage can also remove matches. No journey to Gotland follows from these counts.

## When more teeth would help

Suppose half the population travelled, travellers were a quarter as likely to enter the sampled burials, and a sampled traveller had a one-in-five chance of leaving a recognisable signal. Then one fifth of the sample would be travellers in expectation, and each independent draw would have a 4% chance of a signal. The chance of **zero** signals would be 64% in 11 draws and 20% in 39. With equal inclusion it would be 31% and 1.6%. These hypothetical calculations do not classify the observed teeth. Relatives and shared diets could further reduce independence.

If all relevant journeys began after enamel formation and left childhood inputs unchanged, detection by this route is zero for every sample size. [Lean](Lagoon.lean) checks the conditional count argument. Under that observation rule any adult travel count fits a fixed panel, and the number absent from the panel is free. The argument works equally for a mobile network and a largely sedentary community.

My starting reconstruction is repeated investment in lagoon settlements, with a childhood food supply often drawn from similar environments. The evidence supports a change of settlement locations as shorelines shifted. Whether the same families moved, what access they had to fishing grounds and who travelled beyond the lagoon remain open. The next comparison needs dated occupation and landing sites across successive shorelines, paired with evidence of transported materials and the survival of domestic deposits. An exceptional Baltic cemetery cannot supply the frequency of complex societies on vanished Pleistocene coasts.

## Reproduce

From this directory with curl, uv and Lean installed, run the following. The [script](lagoon.py) reads the public tables in memory and checks the workbook digest. The [output](lagoon.txt) contains aggregates. Excavation descriptions and the 39-person summary are separate readings of the linked reports.

```sh
uv run --python 3.13 --with openpyxl==3.1.5 python lagoon.py > lagoon.tmp && diff -u lagoon.txt lagoon.tmp
lean +leanprover/lean4:v4.36.0 Lagoon.lean
```
