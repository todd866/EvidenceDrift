# Did food traditions follow maternal lines at Matjes River?

> **Working reconstruction · open for review.** AI-assisted exploratory reanalysis of published tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Matjes%20River%20lineages). Independent checks of dating, tissue history and the workbook count are welcome.

[Follow-up — the dating history reproduces all three groups](FORECAST.md)

**Eight people buried at Matjes River fall into three maternal branches. Grouping them by those branches gives the closest dietary resemblance of all 280 ways to divide the sample into groups of those sizes. Yet no two people in the same branch have overlapping published date intervals.**

That combination changes the historical question. We cannot watch relatives sharing a meal here. We can ask whether people who came back to the same shelter centuries apart retained different ways of getting food. A family might teach its children to visit a particular stretch of shore. Another family could arrive from elsewhere with different techniques. Or people living in different centuries might simply have encountered different prey. The evidence has an unusually strong local pattern and very little power to choose among those histories.

## What was measured?

I joined the eight Matjes River entries in [Supplementary Data Files 1 and 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM3_ESM.xlsx) of the [southern African genome study](https://doi.org/10.1038/s41586-025-09811-4) by sample ID. The first file gives mitochondrial classifications. The second reports radiocarbon dates and carbon and nitrogen isotope ratios. I used the printed isotope values without estimating seafood percentages. Both food sources and their local isotope baselines can change. The tissue sampled also matters.

All eight mitochondrial labels begin L0d. At the next branch, L0d1, L0d2 and L0d3 contain three, three and two people respectively. These categories describe deep maternal ancestry. Neither a shared branch nor a matching full label establishes a recent family relationship. [At Ajvide](AJVIDE.md), even close relatives can have different maternal labels.

I measured the distance between two food signals as the square root of the sum of squared differences in δ¹³C and δ¹⁵N, with both in per mil. Seven pairs within branches average **1.25‰** and the other 21 average **2.91‰**. Dropping each person in turn leaves the between-branch average higher by 1.33–1.85‰.

## How unusual is the alignment?

For each partition I summed the seven distances within groups. Exchanging the two groups of three makes no difference. That leaves 28 choices of the pair and ten ways of splitting the other six. Small sums mean more similar food signals within groups.

| Comparison | Partitions | As close or closer |
|---|---:|---:|
| All arrangements of 3, 3 and 2 | 280 | 1 |
| Hold the number of earlier and later entries in each group fixed, allowing exchange of the triples | 90 | 1 |
| Require summed age gaps no greater than observed | 198 | 1 |
| Both restrictions | 70 | 1 |
| Keep the previously dated trio together | 10 | 1 |

Earlier and later split at 4,500 conventional radiocarbon years BP, as in the [bay comparison](ESTATES.md). Ages in this search are uncalibrated. All dates in the overlap check below use the calibrated ranges in File 2. At the observed branch sizes, carbon alone gives 34 of 280 arrangements at least as compact and nitrogen alone gives four. Adding absolute differences instead of squaring them gives one, even with either isotope weighted twice as heavily.

**This rank emerged while exploring the data.** The branch depth, distance measure and date restrictions were not registered in advance. The 280 rearrangements are a description of these eight entries. They cannot establish a probability of inheritance. Removing entries below 20× mitochondrial coverage leaves six entries and only 15 possible partitions with the same retained group sizes. The observed one still ranks first. At 50× only one within-group pair survives.

### The strongest confound

The three previously dated entries marked with two stars in File 1 are exactly the L0d1 branch. The other five include bone and tooth roots. Different sampling histories can mimic a lineage effect. Keeping the three together removes all information about why those particular three resemble each other. Among the five others the observed split is the closest of ten, and both people in the smaller branch have the highest nitrogen measurements in the sample.

I shifted the prior trio together by every combination of tenths of a per mil within ±0.3 for carbon and ±0.5 for nitrogen. All 77 shifts preserve first place. Doubling both limits preserves it in 257 of 273 cases, with worst rank three. In a separate simulation, independent uniform offsets within the smaller limits preserve first place in 19,447 of 20,000 draws. At twice those limits the count falls to 11,173. The smaller scales come from the [analytical description on pp. 11–12](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM1_ESM.pdf#page=12). Neither experiment estimates actual errors across laboratories or the consequences of comparing different tissues.

## What if we require a closer maternal match?

Exactly two pairs have identical full printed labels. Their conventional radiocarbon ages differ by 600 and 700 years. The nearest ends of their calibrated intervals are **322 and 680 years apart**. Among all 28 pairs only one has overlapping intervals, and its labels differ even at the broad branch level. The study did not apply individual marine reservoir corrections. Marine food can affect the dates as well as the isotope comparison, so the gaps do not rule out every alternative chronology.

The two exact matches look less distinctive. Of 210 choices of two disjoint pairs, 15 give an equally small or smaller total food distance. Of the seven choices at least as close in summed radiocarbon age, two do. Even a striking result at one branch depth need not improve when the ancestry label gets more specific.

## Does it travel?

I repeated the broad comparison on the remaining 14 L0d entries with dietary data, pooling different sites. The mean within branches is **5.86‰** against **5.41‰** across branches. Of 18,018 assignments to groups of five, eight and one, 10,948 give a within-group sum at least as small. These people span other environments and mostly more recent periods. This is a check on generalisation, with no second matched shelter series.

For a changing coast I would keep two histories in play. Rights to particular foods could persist through extended families even when people used the same shelter. Alternatively, successive groups could have relied on different foods and burial places as the coast changed. [The Cape terrain](NEIGHBOURS.md) gives both histories room. The alignment here makes the first worth investigating. The dates and sampling history keep the second competitive. Neither gives a reason to treat maternal ancestry as a biological cause of diet, an indicator of rank or a proxy for facial form.

## A separate count to reconcile

In [PMC12872451 version 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/PMC12872451.1.xml) the text gives 25 of 28 for L0d. My reading of [Extended Data Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_Tab1_ESM.jpg) and the workbook gives 23 L0d, two L0a, one L0g and two L3d. The table and workbook report the same study. This discrepancy awaits independent review. Both counts give a large majority. The Matjes comparison uses the eight site entries directly and is unaffected.

## Reproduce

Run [replay_maternal.sh](replay_maternal.sh) with sh, curl, uv and Lean via elan. The [code](maternal.py) verifies the XML, image and workbook digests, checks the text and counts the spreadsheet. The image comparison was visual. [Output](maternal.txt) includes age restrictions, coverage cuts, branch depths and offset scenarios. Distances in the first part use tenths of a per mil. [Tests](test_maternal.py) enumerate labelled assignments independently and check dates and totals. [Lean](Maternal.lean) checks conditional arithmetic for the count, date separation and opposite ordering. No individual records are distributed.
