# Did people choose larger shells at El Mnasra?

> **Working reanalysis · open for review.** AI-assisted comparison of two published Moroccan shell inventories. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Shell%20size%20and%20breakage).

**Larger shells reached the cave than appear in the nearby fossil comparison.** The difference survives several ways of handling breakage. Whether people deliberately sorted shells by size depends on what the shore actually offered them.

Imagine returning from a meal on the rocks with empty shells collected for someone else. A large shell might be easier to thread, more visible on a garment or simply more likely to turn up on that particular beach. A worn strand could pass through several households before coming apart at a [short-lived camp](MNASRA.md). The cave records one stage in that history. The [dating models for unit 8](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0261282#pone-0261282-t004) span the period around 100,000 years ago, with considerable uncertainty across subunits.

## Which shells enter the comparison?

The [2026 study, Figure 8 and accompanying text](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0338785#pone-0338785-g008) reports 209 of 272 *Tritia cf. gibbosula* with measurable length and width. In the [cave inventory](https://doi.org/10.1371/journal.pone.0338785.s007) all 272 have numeric entries, including partial dimensions. Exactly 209 have overall shape type a. Only 201 carry both complete width and complete height flags, of which 189 have type a. The flags and shape labels answer different questions. I cannot identify the original measurement subset from its size alone.

The [natural deposit at Dar es Soltane](https://doi.org/10.1371/journal.pone.0338785.s008), about 8.5 km north, has 44 entries. Of these, 35 have dimensions and 24 have type a. Height follows the workbook column corresponding to the paper's length. Each percentage compares every cave shell with every reference shell in that row, giving half credit for ties.

| Cave and reference subsets | Mean width difference | Mean height difference | Cave wider | Cave taller |
|---|---:|---:|---:|---:|
| Both flags complete vs measured, 201 × 35 | +1.47 mm | +2.07 mm | 84.2% | 87.0% |
| Type a vs measured, 209 × 35 | +1.49 mm | +2.02 mm | 84.2% | 85.6% |
| Both complete and type a vs type a, 189 × 24 | +1.32 mm | +1.81 mm | 80.0% | 82.8% |
| Every recorded cave value vs measured, 272 × 35 | +1.45 mm | +1.69 mm | 83.5% | 80.5% |

The six dated excavation campaigns each show the same direction for the complete pairs against the pooled natural comparison. Year code zero is reported separately. These are repeated comparisons with one reference deposit. Neither the pairs nor the campaigns are independent shore samples. The [output](shellsize.txt) gives conventional pooled and Welch two-sided t tests for comparison with the paper. Neither test accounts for shared origin or several shells coming from one ornament.

## How much could missing material change?

I treated partial cave readings as lower bounds, then made all nine unmeasured natural shells larger than every cave specimen. With the 35 measured reference values fixed, the cave still wins **66.4% of width comparisons and 64.1% of height comparisons**. Even under that adverse assignment erasing the majority would require increasing at least eight measured reference widths or seven heights. These are minimum counts when each changed value can move arbitrarily far.

There is a specific reason to check this assumption. Eleven measured reference shells fall outside type a, including one labelled as a broken fragment. The reference workbook lacks the cave's dimension-specific completeness flags. Keeping the nine unknowns at the adverse extreme, I added the same amount to each of those eleven readings, separately by dimension.

| Added to each of eleven natural shells | Cave wider | Cave taller |
|---|---:|---:|
| 1 mm | 60.2% | 60.7% |
| 2 mm | 53.0% | 55.4% |
| 3 mm | 48.5% | 49.8% |

On a hundredth-millimetre grid the first shifts reaching or crossing half are 2.58 mm for width and 2.95 mm for height. These are stress tests, with no estimate of actual material lost. If all 20 reference shells outside type a can have arbitrarily large original dimensions, the lower limits fall to 43.4% and 41.5%. The bounds concern catalogued objects only. Shells destroyed entirely or missed during recovery are outside them.

## What survives historically?

I give more weight to a difference in the two surviving collections than to a common standard for ornament size. The study notes possible mixing of two species in the fossil deposit and uncertainty about the original populations. A different beach, time or species mix could shift size before anybody picked up a shell. [Perforation choices](CARRIED.md), wear and [movement inland](ORNAMENTS.md) offer additional evidence about how objects travelled. Even a strong size preference would leave room for household collecting, exchange and specialist production.

Run `sh research/fields/ecology/replay_shellsize.sh` from the repository root. The [replay](replay_shellsize.sh) fetches both workbooks. [Code](shellsize.py) and the [cave reader](mnasra.py) verify their hashes. [Tests](test_shellsize.py) check ties, extreme assignments, the mean threshold and minimum counts by exhaustive search on small examples. [Lean](ShellSize.lean) checks a bound on lost comparison points and the integer crossings conditional on the computed counts. It cannot determine the missing dimensions.
