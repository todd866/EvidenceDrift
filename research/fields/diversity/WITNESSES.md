# Who carried the knowledge when families moved?

> **Working reconstruction · open for review.** AI-assisted reanalysis of published aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Oakhurst%20reference%20weights).

[Does the genome tell us where people needed water?](KIDNEY.md)

A family returns to a shelter its grandparents knew. The family's cousins now control access to a productive stretch of shore. Some children grow up with those cousins, others visit long enough to learn the work. Over generations the centre of expertise can move faster than the centre of population. Or a new community can take over a landing and learn its routines from a handful of residents. These imagined histories give different answers to who built coastal expertise, even if they leave similar regional ancestry.

**My best working reconstruction for this part of southern Africa is a persistent regional population with room for substantial changes in which communities mattered locally.** What tips the balance is the combination of [long ancestry continuity across technological change](OAKFLOW.md) and evidence of geographic structure within that ancestry. The amount of local turnover remains unresolved. A stable population with occasional visitors is also viable. The local signal below could already have been present long before the youngest burial.

The [Oakhurst study](https://www.nature.com/articles/s41559-024-02532-3) gives us a Holocene example of how much history we might recover. Its Figure 2 places the youngest sampled Oakhurst individual with two western individuals. I asked what we could still see **if the nearby comparisons had been lost**. This matters for [earlier shorelines](../ecology/CORRIDORS.md) where entire settlement networks could be missing. The example cannot establish where people developed complex social organisation 100,000 years ago.

## What the nearby comparisons add

I used the nine Oakhurst samples in [Supplementary Table 7, with Tables 4 and 26](https://pmc-oa-opendata.s3.amazonaws.com/PMC11541196.1/41559_2024_2532_MOESM2_ESM.xlsx). The four additional Later Stone Age comparators are from St Helena and Faraoskop in the west and Ballito Bay in the east. These are sample locations. Neither pair represents an entire society.

Table 4 gives a measure of shared genetic drift with chimpanzee as outgroup. I kept its printed F3 units. For each Oakhurst sample I subtracted mean sharing with the eastern pair from mean sharing with the western pair. The youngest scored **+2.557**. Six of eight older samples also leaned west.

| Minimum overlapping markers in all four comparisons | Older samples retained | Older mean | Youngest minus older mean |
|---:|---:|---:|---:|
| All | 8 | +0.982 | +1.575 |
| 10,000 | 7 | +1.417 | +1.140 |
| 50,000 | 4 | +1.842 | +0.716 |
| 100,000 | 3 | +1.865 | +0.692 |

The youngest passes every cutoff. Using just one western and one eastern comparator at a time gives a youngest excess of +1.383 to +1.766 across all four choices with all eight older samples. The sign is consistent. The apparent size depends heavily on which earlier lives we can compare. Filtering changes people and dates along with coverage. These are exploratory cutoffs. The underlying pairs use different sets of markers and their errors are correlated. A common-marker analysis with joint genomic block errors would be needed to assess a temporal shift.

There is also a broad separation. At a floor of 5,000 overlapping markers, all 71 retained pairs within the 13 southern samples share more drift than any of the 201 retained southern-to-external pairs. With all 78 and 234 pairs included there are 158 exceptions among 18,252 pair comparisons. Those comparisons reuse people extensively.

## What an archive of distant relatives preserves

I replaced every southern sample's local comparisons with a list of its F3 values against 18 ancient samples from elsewhere in Africa. I then asked which of the two southern pairs the youngest Oakhurst profile resembled more. Distance is Euclidean to each pair's mean profile. The four southern comparators remain as targets, but no direct southern pair value enters this calculation. This is a different question from the published full heat map.

| How the distant archive is counted | Western pair closer |
|---|---:|
| All 18 references equally weighted | Yes |
| Drop any single reference | 18 of 18 |
| Drop a whole country at a time | 4 of 5 |
| Keep all 18, equal total weight per country | No |
| Average profiles within each country first | No |
| Pick one reference per country, all possible choices | 22 of 128 |

Why does the answer flip? Eight references are from Malawi, four each from Cameroon and Kenya, one each from Tanzania and Zambia. The eight Malawi columns together favour the west strongly. The single Zambia column favours the east strongly. Equal country weighting multiplies each squared difference by the inverse of its country's sample count. That changes their relative influence eightfold. Both rules are arbitrary as reconstructions of prehistoric geography. A sparse, noisy column can now carry an entire country's weight. The 128 choices all reuse the same two singleton references. **22 of 128 is a sensitivity count, never a migration probability.**

Subtracting each profile's own mean leaves 16 of 128 choices favouring the western centroid. Using Ward clustering on the 13 raw profiles, the youngest and western pair never form an exclusive three-member cluster across those 128 choices. As a broader check, adding four later samples labelled SA_400BP gives an exclusive cluster of the original 13 in 73 of 128 choices and with all 18 columns. Clusters describe these measurements. They cannot establish a family tree.

There is a second way to make the archive look more informative than it is. One could subtract each distant sample's west–east score from both the youngest and the older mean. Every such baseline cancels in the temporal difference. Eighteen repetitions would give exactly one contrast. Comparing whole profiles above allows a genuinely different result.

## Which history would I look for next?

If coastal households repeatedly founded inland communities, I would look for the local ancestry signal to travel with evidence that whole households moved, including children. If expertise travelled through visiting crews, fosterage or marriage, coastal practices could appear at inland meeting places while most ancestry stayed local. If people gathered seasonally at a shelter, a change in whose dead were buried there could imitate either history. [Repeated use of a place](../ecology/HEARTHS.md) and [the direction of family movement](LINEAGES.md) need separate evidence.

The most valuable addition would be a dated sequence along a route linking an estuary, a shelter and an inland gathering place, with childhood mobility, kinship and evidence of learning a craft compared in the same periods. That could change our view of who depended on whom even if the broad genetic picture stayed intact.

## Reproduce

Run `sh replay_witnesses.sh` here with curl, uv and elan. The [runner](replay_witnesses.sh) downloads the workbook into temporary storage or accepts an absolute WITNESS_BOOK path. The [analysis](witnesses.py) checks its SHA-256, verifies reciprocal pairs, and uses Table 26 sample IDs with two group-ID matches for Kisese and Zambia. [Output](witnesses.txt) includes nearest individual, centroid and exact cluster counts. YWW and YWWEE indicate membership sets. The [tests](test_witnesses.py) recompute centroid differences using rational arithmetic in reverse pair order. [Lean](Witnesses.lean) checks the sign reversal given the aggregate inputs and a bound on the largest column, plus the shared-baseline identity. It makes no claim about the correctness of the sampled histories.
