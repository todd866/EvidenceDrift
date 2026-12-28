# Where would ten checks in a hundred find the most later retractions?

Suppose an audit team could check a tenth of the papers in a collection. Which papers would it have picked using only information available at the start?

We took **1,240,778 papers from 2024**, in 3,008 journals. None had a linked concern or retraction in a [January 2025 snapshot of PubMed](https://zenodo.org/records/14616021). By the [February 2026 snapshot](https://zenodo.org/records/18537780), **1,057** had acquired a retraction link.

To rank the journals, we used a separate set of articles published in 2019–23. We counted how many acquired a retraction link between the [March 2024 archive](https://zenodo.org/records/10826428) and January 2025, then divided by the journal's total output in those five publication years.

| How to allocate 124,077 checks | Expected later retractions reached | Share of 1,057 |
|---|---:|---:|
| Rank by recent retractions per earlier article | 422 | 39.9% |
| Rank by recent retraction count | 396.8 | 37.5% |
| Rank by earlier publication volume | 107 | 10.1% |
| Uniform random sample | 105.7 | 10.0% |

We averaged over articles tied at the budget boundary. Resolving ties alphabetically instead leaves the first and third results unchanged but drops the count rule to 330. Fractional counts are expectations.

**The highest-yield rule still misses 635 of the 1,057.** Only 0.34% of the papers it selects gained a retraction link in this interval. This is a way to allocate checks, with no basis for classifying an individual paper as unreliable.

## A few journals drive much of the result

One journal accounted for 212 subsequent retractions among 462 eligible papers. Removing it and rebuilding the ranking and budget leaves **210 of 845** (24.9%). Removing the five journals with the most later events gives **90 of 435** (20.7%). The first removal was specified before the join. The five-journal check was added after seeing the concentration. Neither removal is a deployable rule because both use later events.

| Recent retractions of older papers | Journals | Recent links per 10,000 older papers | Eligible 2024 papers | Later retraction targets | Later targets per 10,000 |
|---|---:|---:|---:|---:|---:|
| 0 | 2,626 | 0 | 819,064 | 324 | 3.96 |
| 1 | 223 | 3.20 | 148,020 | 75 | 5.07 |
| 2–4 | 100 | 4.23 | 142,956 | 99 | 6.93 |
| 5 or more | 59 | 20.97 | 130,738 | 559 | 42.76 |

Counting at most one event per journal gives 77 of 382 journals with a history versus 125 of 2,626 without one. Excluding outcomes whose notices link multiple targets leaves 722 versus 291 papers, respectively. An editorial investigation can produce many separate notices. Excluding multi-target notices cannot remove that dependence.

## Compare journals of similar size

The groups differed greatly in output. We split journals by how many eligible articles they had published in 2019–23, then measured new links per 10,000 eligible 2024 papers in each band.

| Earlier output | Any recent retraction | None |
|---|---:|---:|
| 500–999 | 46.7 | 7.1 |
| 1,000–1,999 | 66.5 | 3.1 |
| 2,000–3,999 | 3.7 | 1.4 |
| 4,000–7,999 | 1.7 | 2.1 |
| 8,000 or more | 14.3 | 3.2 |

The direction reverses in the 4,000–7,999 band. Applying each comparison rate to the number of exposed papers in its band gives 128.5 expected links, against 733 observed. This adjustment accounts only for those five output bands. Fields, journal practices, reporting delays, publishing growth and the intensity of investigations can all differ within bands.

## What the archive can establish

The [reader](pmdb_range.py) checks the archive member headers and reads only the publication type and journal tables. The [join](journal_extract.py) verifies their digests, the [frozen relation tables](pmdb_members.txt) and PMID uniqueness. Of 38,196,830 catalogue rows, 8,940,572 had a year in 2019–24. We required Journal Article and dropped editorials, published errata and concern or retraction notices. That left 6,539,210 earlier papers and 1,518,866 papers from 2024. We excluded 274 later-cohort papers already carrying a warning or retraction in either link direction. We required an exact title and ISO abbreviation key, retaining missing abbreviations as blank. Matching on title alone changed no group event totals.

The minimum of 500 earlier articles and at least one eligible 2024 paper excludes 277,814 test papers with 69 later links. All rankings use the same remaining pool. The [scorer](journal_history.py) uses exact fractions for ranking ties. A second implementation independently reproduced the grouped totals, volume adjustment and all three average rankings from the same journal counts.

This is a historical replay over one interval. We knew the overall notice totals before choosing the rules. We fixed the two article cohorts, comparison groups, size bands and audit budget before joining the journal data. A link can arrive late, and a retraction can concern peer review rather than an empirical error. A journal that detects more problems can have more retractions. We have no observation of investigation start dates or institutional incentives.

[Read what the separate review audit found in the tables](review_inputs.md).
