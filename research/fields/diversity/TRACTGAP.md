# Could recent shared ancestry account for the early diversity contrast?

> **Working reanalysis · open for review.** AI-assisted check of summary tables. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Homozygosity%20masks). The actual intersection of the callable sites and segment masks would sharpen this comparison.

**Even removing all the reported long and intermediate stretches of shared ancestry leaves a substantial gap under the assumptions below.** This limits one explanation of the [two early genomes](EARLYDIV.md). It says little about how large the population of Eurasia was. Many small, partly isolated groups can occupy a vast area.

[Sümer et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11839475/) report unusually long stretches where both chromosome copies descend from a common ancestor. They infer a small population in the recent past. We ask how far the measured differences per 10,000 sites could rise simply by excluding these stretches.

| Estimate | Zlatý kůň | Ranis13 |
|---|---:|---:|
| Rate weighted by chromosome site counts from Tables 5.1–2 | 7.24 | 7.19 |
| Reported fraction above 4 centimorgans across three maps | 6.0–7.2% | 3.5–5.2% |
| Maximum remaining rate using largest fraction on same sites | 7.81 | 7.58 |
| Fraction needed to reach 9.43 per 10,000 (using unrounded rates) | 23.2% | 23.8% |
| Ceiling allowing additional exclusions under nested masks | 8.16 | 7.87 |

![Ceilings with markers for the three reported fractions](tractgap.png)

The benchmark is the lowest pooled site rate in eight modern African comparisons in workbook S3.1. No contemporaneous African genome enters this calculation. The chart holds the numerator fixed. Removing a fraction f of sites raises the rate at most to its old value divided by (1 − f). Equality requires every excluded site to have identical copies. The three dots per line can overlap.

## Do the tables use the same sites?

The supplement's Table 7.1 gives chromosome rates without denominators. We use Tables 5.1–2 as approximate weights, interpreting the mixed punctuation in Ranis13 chromosome 5 as 115,770,653 sites. Substituting each of the eight modern chromosome weight profiles gives 7.24 and 7.18 to two decimals. Equal chromosome weighting raises the rates to 7.43 and 7.32.

The Table 5 counts sum to 1,710 and 1,693 million sites, while the tract analysis in Table 7.2 uses 1,638 and 1,633 million. The last row treats every missing site as homozygous, then removes the largest reported tract fraction from the remainder. We allow half a million sites and 0.05 percentage points for rounding in the adverse direction. This assumes nested filters and the Table 5 weights as proxies for the rate denominators. Without the masks we cannot verify nesting or give an unconditional bound. [Lean](TractGap.lean) checks the conditional arithmetic for any loss up to 12% of sites starting at 7.5 or less.

## Which segment lengths reproduce the paper?

The [output](tractgap.txt) compares all nine genomes in Table 7.3 with workbook S3.2–10. Summing column E above 4 and 12 centimorgans reproduces both African American map totals within 0.05 cM for seven genomes. Column G explicitly mentions that map but does not generally reproduce the totals. Zlatý kůň gives 221.459 versus 221.6 cM above 4. Stuttgart gives 13.614 versus 13.0 cM at both cutoffs. We retain the paper's fractions. The reason for the discrepancies is unresolved.

Shorter shared stretches, older bottlenecks, selection, migration and differential sequencing errors remain possible contributors. This calculation neither removes the demographic effects of isolation nor establishes a geographical origin. A large resident population could also contribute little ancestry to a later sample, as the [early European study](https://doi.org/10.1038/s41586-024-08420-x) illustrates.

Run `sh replay_tractgap.sh` here with curl, uv and elan. [Code](tractgap.py) imports the [previous reader](earlydiv.py), verifies the PDF and workbook, and regenerates the chart and report. [Tests](test_tractgap.py) cover the masks, segment totals and deletion bound.
