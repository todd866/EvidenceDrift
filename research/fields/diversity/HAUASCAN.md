# How much of a limpet’s chemical history survives a second scan?

> **Working reanalysis · open for review.** Repeated profiles in 34 specimen folders from Haua Fteah, Libya. The endpoint comparison tests measurement sensitivity. It cannot assign seasons.

A limpet can record a cycle of growth across several seasons. To date a harvesting trip we need a much smaller part of that record, the last growth before collection. **Profiles from the same shell generally resemble each other, yet their ends can disagree even when we allow either reading direction.**

[Arniz-Mateos et al.](https://www.seafront-project.com/PDFs/2026-Arniz-Mateos-et-al.pdf) explicitly discuss variation across growth increments and base their seasonal judgements primarily on two-dimensional maps. I checked how much independent support the accompanying line scans could supply for the [seasonal comparison with topshells](HAUASEASON.md).

## What the archive contains

The [pinned archive](https://github.com/Rosarniz/LIBS-imaging-Haua-Fteah/tree/40f0ba4d5d710b391c5afc0a4aaa282a9a337784) has 373 CSVs in 140 specimen folders. Three files repeat byte for byte inside their respective folders. Counting each once leaves 639,219 rows across 370 files. In all of them the sixth column equals the fifth divided by the fourth within numerical tolerance. I use that exported ratio without converting it to temperature.

I selected names containing `_30_` and ending in `linescan`, optionally numbered, followed by `_analyzed_data.csv`. I required a median step of 0.025–0.035 in the first two coordinates, consistent with nominal 30 µm spacing if expressed in millimetres. This excludes wider corridors and files with different naming conventions. Of 179 eligible scans, 102 shells have one, 27 have two, five have three and two have four. The comparisons use the 34 with multiple scans. Files sharing a specimen folder need not be identical traverses or independent laboratory replicates.

## Does the archive preserve a shell-specific signal?

I ranked each measurement within its own scan, giving ties the midpoint of their probability mass. This removes absolute scale and retains the order of highs and lows. For the whole profile I split the rows in file order into twenty nearly equal blocks and compared block medians. For the ends I compared the first and last ten readings using the median rank at each end. For each comparison I took the smaller mean absolute difference under forward and reversed alignment.

| Mean absolute difference in rank, percentage points | Same shell | Another shell in the same unit | Other shell closest in mean scan length in that unit |
|---|---:|---:|---:|
| Whole profile | 15.75 | 18.44 | 17.89 |
| Two ends | 17.43 | 22.33 | 21.10 |

Each specimen gets equal weight after averaging its scan pairs. The middle comparison averages over other specimen folders in the same excavation row, weighting those folders equally. The within-shell advantage remains positive when any one of the nine represented rows is omitted. Individual differences vary considerably. Points below the diagonal show greater similarity within the shell.

![Within-shell and between-shell comparisons of whole profiles and their ends](hauascan.png)

For a separate check I kept only the first two eligible files in alphabetical order per specimen and restricted the comparison to rows with at least two such specimens. That leaves 31 shells. I reassigned second files randomly within excavation rows 99,999 times. Only **20** reassignments matched or improved on the observed whole-profile agreement and **1,341** did so for the two ends. This tests pairing against exchangeable labels. Shared mounting, preparation, scan length or acquisition conditions could also make files from one specimen resemble one another.

## What happens at the ends?

I asked whether *both* ends could be matched to within 25 percentile points, allowing either direction. This is an illustrative tolerance. It has no calibrated correspondence to a season.

* For 18 of 34 specimens every pair passed. For five, some pairs passed. For 11, every pair failed.
* Among the latter, specimen **HF_UT-2_7_O** has 375 and 383 readings. One scan's end medians sit at the 97th and 94th percentiles. The other's sit at the 29th and 24th. The underlying median ratios are 0.163 and 0.079 versus 0.036 and 0.034. Reversing the file order cannot reconcile them.
* Averaging pair failure fractions equally by specimen gives 40.2% at ten readings per end. This varies from 63.2% at five readings to 29.9% at twenty. A wider window can smooth noise and also reach farther into earlier growth.

A failed pair means at least one end disagrees under each orientation. The files alone do not tell us that this is the collection edge. Whole-profile and end comparisons also have different numbers of blocks. These percentages cannot be read as a seasonal error rate or used to relabel the other 106 specimens. Registering each path to an annotated growth margin on the map would show which differences matter for collection.

The historical consequence is narrower. A long chemical sequence can carry information specific to a shell while its last growth remains hard to locate from a single line. Recurring coastal harvests, diets that vary with season and visits by different communities remain compatible with the pooled record. The scan comparison cannot distinguish their political arrangements.

## Reproduction

Run `sh replay_hauascan.sh` here with curl, uv and elan. It downloads the pinned archive, verifies its SHA-256 and reads CSVs in memory. [Code](hauascan.py) and [report](hauascan.txt) include four end widths and the seeded reassignment check. [Tests](test_hauascan.py) check tied ranks, both end orders and a known pairing. [Lean](HauaScan.lean) checks ordered endpoint matching on a common integer scale, specimen arithmetic and the separation implied by conservative bounds for specimen O. The instrument interpretation and selection assumptions remain empirical.

[Spatial matching](HAUAMAP.md) checks whether nearby map readings support the conflicting profiles from specimen O and how often the two ends are covered.
