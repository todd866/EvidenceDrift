# Who connects a millennium of Soqotri history?

> **Working source audit · open for review.** AI-assisted reanalysis of published chronology and pairwise statistics. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Soqotra%20chronology). Clarification of the numeric dates in Supplementary Data 2 would help future users.

[What does the small Indian ancestry estimate tell us about trade?](SOQTRADE.md)

**One person provides the late endpoint.** Of 27 people in the main ancestry group, 16 have direct dates. Fifteen have mean dates between 668 and 1168 CE. The sixteenth has a mean date of 1762 CE. Every directly dated comparison in that group spanning more than 500 years by the means depends on this person.

[The Soqotra study](https://doi.org/10.1038/s41559-024-02322-x) describes a comparatively stable gene pool over roughly a millennium despite maritime trade. Its strongest evidence concerns shared ancestry among people buried on the island. How often visitors joined resident families is harder to recover. The foreign inscriptions the paper discusses at Hoq cave date from the second century BCE to the sixth century CE. Even the earliest reported direct interval starts in 641 CE. The cemetery sample cannot measure how many of those visitors stayed, had children, or taught navigation and commerce.

## Two chronologies in one workbook

![For 16 directly dated members of the main group, crosses mark the sample summary, circles the dating table, grey lines the reported intervals and dotted lines differences in means. One observation sits far to the right.](soqotra.png)

In the [published workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC11009077.1/NIHMS1961394-supplement-Supplementary_Data.xlsx), Supplementary Data 2 says the numeric fields for direct dates give the OxCal mean and standard deviation. For **10 of 18** directly dated people those fields disagree with Data 3. Six have 900 ± 144 years before present in Data 2, four have 1050 ± 87. The differences in means range from 4 to 382 years. All 18 written date ranges agree across the sheets. The discrepancy does not establish which fields the authors used in other analyses.

We use Data 3 because it reports the calibration summaries with the dates. Calendar means equal 1950 minus the reported mean in years before present. The lines show the outer bounds supplied in the workbook. They cannot recover the probability density within each range.

- Nine discrepancies affect the 16 directly dated members of the main group. Using Data 2 instead makes the first mean 722 CE and shortens the span without the last person to 446 years.
- The latest interval is 1660–1950 CE. The preceding direct intervals end by 1220. Even the contextual ranges in the main group end by 1300. The break in dated coverage survives the choice of summary.
- Using Data 3 means, 14 pairs span at least 600 years and four span at least 1,000. Requiring more than 600 years between the nearest interval bounds leaves nine pairs, all sharing that same endpoint.

## How similar were the sampled residents?

Data 4 reports all 496 pairwise qpWave comparisons among 32 people. These test whether two people have compatible ancestry relative to a reference panel. [Supplementary Note 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC11009077.1/NIHMS1961394-supplement-Supplementary_Information.pdf) describes one outlier. We reproduce its five comparisons above .05 and keep the authors' distinction between the 32 tested people and the 27 used as a group after also removing four first-degree relatives. The paper separately reports p = .003 comparing the outlier to the pooled group.

Extended Data Figure 1 uses .01 for the pairwise comparison. Connect two people whenever their p-value falls below that cutoff. We searched for the largest subset with no such connection. This asks how far the literal pairwise criterion extends. Members of a subset need not share one demographic history.

| Panel | Pairs below .01 | Largest subset with none | Bonferroni / Benjamini–Hochberg discoveries at .05 |
|---|---:|---:|---:|
| All 32 | 67 / 496 | 22 | 0 / 35 |
| Excluding the outlier | 50 / 465 | 22 | 0 / 0 |
| Main 27 | 30 / 351 | 20 | 0 / 0 |
| Directly dated 16 in main group | 15 / 120 | 13 | 1 / 2 |

The adjustments use all pairs **within each row**. Selecting a smaller family of tests changes the threshold. The dated subset is exploratory and overlaps the other rows. Shared people, relatives and reference groups make the tests dependent. Benjamini–Hochberg is a sensitivity check here. Its usual error guarantee requires assumptions about dependence. Among the 15 comparisons involving the late endpoint, two fall below .01 and the minimum is .00626.

Thirty nominal discrepancies deserve attention even though no specific pair in the main panel survives either correction. Sorting by the number of targeted markers covered does little to isolate them. The 20 better-covered people account for 15 of 190 pairs below .01 within that subset, versus 15 of 161 pairs involving at least one of the other seven. The published tests give no estimate of ancestry change per century. Failure to reject cannot establish equivalence.

## What survives for a history of exchange?

An island can be central to shipping while a few resident families transmit much of its local ancestry. A later arrival can also inherit a similar genetic profile from a connected mainland population. The authors' Hadramawt affinity and the long gap in observation allow both histories. Ports, inland refuges and burial communities need separate chronologies. As in [Bahrain](TYLOS.md), finding a genetic connection is easier than reconstructing who controlled access to resources or how skills moved. Neither island sample dates the origins of Pleistocene seafaring.

## Reproduce

Run `sh replay_soqotra.sh` here with curl, uv and Lean via elan. The [script](replay_soqotra.sh) fetches the workbook into temporary storage. [Python](soqotra.py) checks its hash, joins Data 2, 3, 4 and 14, and regenerates the [aggregate results](soqotra.txt) and chart. [Tests](test_soqotra.py) compare the subset search against enumeration on all 1,024 five-vertex graphs. [Lean](Soqotra.lean) checks the conditional endpoint bounds. No genetic inference follows from the arithmetic alone.
