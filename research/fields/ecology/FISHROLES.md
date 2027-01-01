# When the household that fishes also receives fish

> **Working reanalysis · open for review.** AI-assisted analysis of published percentages only. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fishing%20and%20receipt). The ranges describe possible overlaps under assumptions. They are not confidence intervals.

A household can harvest salmon, receive another kind of fish and give fish away in the same year. Each action can depend on access to different waters, equipment, labour and obligations to relatives. Counting producers and dependants as separate groups would miss much of this economy.

Across 22 community-years in northwest Alaska, **at least 63% of households both harvested and received fish**, averaging the community-year percentages equally. At least 48% gave and received. Yet the same tables allow every household that tried and caught nothing all year to have missed out on receipts, under the more permissive reading of fish use. They also allow every such household to have received fish.

## Who crosses between fisheries?

[Braem and colleagues, Alaska Department of Fish and Game, Technical Paper 433](https://www.adfg.alaska.gov/download/Technical%20Papers/TP433.pdf#page=51) report six communities in 2012 and eight in each of 2013 and 2014. I used the all-fish, salmon and nonsalmon rows of tables 3-2 through 3-7, 4-2 through 4-9 and 5-2 through 5-9. A year is a survey period. The same household can recur. These are survey responses, not a census of the region.

Here are bounds on the **mean percentage of all surveyed households** in each role. Successful harvesting requires an attempt. Harvest, receipt and giving each count as use. For each action the all-fish list is the union of the two fish categories. The second calculation additionally requires each use to involve harvest or receipt in that category that year.

| Household role | Allow other use | Require harvest or receipt |
|---|---:|---:|
| Harvested and received | 63.43–74.07 | 63.43–63.72 |
| Gave and received | 48.03–60.36 | 48.03–60.36 |
| Harvested just one category and received the other | 2.57–24.78 | 13.66–24.65 |
| Also gave from the category harvested | 0–24.78 | 0–24.65 |
| Received without trying to fish | 6.44–17.64 | 15.80–17.64 |
| Tried but harvested no fish and received some | 0–2.59 | 0.78–2.59 |

Receiving across categories is required even with the weaker assumptions. The figures permit zero households combining that pattern with giving from their own category. Even a positive count would leave the identities of partners, the direction of obligations and the timing unknown. Someone might process a relative's catch or draw on prior stores. The [report's use definition](https://www.adfg.alaska.gov/download/Technical%20Papers/TP433.pdf#page=44) includes taking, giving away and acquiring through gifts, barter or trade, and excludes purchases. It leaves room to ask whether all reported use maps to current harvest or receipt. The [network methods](https://www.adfg.alaska.gov/download/Technical%20Papers/TP433.pdf#page=30) also distinguish work from transfers of fish.

## Why a failed season is harder to see

In [Noatak in 2012](https://www.adfg.alaska.gov/download/Technical%20Papers/TP433.pdf#page=97), 91.6% tried, 85.5% harvested, 96.4% used fish and 90.4% received some. At the printed values, 6.1 percentage points tried without harvesting. Only 3.6 points were outside use. If all use requires harvest or receipt, at least 2.5 points must have tried, harvested nothing and received fish. Allowing other sources of use breaks that inference.

In a separate integer reconstruction, **39 of 1,626 household-year entries** tried without harvesting. Anywhere from 0 to 39 could have received fish, narrowing to 11–39 with the extra assumption. This denominator concerns failure across an entire period. The [hunting comparison](HUNTWIDTH.md) counted individual trips. A household that succeeded just once could have faced many empty trips. Annual receipt might precede failure, and the amount might be too small to relieve a shortage.

## Audit and replay

For each fish category enumerate binary combinations of the five actions. Pair the categories, derive all-fish actions and fit nonnegative weights over the combinations. Minimise and maximise each role separately in each community-year. Endpoints for different roles need not occur together. The main calculation permits each printed percentage to move 0.05 percentage points either way for rounding and uses continuous weights summing to 100. It assumes common respondent coverage and weights across the 15 percentages. Different question denominators could invalidate that assumption. It gives a small community the same weight as a large one.

For the integer check use the largest common denominator no greater than the [Table 2-4](https://www.adfg.alaska.gov/download/Technical%20Papers/TP433.pdf#page=42) sample that reproduces all 15 percentages by rounding. Three tables need smaller denominators under this rule. Kiana falls from 68 to 67 in 2013 and 73 to 71 in 2014, Buckland from 90 to 89 in 2014. Weighting or missing responses may matter. These are compatible counts, not recovered records. The percentage calculation avoids choosing these counts.

Run `sh replay_fishroles.sh` here with curl, uv and elan. An absolute path to the original PDF can be passed as the first argument. The [program](fishroles.py) verifies the source digest, extracts tables and checks integer solutions against every total. Compare the [report](fishroles.txt), [tests](test_fishroles.py) including exhaustive small-table enumeration and [Lean inequalities](FishRoles.lean) for the two overlap arguments. Lean does not check the survey assumptions or solver.

For ancient shores, carry forward the possibility that the same households held several roles. A productive patch could support a specialist crew while those crew members relied on other households for a different catch. These modern survey percentages cannot tell us how an ancient landing was governed or who was fed after an unsuccessful trip.
