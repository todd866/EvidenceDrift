# Does sharing more haplotypes point to an exit through Egypt?

> **Working source audit · open for review.** AI-assisted analysis of published aggregate counts and figures. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Northeast%20African%20haplotypes). The original block-level aggregation code would resolve the weighting question directly.

[Can later movement reverse the signal in simulated genomes?](NILEFLOW.md)

**More of the Egyptian sample's distinctive haplotypes turn up outside Africa. More of the Ethiopian sample's distinctive haplotypes exceed 10% frequency in the pooled Tuscan and Han Chinese comparison.** Both statements can hold because numerous rare matches and a smaller group of frequent matches describe different aspects of ancestry.

[Pagani and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC4457944/) analysed 100 people from Egypt and 125 from five Ethiopian populations. They masked segments assigned to recent non-African ancestry before comparing the remaining DNA with Yoruba and non-African samples. A haplotype here is a local combination of variants. “Distinctive” means seen in just one of these three African comparison panels at a block. It depends on sampling and masking. It gives no birthplace for the combination.

![Figure 2 baseline check and two readings of the supplementary frequency bars](nilemask.png)

## Reconciling 73% with 85%

Figure 2A gives 29,933 shared by all three panels out of 41,141 types across 18,114 blocks. That is **72.76%**. The text reports 85%. There is a simple reconciliation. Count each type once for every panel in which it was observed.

| Panels carrying the type | Types | Panel occurrences |
|---|---:|---:|
| One | 6,522 | 6,522 |
| Two | 4,686 | 9,372 |
| Three | 29,933 | 89,799 |
| Total | 41,141 | 105,693 |

The three-panel share becomes **84.96%**, close to the roughly 84.92% read from Figure 2B's first bar. Occurrences here count panels, irrespective of how many individuals within a panel carry a type.

An independent check uses all seven printed relative frequencies in each comparison. Multiply each by its African baseline share and add. The result should equal one within 0.005 if ratios were rounded to the nearest hundredth. **All four comparisons pass with occurrence weights. None pass with equal weight per type.** The pooled result is 0.999986 versus 0.987720. Each of the seven occurrence shares also agrees with the plotted bar within 0.15 percentage points.

This is strong circumstantial evidence for the denominator. The underlying code could establish exactly how the authors constructed it. Weighting by occurrences changes the importance of widely shared types. It leaves the Egyptian-only and Ethiopian-only counts in the same ratio, since each receives weight one. The apparent discrepancy does little to explain away the reported Egyptian enrichment.

## What survives a large masking perturbation?

The [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC4457944.1/mmc1.pdf) describes the non-African discovery panel, filtering to 7.1 Mb of blocks and sampling 30–50 phased chromosomes per African panel per block (S5). These choices restrict the comparison to a particular part of the genome. In S6 the authors deliberately assign some sites inferred as European in the Ethiopian sample back to the retained component.

| S6A, pooled outside comparison | Egypt only, seen | Ethiopia only, seen | Egypt only, above 10% | Ethiopia only, above 10% |
|---|---:|---:|---:|---:|
| Original | 36% | 23% | 2.6% | 4.5% |
| 10% reassignment | 36% | 21% | 1.7% | 3.2% |
| 50% reassignment | 35% | 30% | 1.1% | 7.6% |

Entries approximate the share of each category's types. We read “seen” as one minus the absent bar. The Egyptian advantage in presence survives even the largest perturbation. The opposite ranking in the high-frequency bin also persists. The categories can change membership when the mask changes. In the smaller Gujarati comparison (S6B), Egyptian-specific types lead in both measures initially. The presence gap narrows to about 1.4 points after 50% reassignment. The high-frequency ranking then reverses.

Why care about the high bin? A few frequent types can contribute many copies. Even treating the plotted baseline bins as exact after normalisation, placing every type at the low or high endpoint of its labelled bin gives illustrative mean frequencies of 0.79–4.48% for Egypt and 0.79–5.61% for Ethiopia. Either ordering fits those intervals. These are arithmetic illustrations subject to bin rounding, with no sampling uncertainty attached. We cannot calculate a significance test for the tail from bar heights alone.

### Which sites are left after masking?

In Table S4's second simulation row, 79% of sites were simulated as non-African. Of all sites, 6.6% were incorrectly retained and 5% incorrectly removed. That leaves 21 − 5 + 6.6 = 22.6% retained. Incorrect inclusions account for **29.2% of the retained sites**. In the first row the analogous calculation is 4 / (49 − 13.3 + 4) = **10.1%**. The rows use the same source labels but differ in mixture and time since mixture. The calculations use ratios of rounded summaries from simulations. They cannot estimate the error rate in the observed panels or in the selected haplotypes. S6 is an important check precisely because mistakes need not cancel between panels.

## Implication for the route

Under stepwise separation with lasting geographic continuity, wider sharing after masking supports the northern route. A different history could have southern crossings followed by a [Southwest Asian expansion](OOAHUB.md) and later exchange with northeast Africa. To explain these results that history must preserve the pooled Egyptian signal after masking, including the Gujarati presence pattern. The authors explicitly consider backflow and argue that shared early ancestry would likely be masked. The simple fact that the [southern water gaps could be short](MANDEBGAP.md) does little to meet this genetic burden.

The paper also reports coalescence curves. Figure 3 shows one masked genome from Egypt and one from Wolayta in the key comparison. Its vertical bars mark changes in the coalescence rate over time. They cannot quantify variation across a population sample. An informative next comparison would apply the same block discovery and masking pipeline to simulated northern and southern histories with later movement in both directions. No route fraction follows from this audit.

## Reproduce

Run `sh replay_nilemask.sh` here with curl, uv and elan. The [script](replay_nilemask.sh) fetches the two public PDFs and [code](nilemask.py) checks their hashes. Counts, ratios and Table S4 entries are manual transcriptions. Pixel measurements use the embedded charts, including the truncated axis in 2B and different scales in S6. The [tests](test_nilemask.py) shift the sampling columns and check both baselines. The [output](nilemask.txt) includes all bins. [Lean](NileMask.lean) checks the pooled rounding inequalities on the transcribed integers. No individual genomes, original masks, block-level tests or chart images are distributed.
