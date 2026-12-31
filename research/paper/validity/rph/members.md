# Whose births are in the numerator?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fmembers.md). Please use public evidence only.

The [Canadian guideline](https://cfas.ca/_Library/Clinical_Practice_Guidance_Documents_/FET_RBMO.pdf#page=8) reports an intention-to-treat comparison in Figure 4. In [supplementary Figure 6](https://ars.els-cdn.com/content/image/1-s2.0-S1472648325005802-mmc3.docx) it restricts the populations for a per-protocol comparison. Across seven of eight live-birth rows and ten of eleven loss rows the denominators shrink. Every one of those 17 rows retains both original event counts. These are dependent rows. A cancelled transfer may contribute no event, so this pattern alone identifies no error.

## Direct check against 902 records

The [COMPETE trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC12193059/) supplies an unusually good test. The trial allowed switching treatments. Its [workbook](https://doi.org/10.1371/journal.pmed.1004630.s010) records assigned treatment, treatment received and adherence. The [replay](members.py) checks the adherence flag against actual treatment and counts outcomes within each group. It independently verifies the results against [Table S2](https://doi.org/10.1371/journal.pmed.1004630.s002). Both files are hash pinned. No individual rows are stored or printed.

| Assigned group | Adherent | Participants | Live births | Miscarriages | Clinical pregnancies |
|---|---|---:|---:|---:|---:|
| Natural | Yes | 343 | 198 | 24 | 227 |
| Natural | No | 105 | 44 | 13 | 58 |
| Hormone replacement | Yes | 410 | 172 | 55 | 234 |
| Hormone replacement | No | 44 | 23 | 0 | 23 |

Figure 4 correctly reproduces the assigned-arm counts. Figure 6a uses 242/343 and 195/410. Those denominators exclude 149 people while the numerators retain their 67 births. Restricting both gives **198/343 and 172/410**. Figure 6b similarly retains 13 miscarriages among those excluded. For the guideline's per-person comparison the counts become 24/343 and 55/410. The trial's conditional miscarriage analysis uses 227 and 234 clinical pregnancies instead.

[Lean](Members.lean) proves for any finite list and Boolean outcome that the full numerator survives restriction exactly when the excluded set contains no events. This is a membership check. Restricting on adherence can itself break randomisation.

## One replacement in each forest

| Outcome | Trial OR printed → matched | Pooled OR (Wald 95% CI) printed inputs | Pooled after substitution |
|---|---:|---:|---:|
| Live birth | 2.64 → 1.89 | 1.309 (0.995–1.721) | 1.250 (1.028–1.519) |
| Miscarriage | 0.78 → 0.49 | 0.920 (0.777–1.089) | 0.875 (0.737–1.039) |

Live-birth heterogeneity falls from 78% to 56%. The weaker point estimate has a narrower interval. With modified Knapp–Hartung the replacement interval is 0.988–1.582. The printed lower bound rounds to 1.00. This is a sensitivity analysis of the supplementary result. The main assigned-arm comparison is unchanged.

## What the other studies establish

The following checks concern the other seven rows besides [Ho](horizon.md), including COMPETE above. Counts in the two forests were manually transcribed. No uniform rule for later transfers could be established.

| Study | Population evidence | Remaining uncertainty |
|---|---|---|
| [Bellver](https://pubmed.ncbi.nlm.nih.gov/40023009/) | 306/285 assigned, 242/227 treated, 121/92 births. Both population sizes match. | Outcomes after exclusion are not specified in the abstract. |
| [Greco](https://pubmed.ncbi.nlm.nih.gov/27221477/) | 118/118 become 109/113. The [independent synthesis](https://doi.org/10.1093/humupd/dmad010) also tabulates the smaller groups. | Later transfers unresolved. |
| [Groenewoud](https://pubmed.ncbi.nlm.nih.gov/27179265/) | 1,032 enrolled, 959 analysed. Subtract 101 and 124 cancellations from 495 and 464 to recover 394 and 340. | Figure 4 starts with the analysed subset. No inference about births in later attempts. |
| [Huang](https://pubmed.ncbi.nlm.nih.gov/37859610/) | 405 randomised, 384 analysed. 67/178 and 62/206 reproduce 37.6% and 30.1%. | The abstract does not establish later outcomes for the 21 removed. |
| [Liu](https://pubmed.ncbi.nlm.nih.gov/40561125/) | Assigned strategy retained actual switches in Figure 4. See record check above. | Adherence and successful transfer are different filters. |
| [Madani](https://pubmed.ncbi.nlm.nih.gov/30707360/) | Four arms collapse to 237 and 234. Both forests use the same totals. | Arm pooling conceals distinct adjuncts. |
| [Yu](https://pubmed.ncbi.nlm.nih.gov/25091221/) | 83/262 and 82/273 reproduce the stimulated and artificial rates. | Removing 23/285 and 18/291 exceeds the reported cancellation percentages alone. |

## Separate pre-eclampsia flag

Supplementary Figure 7c assigns Bellver 7 events in the natural group and 4 in the artificial group. The abstract reports a higher rate in the artificial group, with 91 natural and 70 artificial questionnaires. Truncating 4/91 and 7/70 to hundredths of a percent reproduces 4.39% and 10.00%. Ordinary rounding gives 4.40% for the former. Swapping only those counts moves the two-study pooled OR from 1.84 (0.77–4.37) to 1.05 (0.28–3.95). The actual ascertainment population needs verification. Randomised denominators cannot repair missing questionnaires. This flag is weaker than the workbook finding.

The follow-up audit should record assignment, switch, cancellation, transfer and outcome separately for each arm. Rejecting every unchanged numerator would wrongly flag arms where only people without events left the population.

[Obstetric endpoints](obstetric.md) traces the six COMPETE event pairs in supplementary Figure 7 to trial Table 4 and the workbook.
