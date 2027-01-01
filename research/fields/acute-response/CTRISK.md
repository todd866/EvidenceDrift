# Can the steps and censor marks describe the same 27 people?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCTRISK.md). Please use public evidence only.

[Huang et al. (2025)](https://link.springer.com/article/10.1186/s12964-025-02369-8) report 27 low and 27 high CTHRC1 cases in Table 1. Figure 10H shows survival in their own cohort. **If the blue curve uses that 27-person group**, its steps alone admit an ordinary Kaplan–Meier history. Including 12 visible censor marks rules it out at the precision tested below. This question is independent of the [stage and node check](HCCSTAGE.md).

The figure legend does not give group sizes for H. A different cut point, risk population, plotting convention or reading of the raster could change the result. The separate database curve in 10I is outside this test.

## How to check the plot

[Figure 10H](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376455/#Fig10) is on PDF page 24. The [checker](ctrisk.py) pins the PDF and reads its embedded 1761 × 2540 image. Coordinates start at the top left with 2020 subtracted from y. The zero-survival tick is near y = 451. The five successive blue levels used for the proof are approximately 196, 214, 232, 250 and 287 at x = 831, 853, 861, 882 and 948. Allow ±2 pixels per level and ±1 for zero.

We read three earlier drops at minimum and select just these blue vertical tick centres, interpreted as distinct right-censoring times.

| Period | x coordinates |
|---|---|
| Before the first of the three middle drops | 808, 818, 837 |
| Between the middle sequence and final drop | 875, 897, 904 |
| After the last drop | 977, 986, 993, 1025, 1074, 1093 |

These are manual readings. The script checks colour and vertical extent. It cannot establish what the marks mean. Assume ordinary unweighted survival with no delayed entry, each selected jump representing one event time with ties allowed. Unmarked censoring between jumps is allowed.

## Where the arithmetic fails

For d events among r at risk, the fraction of remaining survival lost is d/r.

1. At most 21 people remain before the middle sequence, given three earlier drops and three censors. Each middle drop measures at most 22 pixels against at least 252, 234 and 216 remaining pixels respectively. With at most 21, 20 and 19 at risk these must each be single events.
2. The last drop loses 33–41 of 198–204 remaining pixels. With at least six survivors, one event could lose at most 1/7, too little. Two or more events require at least ten at risk given the upper bound 41/198.
3. Three intervening censors therefore put at least 16, 15 and 14 at risk at the middle drops. At least (15/16)(14/15)(13/14) = 13/16 of the starting survival must remain. The largest allowed loss is 258 × 3/16 = 48.375 pixels. The observed loss is at least 50.

[Lean 4.37.1](CtRisk.lean) proves the integer constraints incompatible, including the product bound. The proof assumes the readings above. A separate exact-fraction search uses the nominal axis and eight steps, including early levels 158, 171 and 183. Ignoring marks, a fit exists within one pixel. Enforcing the subset, none exists within three pixels. **At four pixels a fit exists**, with successive risk sets 27, 23, 21, 18, 16, 15, 14 and 10 and two events on the last drop. This fits the selected constraints only. It is not a reconstruction of patient data.

## A separate reporting error

[Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12376455/#Tab2) prints a univariate hepatitis B surface antigen hazard ratio of 1.20 with interval 0.34–1.18. Rounding cannot put the point estimate inside that interval. This is a different row from CTHRC1.

Neither observation establishes that the biomarker association is false. To check the reported log-rank result, the decisive aggregate data would be group definitions, starting sizes and numbers at risk, events and censors by time for both arms. We have not recalculated that result.
