# Which parts of a fishing coast survive in the Danish inventory?

> **Working analysis · open for review.** AI-assisted check of a published inventory. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Danish%20underwater%20inventory). A dated export connecting the chapter text to the table would help.

Imagine a family that lives near a channel, maintains a fish trap there and buries relatives farther inland. A survey team looking for channels where fish could be trapped has a good chance of finding their work. A study requiring dated human remains can pass over the very same community. The Danish underwater inventory lets us measure how much the picture changes with the evidence we require.

**The inventory has at least 22 more Mesolithic than Neolithic settlement records even under the most adverse reassignment of uncertain dates. The same guarantee fails for human bone.** This result concerns recorded places and finds. Population size, duration of occupation and the fraction of people recovered are separate questions.

## What counts as evidence?

I used [Table 3.2](https://link.springer.com/chapter/10.1007/978-3-030-37367-2_3/tables/2) of the 2020 synthesis. I kept its categories fixed. The last column subtracts the Neolithic count and every record in either uncertain date category from the Mesolithic count. For that bound, even a record labelled only prehistoric can go to the Neolithic.

| Evidence required | Mesolithic | Neolithic | Smallest possible difference |
|---|---:|---:|---:|
| Any record | 683 | 122 | −280 |
| Settlement evidence | 160 | 6 | +22 |
| Single unstratified find | 496 | 107 | −275 |
| Grave or human bone category | 14 | 2 | −17 |
| Wood or bone present | 72 | 10 | +4 |

The last row overlaps other categories. A human bone record need not contain usable DNA or represent a single person. A settlement designation can include toolmaking debris or features left by repeated work. Several records may belong to one community. The periods span different lengths of time and much of the land occupied during them has had a different history of flooding. These are counts without a correction for time or area.

The figure of 22 follows from 160 − (6 + 19 + 113). Conversely, just 13 of the 29 undated human bone records entering the Neolithic, with the others still unassigned, would put its count ahead. It would be easy for a [genetic reconstruction](https://www.nature.com/articles/s41586-023-06862-3) and a survey of work sites to see different histories.

## Can the share of settlements reverse?

Among records assigned directly to each period, 23.43% versus 4.92% carry settlement evidence. The 39 records labelled Mesolithic or Neolithic include 19 settlements. I assigned each type to the two periods in every possible count split, giving 20 × 21 = 420 allocations. The gap stays positive, from 5.03 to 21.27 percentage points.

The smallest gap occurs at 160/703 versus 25/141. Start there and date ten of the 113 otherwise undated settlements to the Neolithic. Its share reaches 35/151 (23.18%), above 160/703 (22.76%). Nine cannot do this. Starting with only the directly assigned periods would require 30 additions instead. The absolute count and the proportion answer different questions.

## Can we estimate how much a land survey misses?

[Sections 3.4 and 3.7 and note 3](https://link.springer.com/chapter/10.1007/978-3-030-37367-2_3) describe targeted searches near likely fish traps, variable visibility and the inclusion of formerly flooded ground that was later drained. The conclusion compares three intensively studied places with an uplifted shoreline at Bjørnsholm Fjord, where 33 sites fall within a five-kilometre radius.

| Place | Sites | Radius | Relative count per radius | Relative count per circle area |
|---|---:|---:|---:|---:|
| Gamborg Fjord | 14 | 2 km | 1.06 | 2.65 |
| Tybrind Vig | 7 | 1 km | 1.06 | 5.30 |
| Halsskov Fjord, later drained | 9 | 1 km | 1.36 | 6.82 |

If the relevant habitat is a narrow strip along a straight shore through the centre, available length scales with radius. For a fully surveyed disc, area scales with radius squared. Neither approximation measures the actual searched palaeoshoreline. The apparently large density advantage at Tybrind Vig nearly disappears by changing the geometry alone.

I would keep the [relative recovery parameter](../face/TIDEORDER.md) open. Even accurate local densities combine original use, survival, search effort and classification. A rich concentration underwater can coexist with severe losses across an entire coast. A useful calibration would record searched lengths of reconstructed shores, including negative searches, comparable period windows, repeat visits and recovery of human remains separately from tools. The Danish comparison gives no numerical recovery rate for shores 100,000 years ago.

## Which version did I use?

The chapter prose gives 1,699 records and its six period counts add to 1,702. It reports 1,307 single finds as 79%, whereas 1,307/1,699 is 76.93%. The table has 1,706 records, 1,306 single finds and 300 settlement records versus 293 settlements in the prose. Both margins of the table reconcile internally. Different inventory versions or category changes could explain some differences. I used the table throughout and have not assigned the discrepancy to individual records.

Run `sh replay_drowned.sh` here with curl, Python 3 and elan. The [replay](replay_drowned.sh) downloads both pages temporarily and compares the numerical digest and [results](drowned.txt). The [analysis](drowned.py) checks the margins. [Tests](test_drowned.py) cover all allocations and splits of up to nine adverse additions. [Lean](Drowned.lean) checks the count floor, the nine-settlement bound and the ten-settlement reversal. These arithmetic checks assume the published classifications.
