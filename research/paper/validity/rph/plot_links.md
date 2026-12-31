# A correct pooled estimate can point to the wrong experiment

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fplot_links.md). Please use public evidence only.

The [2023 review, Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10504192/#Fig4) exchanges two study labels in the randomised panel for ongoing pregnancy per transfer. Both the numerators and denominators map to the other study.

| Printed attribution | Testing | Control | Risk ratio | Source matching those counts |
|---|---:|---:|---:|---|
| STAR, 2019 | 38/55 | 20/48 | 1.66 | [2012 pilot, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3403960/#T3) |
| Pilot, 2012 | 137/274 | 143/313 | 1.09 | [STAR, abstract](https://pubmed.ncbi.nlm.nih.gov/31551155/) |

The 103-patient pilot used fresh transfer and array CGH. STAR used frozen transfer and next-generation sequencing. A reader extracting the large trial by name would assign it the pilot's much larger point estimate. Figure 3 in the same review attributes the STAR counts correctly for live birth. The [STAR results](https://d4z821dl16yci.cloudfront.net/pdf/Munne-2019-FS-STAR-CRT.pdf) say every ongoing pregnancy at 20 weeks continued to live birth. Identical counts across endpoints here are expected.

## What changes?

Recalculation of the upper panel of Figure 4 using the printed fixed-effect Mantel–Haenszel method gives RR 1.077 (95% CI 1.005–1.155, p=.036). Reassigning the labels leaves the estimate exactly unchanged because each study contributes the same numbers. The consequence appears when asking a study-specific question. Excluding the row labelled STAR leaves RR 1.056 (p=.135). Excluding the actual STAR counts leaves RR 1.072 (p=.069).

The review specified a switch to random effects above 75% heterogeneity. Figure 4 reports 52%. An exploratory inverse-variance DerSimonian–Laird analysis gives RR 1.093 (0.960–1.243, p=.179). This sensitivity concerns model choice, independently of the swap. In the live-birth panel of Figure 3 both methods give intervals excluding one.

## A second path through the same figures

The lower panels correctly distinguish [donor study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5330984/) live births in Figure 3 from ongoing pregnancies in Figure 4. The [2026 table](https://pmc.ncbi.nlm.nih.gov/articles/PMC13544563/) reproduces the latter counts under live birth. This is a match to an earlier published estimate with a different meaning. It cannot establish that one review copied from another. [The endpoint audit](pool_units.md) measures its effect.

The ledger records selected occurrences, not independent replications. It retains both original and reconstructed identities. [Code](plot_links.py) verifies hashes of the original figures, checks primary source counts, preserves ambiguous numerical matches and replays the four randomised rows per panel. The figure rows were transcribed by visual inspection. [Tests](test_plot_links.py) check both published summaries, ambiguous matches and the ledger. [Lean](PlotLinks.lean) verifies the additive permutation identity and that the trial ratios lie on opposite sides of 1.2, an illustrative threshold. None of these tests verifies the whole review.

[Restoring fallback transfers](strategy.md) compares all four randomised rows with first-transfer success per assigned patient.
