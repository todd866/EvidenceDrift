# Did the same coastal community gather shellfish all year?

> **Working reanalysis · open for review.** Two published seasonal records from Haua Fteah in Libya, 186 archaeological shells and a sensitivity analysis of how many collecting trips they could represent.

**The answer depends partly on which food survives in the sample.** A survey using topshells alone would find little warm-season collection in Capsian and Neolithic deposits. Limpets add substantial evidence of spring and summer harvesting. Both could come from a single community changing its diet with the seasons, or from separate groups with different schedules. The samples span many generations.

## Counting the same thing twice

I extracted season assignments from [Prendergast et al., Table 3](https://researchonline.ljmu.ac.uk/id/eprint/2400/) and [Arniz-Mateos et al., Table 2](https://doi.org/10.1080/14614103.2026.2639149). The first uses shell oxygen isotopes. The second uses visual assessment of magnesium to calcium maps. These are counts of sampled shells assigned to seasons of death, which both studies use to infer harvest.

| Period and food | Winter | Spring | Summer | Autumn | Winter share |
|---|---:|---:|---:|---:|---:|
| Oranian topshell | 4 | 5 | 4 | 3 | 25% |
| Capsian topshell | 13 | 0 | 1 | 0 | 93% |
| Capsian limpet including Early Capsian | 22 | 9 | 9 | 11 | 43% |
| Neolithic topshell | 14 | 0 | 0 | 2 | 88% |
| Neolithic limpet | 39 | 14 | 14 | 22 | 44% |

These broad periods overlap imperfectly between studies. Species, measurement technique, excavation history and context all vary together. The limpet data here do not cover the Oranian.

* **Limpets.** All twelve specimen folder counts in the [authors' archive](https://github.com/Rosarniz/LIBS-imaging-Haua-Fteah/tree/40f0ba4d5d710b391c5afc0a4aaa282a9a337784) match Table 1. The Early Capsian spits XI and 78 have 14 and 8 folders. Table 2 assigns 15 and 7 seasonal observations respectively. Both sum to 22. Moving any one season assignment from XI to 78 restores the totals without changing the pooled result. The folder check does not validate the interpretation of individual maps.
* **Oranian topshells.** The discussion reports 3 winter, 4 spring, 4 summer and 5 autumn. The specimen rows differ. Applying the printed Table 2 cutoffs and Table 3 trend rule recovers the discussion exactly. MBO1704S22A has an edge of 2.8‰ inside the 2.2–3.6‰ middle band and a cooling trend. AROC06S3A also has a cooling trend at 2.9‰. Both imply autumn under that rule. Table 3 calls them winter and spring respectively. Every version retains all four seasons in the Late Glacial sample.
* **Later topshells.** The Neolithic results text counts 12 upper-quartile shells. Table 3 labels 14 winter. Two lie exactly on the printed upper cutoff, as do three Capsian shells. Treating equality as intermediate gives 12/16 and 10/14 winter respectively. Unrounded values could resolve these cases. One winter-labelled Capsian shell, AROC01S2B, also has a reported age of 14,169–13,716 cal BP, older than the assigned period. The authors explicitly discuss mixing.

## When does the winter contrast depend on the basket?

A single trip can supply several shells. Assume each trip produces at most k sampled shells of a given taxon and falls in one season. For a count n the number of represented trips can range from ceiling(n/k) to n. To minimise the winter fraction, pack winter shells into as few trips as possible and distribute all other shells across separate trips. Reverse the packing to maximise it.

For limpets the main analysis keeps the twelve excavation rows separate. For topshells I allow pooling within each period because equivalent row assignments are unavailable in Table 3. This gives topshells greater freedom to cluster. A second analysis pools both. The bounds apply to trips represented by each species. No assumption of equal catch sizes or matching visits across species is needed.

![Possible winter shares of trips under progressively larger baskets of sampled specimens](hauaseason.png)

| First k allowing the winter trip fractions to overlap | Capsian | Neolithic |
|---|---:|---:|
| Published specimen labels, separate limpet rows | 7 | 5 |
| Same labels, pool both taxa separately by period | 5 | 4 |
| Strict upper cutoff on rounded values, separate limpet rows | 2 | 3 |
| Strict upper cutoff, pool both separately by period | 2 | 2 |

With six sampled shells per trip allowed, the Capsian topshell winter share is at least 3/4 and the limpet share at most 22/30 under the first model. A seventh permits 2/3 for topshells. All four one-shell repairs to the limpet table preserve the threshold of seven. Excluding the directly dated older winter topshell alone lowers it to six. These are possible allocations, not estimates of actual basket size. The shaded ranges contain no allowance for sampling error.

## What survives for the history of the coast?

Under the printed labels the **Oranian topshells require at least four distinct seasonal harvest occasions** if each trip falls within one season. Those occasions need never share a year. The original authors also consider trampling and other evidence for intensive use and distinguish repeated visits from permanent residence. Even within the younger deposits, spit X alone has all four limpet labels. Pooling across the entire Capsian is unnecessary to find that diversity.

A landing used by different groups could host complementary seasonal activities. A resident household exploiting different species at different times could leave the same table. A [store accepting deliveries over time](GULFSTORE.md) adds a third possibility if harvesting and deposition are separated. To distinguish these, the most useful comparison would pair both species in tightly resolved deposits with independent evidence of who used the site. These data cannot locate a regional trade centre or establish the antiquity of storage.

Run `sh replay_hauaseason.sh` here with curl, uv and elan. [Code](hauaseason.py) reads the two hash-checked PDFs and the pinned repository tree. [Tests](test_hauaseason.py) check inventory, cutoff reconstruction and trip bounds. [Report](hauaseason.txt) identifies individual discrepancies. [Lean](HauaSeason.lean) checks the Early Capsian totals and the arithmetic at both published-label boundaries. No new shell chemistry was measured.

[Repeated line scans](HAUASCAN.md) test chemical profile agreement and endpoint sensitivity in 34 of the limpet specimen folders.
