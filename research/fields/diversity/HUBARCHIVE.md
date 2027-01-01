# Which older coastal genomes could inform the inland map?

> **Working source audit · open for review.** AI-assisted comparison of two public metadata releases and published genetic statistics. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Older%20coastal%20genomes). A verified copy of the exact v50.0 annotation file would help establish membership at the original study date.

[Marine ornaments and inland ancestry at Ostuni](OSTUNI.md)

**An older near-shore genome with strong inland genetic connections was already published in 2016.** Ostuni1 in southern Italy dates to about 27,600 years ago. Its location falls roughly 25 km from the modelled shore. It predates the 2021 release used as a starting point by [Vallini and colleagues](https://doi.org/10.1038/s41467-024-46161-7). The [hub workbook](HUBCOAST.md) has no group older than 20,000 years within 200 km of our reconstructed shores.

Publication establishes that this evidence existed. We could not retrieve the exact v50.0 archive from the original host. We cannot confirm membership in that version or why a particular genome was absent from the workbook. The authors also drew on data outside that release.

## What connects the coast and the interior?

[Fu and colleagues](https://doi.org/10.1038/nature17993) grouped Ostuni1 with Gravettian people from Central Europe. We rechecked two matrices in [their supplement, pp. 34–35](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/FuQ_nature17993-s1.pdf#page=34). Both compare sharing of genetic variants with Ostuni1 using an African reference. The question changes with the comparison set.

* Against nine alternatives in Table S5.1, the inland Věstonice16 sample is consistently closer to Ostuni1. All nine reported Z scores point the same way, ranging from 6.1 to 23.3. These tests reuse samples.
* Among six members of the Věstonice cluster in Table S5.2, none of 15 pairwise contrasts reaches an absolute Z of three. The largest is 2.6. This leaves uncertainty about the closest relative within the cluster.

Věstonice16 appears in the hub workbook about 873 km away and roughly 2,200 years earlier by the dates used here. That is a separation between finds. Shared ancestry can persist across that distance through many intermediate communities. The comparison cannot establish direct travel, its direction, coastal residence or transmission of a technology. It illustrates how ancestry shared across habitats could remain visible inland even if near-shore samples were scarce.

## How many near-shore records survive a coverage screen?

We used [Mallick and Reich's Allen Ancient DNA Resource, v54.1.p1 and v62.0](https://doi.org/10.7910/DVN/FFIDCW), described by [Mallick et al.](https://doi.org/10.1038/s41597-024-03031-7), via the [pinned Poseidon repackaging](https://github.com/poseidon-framework/aadr-archive/tree/7406a4162bbde48dbae41dc8e68381a30ce0116e). Only ancient 1240K annotation tables enter. Counts are labels within 100 km of modelled water divided by labels meeting the corresponding screen.

| Entire dated interval older than 20,000 years | v54.1.p1 | v62.0 |
|---|---:|---:|
| All qualifying labels | 4/40 | 11/57 |
| Archive PASS | 3/32 | 9/49 |
| PASS and at least 50,000 markers | 2/26 | 4/30 |
| PASS and at least 100,000 markers | 1/22 | 2/24 |
| PASS and at least 708,314 markers | 0/12 | 1/12 |

The final benchmark is the **observed minimum** among nine retained records older than 20,000 years in the workbook. Across all ages the minimum is 114,006. These are our sensitivity screens. A marker count depends on processing and gives only a rough indication of precision. The archive reports 315,029 and 271,512 for the selected Ostuni1 versions. The single v62 near-shore case at the highest benchmark is Paglicci 12, reported in [Posth et al. in 2023](https://doi.org/10.1038/s41586-023-05726-0).

The four near-shore labels in v54 map to just two coordinate pairs. The eleven in v62 map to six. Eight of the latter have 2023 as the selected version's publication year. Revised versions can change dates, coverage and quality flags, so subtracting the counts cannot measure new discoveries. For example, the v62 Malalmuerzo entry carries a critical flag, while the two Buran-Kaya entries pass with fewer than 51,000 markers each. Their [locations](HUBCOAST.md) remain informative even when their suitability for a particular genetic analysis differs.

## A date-unit problem in the metadata

We compared [Posth et al., table A.metadata_ind](https://pmc-oa-opendata.s3.amazonaws.com/PMC9977688.1/41586_2023_5726_MOESM3_ESM.xlsx) with the v62 repackaging across all ages. Of 105 simple numerical intervals with an average age, 103 had matching sample IDs under the study attribution. For 85 the signed calendar endpoints agree after conversion from years before 1950. For 12 the archive fields contain the original numbers with a minus sign. The remaining six differ in other ways.

For Paglicci 12, the source gives 29,104–28,678 calibrated years BP. The corresponding signed years are −27,154 to −26,728. The archive centre of −26,941 falls inside those converted limits and outside the supplied −29,104 to −28,678. All twelve affected centres fit the converted intervals. We used the source endpoints for these matches. The 100 km counts were unchanged. We have not located which processing step introduced this difference.

## Reproduce and interpret

We excluded groups labelled Neanderthal or Denisovan and required two ordered date limits entirely older than 20,000 years. A wide contextual interval extending to 5,000 BCE fails even when its midpoint looks old. For each Alternative_IDs value we prefer an exact PASS and then higher marker count. This gives 40 labels from 44 records and 57 from 85. Labels remain an imperfect way to identify people. We use interval midpoints and [the previous sea-level model](HUBCOAST.md), including a Black Sea water seed. The lower and upper global curves preserve the table's counts. Shore distance alone tells us little about food, political relations or subsistence.

Run `sh replay_hubarchive.sh` here with curl, sha256sum, uv and elan. The [replay](replay_hubarchive.sh) temporarily retrieves the inputs. [Python](hubarchive.py) calculates the [report](hubarchive.txt) and checks opposite signs across the affinity matrices. [Tests](test_hubarchive.py) cover dates and statistics. [Lean](HubArchive.lean) checks the calendar arithmetic. The archive comparison does not call genotypes or estimate an ancestral geographic centre.
