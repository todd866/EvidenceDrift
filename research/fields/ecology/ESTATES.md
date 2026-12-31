# Could relatives on opposite sides of the bay eat differently?

[Who did the work of chewing?](../face/MILLING.md)

[Did food traditions follow maternal lines at Matjes River?](MATERNAL.md)

> **Working reconstruction · open for review.** AI-assisted comparison of published isotope and ancient DNA study tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20burial%20dates)

Suppose two households have relatives across the estuary. A marriage gives someone a place to stay and an obligation to help with a catch. It might still take years to acquire the right to hunt at a particular colony. Children could inherit kin on both sides and learn a different way of making a living on each.

The [Plettenberg Bay comparison](BAY.md) left open whether the neighbours with different diets lived there at the same time. The [southern African genome study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12872451/) offers a second way into that question. Its dating table contains dietary isotope measurements linked to the Matjes River samples. **Restricting the comparison to dated material makes the dietary contrast sharper. The data still leave kinship across the bay unmeasured.**

## What changes when we require a date?

I used ages of 2,000–4,500 conventional radiocarbon years BP, before calibration, to select entries on a common scale. This follows the broad period of the [territorial interpretation](https://doi.org/10.1086/504163). It does not duplicate that study's sample. I compared dated Robberg entries from [Muller, Table 5.6](https://open.uct.ac.za/bitstreams/489812f4-0d46-4af6-8858-96e617ad224b/download#page=70) with Matjes River entries in [Supplementary Data Files 1 and 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM3_ESM.xlsx). The Robberg carbon column is collagen δ¹³C. The workbook labels its carbon and nitrogen measurements IRMS.

| Sample | Entries | Radiocarbon ages BP | Mean δ¹⁵N (‰) | Mean δ¹³C (‰) |
|---|---:|---:|---:|---:|
| Robberg, selected period | 6 | 2,570–3,980 | 16.08 | −12.35 |
| Matjes, selected period | 3 | 2,970–3,570 | 13.10 | −13.53 |
| Matjes, older entries | 5 | 4,860–9,020 | 15.10 | −14.20 |

Every selected Robberg nitrogen value exceeds every selected Matjes value. Carbon is higher at Robberg in 16 of 18 comparisons. Those comparisons reuse nine measurements. **The five older Matjes entries have mean nitrogen two parts per thousand higher than the later three.** Assigning a permanent food economy to a place from one period would miss that variation. Changes in sampled tissues, ages at tissue formation, food webs, laboratory methods or the people chosen for dating could contribute. The older five span over four millennia.

This complete nitrogen separation differs from the overlap in the earlier [36-measurement comparison](BAY.md). Both the date restriction and the source of the Matjes observations changed. We cannot assign the change to chronology alone. The older thesis explicitly notes that a single museum number can cover multiple skeletons ([printed p. 49](https://open.uct.ac.za/bitstreams/489812f4-0d46-4af6-8858-96e617ad224b/download#page=60)). I did not join those isotope rows to the genome study by museum number.

## Which observations are independent?

The genome workbook identifies eight Matjes entries. I linked its two sheets by sample name and checked the laboratory code prefix. Of the three in the chosen period, two cite earlier work including the [2006 dating study](https://open.uct.ac.za/handle/11427/20177). One is marked new. One of the three has a suffix difference in the museum number between sheets. Requiring identical strings leaves two entries and a 3.18‰ nitrogen difference. Omitting the known tooth-root measurement leaves two and a 2.83‰ difference. The two older-source entries lack element descriptions on the dating sheet. The tissue used to extract DNA need not be the tissue used for isotope measurement.

Only one of the three was used in the diploid analysis. None of the 28 new genome entries is labelled Robberg or Plettenberg Bay. **These tables provide zero cross-bay genome pairs for a kinship comparison.** A genome assigned to Matjes does not turn a Robberg diet measurement into an ancestry observation. Nor does the reappearance of earlier dates provide an independent replication.

## How close can the dates come?

I tried every assignment of the three Matjes entries to three distinct Robberg entries. There are 120 ways. Even the three lowest Robberg readings average 2.37‰ higher in nitrogen than the Matjes three. Across assignments the mean carbon gap ranges from 0.80 to 1.57‰. A uniform relative nitrogen offset of 1.6‰ would erase the smallest individual gap. It would take at least 2.37‰ to erase the smallest three-pair mean gap, rounded to two decimals. These are sensitivity thresholds, with no estimate of the actual offset.

For each possible number of pairs, choose the assignment that makes its largest age difference as small as possible. Each burial can appear at most once.

| Distinct pairs required | Smallest achievable worst gap in radiocarbon years | Remaining gap allowing twice each quoted error on either side |
|---|---:|---:|
| One | 35 | 0 |
| Two | 190 | 0 |
| Three | 370 | 190 |

The third comparison is the difficult one. The [genome study supplement, PDF p. 13](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM1_ESM.pdf#page=13) explains why the authors omitted individual marine reservoir corrections. Marine food can make a measured age older than the calendar history of interest. Diet and apparent age can therefore be linked.

I allowed one common relative shift between sites, holding sample membership fixed. With reported centres alone even the best shift leaves a worst gap of 195 years. With twice each quoted error, all three pairs can overlap only by moving Robberg **570–630 radiocarbon years older relative to Matjes**, the opposite direction to making Robberg younger on the assumption of a larger local marine correction. Within ±500 years the smallest remaining gap is 43 years. The search compares age intervals. It supplies neither a calendar chronology nor an estimate of the probability of shared lifetimes. Corrections can differ between individuals, and higher nitrogen can reflect prey type even at similar marine intake.

## What kind of boundary?

My leading interpretation is that the two burial samples reflect different patterns of routine provisioning. The contrast survives considerable freedom to pair dates. A colony controlled by one community could produce it. So could a shared society in which households repeatedly use the grounds closest to home. A succession of different occupations remains possible because a good pair of dates is easier to obtain than three.

The consequential distinction is between **rights that matter every week and rights that matter once in a generation**. A family could have refuge on the far shore during a crisis without normally receiving any of its seal meat. Even close relatives with different diets would leave room for exclusive hunting rights. The more informative comparison would connect kinship on both sides with childhood residence, changes of diet within a lifetime and the season in which each landing was occupied.

For earlier coastal histories, this gives a reason to consider networks with several local economies and overlapping political obligations. It offers no direct evidence of inheritance rules, violence or seafaring 100,000 years ago.

## Reproduce

Run `sh replay_estates.sh` here with curl, uv and Lean via elan. The [script](replay_estates.sh) retrieves the two tables or uses local files specified by `BAY_PDF` and `GENOME_BOOK`. [Python](estates.py) checks both hashes, enumerates assignments and compares integer shifts with exact interval bounds. For each assignment the largest lower endpoint minus the smallest upper endpoint, clipped at zero, is the distance to close. Allowing an extra gap on both sides closes twice that gap. [Lean](Estates.lean) checks this algebra and the nitrogen offset bound conditional on the inputs. [Tests](test_estates.py) check column totals, distinct use and the extrema. [Recorded output](estates.txt) uses positive shifts for younger Robberg ages. No individual records are distributed here.
