# How much trade can a small ancestry estimate hide?

> **Working source audit and simulation · open for review.** AI-assisted comparison of published summary statistics. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Soqotra%20trade). Replicate estimates of the fitted weights would allow a direct check of uncertainty in the ratios.

**The often quoted 2% is a rough scale for a share of the whole fitted ancestry.** It is neither a firm upper bound nor a count of people arriving from India. The [Soqotra paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11009077/) explicitly acknowledges that it cannot clearly separate a small Indian contribution from ancestry shared with Iranian populations. The [dating evidence](SOQOTRA.md) also leaves a gap between early visiting traders and the sampled residents.

## Which denominator?

In [Supplementary Note 6, Table S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11009077.1/NIHMS1961394-supplement-Supplementary_Information.pdf#page=19), A represents a present-day southern Arabian reference, B an Iranian reference and C one of five Indian references. In the Pulliyar row the weights are 86.5%, 12.5% and 1.0%. The same C is **1% of the total** and **7.4% of B + C**. Taking 2% of a 14% remainder would instead give 0.28% of the total.

Across the five references, C ranges from 0.9% to 1.4%. Extending each estimate by one reported standard error reproduces the authors' envelope of 0.2–2.3%. Extending by 1.96 standard errors gives five intervals that all include zero. The corresponding point estimates of C / (B + C) range from 6.5% to 10.3%.

![All five normal intervals for the total share and all five Fieller intervals for the ratio cross zero. The panels use different scales.](soqtrade.png)

For the right panel let D = B + C. If all weights share replicates constrained to sum to one, Var(D) = Var(A) and twice Cov(D,C) equals Var(A) + Var(C) − Var(B). For each proposed ratio r we retain it when the absolute value of C − rD is at most 1.96 times its implied standard error. These approximate Fieller intervals use rounded marginal errors and a normal approximation. Negative endpoints show statistical uncertainty beyond the physical boundary. Neither panel accounts for choosing reference groups or model misspecification.

## What did the wider search find?

We checked [Supplementary Data 16 and 17](https://pmc-oa-opendata.s3.amazonaws.com/PMC11009077.1/NIHMS1961394-supplement-Supplementary_Data.xlsx). All models use the same Arabian reference, Yemeni_Desert. Supplementary Note 4 describes a subset of 16 present-day people from three governorates selected partly by ancestry. The percentage assigned to this proxy cannot identify a single home port.

| Model p above | Two sources, positive weights out of 708 | Three sources, positive weights out of 707 | Third weight above 1.96 SE among those fits |
|---|---:|---:|---:|
| .01 | 72 | 402 | 0 |
| .05 | 6 | 170 | 0 |
| .10 | 2 | 1 | 0 |

The three-source models retain Iranian as B and vary C. At .05 the largest C divided by its standard error is 1.75. Even shifting every reported C up and its error down by half a unit in the third decimal leaves the maximum below 1.94 for those rows. This assumes nearest rounding and holds model membership fixed. A satisfactory fit of the whole model provides little information about whether the extra component is necessary. A two-source fit with Iranian alone alongside Yemeni_Desert has p = .071.

The six two-source names agree between Table S3 and Data 16. One row differs. For Shia_Iranian_Hyderabad the PDF gives 12.0% ± 1.7 points and p = .248636. The workbook gives 11.2% ± 2.4 and p = .164816. Both clear .05. All five distinct Table S4 rows match Data 17. These fits share the same target and cannot be counted as independent replications.

## A port with the same expected ancestry and different access rules

Suppose a visitor can teach a skill without joining a resident family. We deliberately hold the expected share of one initially absent neutral marker at 1% after 20 generations. This scale is illustrative. A single marker is much noisier than a genome-wide ancestry estimate. No parameter was fitted to Soqotra.

For V visits per generation, the expected fraction replaced per visit is `1 − 0.99^(1/(20V))`. We represent 1,000 marker copies. With probability 1,000 times that fraction, one incoming marked copy replaces a random resident copy. Each generation ends with binomial sampling of 1,000 copies. Separately, each visit has a .002 probability of teaching the community a skill. Once acquired, it is retained unless lost at the start of a subsequent generation.

| Visits per generation | Mean marker share | Marker absent | Skill retained | Skill retained with 10% loss per generation |
|---|---:|---:|---:|---:|
| 1 | 1.00% | 10.3% | 3.8% | 1.7% |
| 10 | 1.00% | 12.1% | 32.8% | 15.5% |
| 100 | 0.99% | 12.6% | 98.1% | 68.5% |

Each cell uses 50,000 simulated histories per setting. Marker columns use the no-loss runs. Frequent visits coincide with a lower probability of genetic contribution per visit **by construction**. The result depends on keeping teaching opportunities per visit constant. If teaching is restricted to people joining families, its probability could fall in parallel. In that case the same calculation allows constant uptake across traffic levels.

This distinction matters for reconstructing early coastal networks. Rules governing access to a landing place, apprenticeship and marriage can differ. The genetic estimates alone cannot tell us whether any of these rules existed on Soqotra. Evidence of local replication of an imported technique would speak more directly to learning than a count of imported objects alone.

## Reproduce

Run `sh replay_soqtrade.sh` here with curl, uv and Lean via elan. The [script](replay_soqtrade.sh) fetches both supplements. [Python](soqtrade.py) checks their hashes and regenerates the [results](soqtrade.txt) and chart. [Tests](test_soqtrade.py) check the interval equations and simulated expectations. [Lean](SoqTrade.lean) checks regrouping repeated retention factors and the Pulliyar denominator arithmetic.
