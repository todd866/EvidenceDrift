# Which end of a limpet scan records the last harvest?

> **Working reanalysis · open for review.** Spatial matching of line scans to wider measurements from the Haua Fteah shell archive. All comparisons use file coordinates and exported ratios.

**The map measurements reproduce a striking disagreement between two line scans from one specimen folder.** The surrounding points support a high ratio in one location and a low ratio in the other. We still need to locate the final growth margin to interpret either reading as a harvest season.

[Arniz-Mateos and colleagues](https://www.seafront-project.com/PDFs/2026-Arniz-Mateos-et-al.pdf) describe imaging from the shell edge toward the apex and show the direction of growth in Figure 4. They interpret seasonal bands visually across a section and discuss variability within growth increments. The [archive](https://github.com/Rosarniz/LIBS-imaging-Haua-Fteah/tree/40f0ba4d5d710b391c5afc0a4aaa282a9a337784) provides coordinates. I found no per-file annotation there identifying the final growth increment in each line. A general description of imaging direction does not settle the order of every exported transect.

## Matching by position alone

I used the [same 179 eligible line scans](HAUASCAN.md) and selected separate files in the same specimen folder with `_50_` in their name and over 600 rows. These include wider corridors. I treated columns 1–3 as coordinates in millimetres and column 6 as the ratio. For each line point I found the three nearest map points, excluding coordinate coincidences closer than 0.000001 units. I picked the file with the smallest median distance to the third neighbour before comparing chemical values. The neighbour median is a local summary. Adjacent line points can use the same map points.

The main calculation keeps lines where at least 80% of points have three neighbours within 0.10 mm. An end needs at least eight of the original ten end readings covered. Missing rows cannot move the end window towards the centre.

| Covered ends in file order | Lines |
|---|---:|
| Both | 54 |
| First only | 9 |
| Last only | 96 |
| Neither | 1 |

So 160 lines from 123 specimen folders pass overall, but only 54 have local support at both ends. **If the target is exactly one end of each line**, allowing arbitrary orientation gives 54 to 159 potentially covered targets. A common first-end convention gives 63, a last-end convention 150. Using only two spatial coordinates gives 71 first and 154 last among 166 qualifying lines. Coverage alone cannot identify the biologically relevant end.

The order in the wider files is also informative. For each supported line point I took the median row index of its three neighbours. Of 75 matches to wider files without `linescan` in the name, 56 show a rank correlation above 0.9 between that index and line order while 19 fall below −0.9. The 85 remaining corridor matches give zero and seven respectively. Traversing a grid can scramble row order. These figures say little about anatomy without registration to the shell.

## The disagreement survives a spatial check

In UT-2, spit 7, specimen HF_UT-2_7_O, the [earlier check](HAUASCAN.md) found widely separated endpoints. The two line files occupy different coordinate frames and match different wider files. The plot follows file order, with gaps where the wider measurement lacks support.

![Specimen O with line and neighbouring ratios on logarithmic axes](hauamap.png)

| Last ten readings | Line median | Nearby map median | Line rank | Map rank |
|---|---:|---:|---:|---:|
| File labelled linescan | 0.03432 | 0.03697 | 24% | 22% |
| File labelled linescan2 | 0.07929 | 0.18086 | 98% | 99% |

Ranks are medians of percentile positions among covered points in each matched series. The high values agree in relative position despite differing considerably in magnitude. The first ten points of the second line have a median third-neighbour distance of 0.951 mm and fail the local check. The file names alone cannot tell us whether the lines sampled equivalent tissue, different growth increments or repeated preparations.

## How general is local agreement?

Across 160 lines the median Spearman correlation between point ratios and nearby medians is **0.148**. Shifting the map profile by half its covered length gives −0.049. Averaging correlations within each shell first gives a higher direct than shifted correlation in 111 of 123 folders. Taking medians in twenty consecutive blocks of covered readings per line raises the median direct correlation to **0.361**, compared with −0.128 after a ten-block shift. A half shift can place seasonal highs against lows, so this is a descriptive comparison with a particular misalignment.

Of 213 supported ends, 75 have a median rank difference of at least 25 percentage points. The tolerance is illustrative. Neither this count nor the point correlations estimate errors in visual season assignments. The [harvest comparison](HAUASEASON.md) concerns activity across seasons. Recovering a particular trip or inferring that several groups gathered together would require stronger timing evidence than a chemical cycle alone.

Run `sh replay_hauamap.sh` here with curl, uv and elan. [Code](hauamap.py) checks spatial matches at four radii and [reports](hauamap.txt) both coordinate choices. The script verifies the archive hash. [Tests](test_hauamap.py) compare nearest neighbours against exhaustive distances, check selection without chemical values and verify fixed end windows. [Lean](HauaMap.lean) checks the coverage partition and attainable range under unrestricted orientation. It does not identify a growth margin.
