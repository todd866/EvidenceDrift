# Why the share of divers rose as the number of younger divers fell

> AI-assisted working analysis · open for review. Recalculation of published aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Jeju%20diver%20counts). The exact census dates and rules about who counted as active would help most.

An observer asking how important diving was to fishing on Jeju could reach a very different conclusion from one asking how often diving overlapped with childbearing. Between 1970 and 2016, women divers rose from **59% to 81% of people counted in fishing**. The wider fishing workforce shrank faster than the diving workforce. Over the same interval, the number of divers under 50 fell from **12,190 to 58**.

I recalculated both series from [the 2018 ERAHS presentation, slides 4–5](https://www.giahs-minabetanabe.jp/erahs/assets/pdf/Symposium3_YooChul_In.pdf#page=4). The slide on fishing cites Jeju's 2017 maritime and fisheries yearbook. The age slide lists counts and percentages. All six sets of age counts sum to their respective totals, counting the blank under 30 in 2010 as zero and using the six bands starting at 30 in 2016.

| Year | Divers | Divers under 50 | Under 50 among divers | Divers among fishing workers |
|---|---:|---:|---:|---:|
| 1970 | 14,143 | 12,190 | 86.19% | 58.97% |
| 1980 | 7,804 | 5,501 | 70.49% | 63.88% |
| 1990 | 6,827 | 3,311 | 48.50% | 63.00% |
| 2000 | 5,789 | 1,285 | 22.20% | 72.58% |
| 2010 | 4,995 | 125 | 2.50% | 78.30% |
| 2016 | 4,005 | 58 | 1.45% | 80.63% |

## Could everyone simply have aged in place?

Assume the same counting rules, one entry per person and exactly twenty years between age measurements. Anyone under 50 in 2000 had to be under 30 in 1980. Only 764 divers were that young in 1980. Even if every one continued, **at least 521 of the 1,285 younger divers in 2000 (40.54%) were absent from the earlier count**. Total diver numbers fell by 2,015 over those years. A declining occupation can still draw in substantial numbers of people.

Even treating the published tenths of a percent as the only age information gives a floor of 512 after allowing for rounding. A second comparison has more slack in the dates. The twelve divers aged 30–39 in 2016 would all have been under 30 in 2000, when only three divers were that young. At least nine were absent then.

Absence can mean first entry, return to work, migration or a change in registration. We have no family links. The first bound is sensitive to age conventions and timing. If the interval were just short of twenty years, some women already 30 at the earlier count could qualify. Allowing k additional eligible women lowers the guaranteed minimum to max(0, 521 − k). The grouped table cannot resolve that boundary.

## How can the expertise survive?

The presentation describes cooperatives controlling access, days, hours and equipment. At Hansu-ri, groups included divers of different skill levels (slides 8, 10 and 12). [UNESCO's account](https://ich.unesco.org/en/RL/culture-of-jeju-haenyeo-women-divers-01068) describes teaching through families, associations, cooperatives and schools. These arrangements offer ways to pass detailed local knowledge to newcomers even as the workforce ages. The counts cannot tell us which route predominated.

For the [selection simulation](ISLANDWORK.md), the relevant quantity for a pregnancy-specific benefit is the fraction of pregnancies exposed to diving, weighted by reproductive outcomes. Neither column of percentages supplies it. Under 50 is a broad reporting band that includes women who never became pregnant. A diver counted at 70 could have spent decades diving earlier in life. Estimating historical exposure would require age-specific participation among all island women, timing of births and work during pregnancy. Using today's workforce as a constant for 45 generations could hide enormous changes within even two generations. The same problem applies to inferring ancient exposure from evidence that a settlement depended on seafood.

## Check the calculation

Run `sh replay_cohorts.sh` with curl, sha256sum, uv and elan. The [replay](replay_cohorts.sh) checks the source PDF hash, [extracts both tables](cohorts.py), checks totals and rounded occupational shares, compares [results](cohorts.txt) and runs [Lean](Cohorts.lean). The proofs check the two lower bounds and percentage sensitivity conditional on the eligible pools. Matching dates and consistent definitions remain historical assumptions.
