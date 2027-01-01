# Does recent Neanderthal ancestry explain the link between Oase and Bacho Kiro?

> **Working source audit · open for review.** AI-assisted comparison of three publications. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Oase%20mask). The exact retained marker list and competing graphs on the same masked panel would sharpen the comparison.

**The relationship still fits after removing the most conspicuous regions of recent Neanderthal ancestry in Oase.** This strengthens the case for related populations in southeastern Europe around 45,000–40,000 years ago. The evidence leaves room for shared older Neanderthal ancestry and several different family histories.

In [our comparison of the early and later Bacho Kiro genomes](BACHO.md), Oase in Romania was the only one of 23 references consistently favouring the three earlier people at three standard errors. The [2021 supplement, page 44](https://pmc-oa-opendata.s3.amazonaws.com/PMC8026394.2/EMS115988-supplement-Supp_Info_1_10.pdf#page=44) raises a concern. Both early groups had recent Neanderthal ancestors. That could increase their apparent affinity.

## What the later study tested

[Vallini and colleagues](https://doi.org/10.1093/gbe/evac045) fitted graphs of population relationships. The [supplement, pages 15–16](https://pmc-oa-opendata.s3.amazonaws.com/PMC9021735.1/evac045_supplementary_data.pdf#page=16) gives the largest absolute standardised discrepancy between graph predictions and observed statistics.

| Figure S3 | Model for Oase | Markers | Largest absolute Z |
|---|---|---:|---:|
| A | Sister to Zlatý Kůň, plus recent Neanderthal ancestry | 95,587 | 7.2 |
| B | Bacho Kiro connection after an additional shared Neanderthal contribution | 95,587 | 2.6 |
| C | Related branch splitting before that contribution | 95,587 | 2.6 |
| D | Bacho Kiro connection after masking recent regions in Oase | 88,793 | 2.6 |

A is a poor fit by the paper’s criterion. The authors report a specific Oase–Bacho Kiro f₂ residual of −6.0. B and C both fit, so their largest discrepancies cannot decide whether the two groups shared the additional event. D fits without needing the last pulse. The figure does not show a masked counterpart of A. The 2.6 values can come from different statistics. This is a graph check, separate from rerunning the 69 direct comparisons in our earlier analysis.

## How well did the mask hit its target?

[Fu and colleagues, Table S5.1](https://pmc-oa-opendata.s3.amazonaws.com/PMC4537386.1/NIHMS688129-supplement-1.pdf#page=15) identified seven especially clear regions on five chromosomes. Their endpoints span 236.262 million bases, about 8.20% of the combined lengths of the [hg19 autosomes](https://hgdownload.soe.ucsc.edu/goldenPath/hg19/bigZips/hg19.chrom.sizes). The printed genetic lengths sum to 246.074 centimorgans. The graph lost 6,794 markers (7.11%). Physical length, genetic length and marker counts have different denominators.

We aligned those coordinates with the Oase track in [Hajdinjak and colleagues, Figure 3b](https://pmc-oa-opendata.s3.amazonaws.com/PMC8026394.2/PMC8026394.2.pdf#page=28), which used additional sequence data. The authors show Neanderthal segments above 0.2 centimorgans. The chart below redraws only the five relevant rows from measured positions.

![Orange mask bars line up with long teal marks on chromosomes 4, 5, 6, 9 and 12. Other teal marks remain outside.](bachomask.png)

- **Inside the mask**, 520 of 537 plotted columns (96.8%) carry a mark. Each interval exceeds 91% coverage. In 100,000 controls we rotated the mask independently around each chromosome, retaining interval widths and spacing. None reached 520. The maximum was 501. This checks alignment against shifted locations. Both studies examine the same ancient person.
- **Among all marks**, 520 of 2,025 plotted columns (25.7%) lie inside. Narrow segments can occupy several pixels and nearby marks can merge. This ratio cannot estimate the fraction of DNA removed.
- Restricting attention to uninterrupted runs of at least 30 columns, the mask covers 480 of 509 columns (94.3%). That cutoff is about 13 Mb on the printed axis. Across 108 settings the result ranges from 91.8% to 96.4%. At 20 columns the baseline falls to 77.8%. Run width is a display measurement. It cannot date an individual tract.

The strongest independent caution comes from [Fu and colleagues' original analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC4537386/). Their estimate fell from 7.3% Neanderthal ancestry to 4.8% after removal, against 2.0–2.9% in their comparison genomes over the remaining regions. That estimate uses a different analysis from the later graph. It cannot quantify the residual contribution to a particular affinity statistic.

## Historical reading

A related population could have persisted in southeastern Europe across several millennia while families continued to encounter Neanderthals. Repeated arrivals from a shared source could also put related people at the two sites. The graph makes a simple early separation harder to maintain. It cannot establish direct descent from the sampled cave occupants, the location of a [Southwest Asian centre](OOAHUB.md) or the transmission of a particular technology.

## Reproduce

Run `sh replay_bachomask.sh` here with curl, uv and Lean via elan. The [script](replay_bachomask.sh) downloads three PDFs and chromosome sizes. [Python](bachomask.py) verifies their hashes, extracts mask coordinates and graph counts and measures the embedded 2,096 × 1,152 image. Graph labels and residuals above are read from the caption and discussion.

The Oase axis starts near column 863 at 2.276 columns per Mb. We sample five rows per chromosome, requiring three with blue minus red above 65 and green minus red above 29.25. We vary both origins by ±2 pixels, the scale by ±0.010 and the first threshold over 40, 65, 95 and 120 with the second set to 45% of it. [Full results](bachomask.txt) include the corresponding locations on the other four tracks. [Tests](test_bachomask.py) check interval membership, image counts, run boundaries and rotation. [Lean](BachoMask.lean) checks the conditional proportions and the effect of rounding on the residual threshold.
