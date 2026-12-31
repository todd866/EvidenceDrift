# What counts as the same treatment in a frozen transfer trial?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fregimens.md). Please use public evidence only.

The [live-birth network](birth.md) connects five trials through one apparently common arm, intramuscular progesterone (IM). In fact the five arms use four different daily doses. Two trials also document oral dydrogesterone (DYD) in both arms. The [review](https://doi.org/10.1002/uog.29302) asks about treatment categories. We ask a narrower clinical question. Which specific regimens can be compared without assuming that dose and background therapy make no difference to relative effects?

## Protocols behind the labels

Amounts are mg per day unless specified. VS denotes vaginal suppositories and VG vaginal gel. The background flag records documented shared DYD in the crosswalk. An unflagged study could have other background care.

| Source | IM | Other arms | Shared DYD |
|---|---:|---|---|
| [22](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801214/) | 60 after escalation | Same plus hCG | 20 |
| [33](https://pubmed.ncbi.nlm.nih.gov/33992421/) | 50 | VS 400, or VS 400 plus IM 50 every third day | — |
| [36](https://pubmed.ncbi.nlm.nih.gov/36153226/) | 100 | DYD 40 or VG 180 | — |
| [37, section 2.2](https://oaji.net/pdf.html?n=2016%2F3578-1481509806.pdf#page=2) | 100 | DYD 40 or VS 800 | — |
| [44](https://pmc.ncbi.nlm.nih.gov/articles/PMC4519178/) | 40 | VG 90 | 20 |

Trial 33 changes injection frequency as well as adding VS to the daily IM comparator. Its combination versus VS comparison does isolate the addition of intermittent IM under this coding. Treating both comparisons as pure component changes would misdescribe the experiment.

## Fixed questions, different assumptions

Start with 13 trial arms. Among 78 unordered pairs, 13 have the same broad label. Keep the other 65 fixed. Eleven are within trials and cover eight of the 15 possible label pairs. Multiple pairs can encode the same contrast. These are counts of questions, not independent observations.

| Treatment identity | Nodes | Connected groups | Supported / 65 | Survive every single study deletion | Label pairs with any / all versions supported out of 15 |
|---|---:|---:|---:|---:|---:|
| Review label | 6 | 1 | 65 | 42 | 15 / 15 |
| Label and shared DYD flag | 8 | 2 | 36 | 16 | 12 / 3 |
| Label and nominal dosing | 11 | 4 | 18 | 4 | 9 / 0 |
| Label, nominal dosing and shared DYD | 11 | 4 | 18 | 4 | 9 / 0 |
| Each study arm distinct | 13 | 5 | 11 | 0 | 8 / 0 |

The last two refinements of the label cannot separate the contributions of dose and co-therapy here. The dose split already separates all flagged from unflagged nodes. Deletion removes study edges while retaining the original targets. Four surviving questions represent just one repeated comparison, IM 100 versus DYD 40 in trials 36 and 37. A [subsequent primary-source check](pilot.md) confirmed the latter protocol. Matching daily totals can still conceal differences in administration timing.

## What a trial could add

With dosing and shared therapy explicit, the groups are {22}, {33}, {36, 37} and {44}. Only three of ten IM versus VS arm pairs connect. None of the two combination versus gel pairs connect. A direct comparison of daily IM 50 versus 100 under matched background care would link the second and third groups if these nodes transfer. That would restore 15 arm pairs, the largest possible gain from one link, taking coverage to 33/65. Three independent links are needed to connect all four groups. Other links between the same two groups tie on coverage. A clinical priority ranking would also require expected benefits, uncertainty, safety and feasibility.

For scale, using the [reconstructed counts and their caveats](birth.md), the crude VS versus IM live-birth odds ratios are 0.47 (95% Wald interval 0.33–0.67) in 33 and 0.85 (0.38–1.88) in 37. Compute odds as events divided by non-events and log variance as the sum of reciprocals of the four cell counts. Trial 37's original table confirms the labels but its analysis denominators require care. These comparisons cannot isolate a dose effect. A disconnected graph leaves relative levels between groups free even if within-trial estimates become exact. This remains true independently of the [league table direction issue](fertility.md). A class average can still be useful if its target mix and transport assumptions are justified.

[Plan](regimen_plan.md) · [Checker](regimens.py) · [Path proof](ComponentPath.lean). The checker verifies every pair against an exact linear certificate. Protocol coding is manual. Connectivity assumes consistent relative effects across matching nodes and does not check populations, timing, adherence, statistical precision or generalisability.
