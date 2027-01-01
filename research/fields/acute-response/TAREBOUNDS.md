# How many events can 517 patients contribute?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FTAREBOUNDS.md). Please use public evidence only.

A [31 December report](https://sobo.live/2026/12/31/ai-scientific-research-fraud-data-fabrication-audits/) described a random-number match in a liver cancer review. [Frontiers retracted the review](https://doi.org/10.3389/fnume.2026.2083326) after the authors failed to provide raw data or a satisfactory explanation. We tested a separate question. Could the reported survival precision come from the listed populations?

**Ten of 80 standard errors across nine study labels exceed the precision possible under an ordinary unweighted binary-treatment Cox model with one event per person.** This is a conditional check. The review does not document the underlying estimators well enough to establish how the numbers arose. The names below identify rows in the retracted review, with no attribution to identifiable primary researchers.

## Give the model every possible event

For a treatment indicator coded 0/1, each untied event contributes p(1−p) to the treatment diagonal of the [observed partial-likelihood information](https://lihanqing1997.github.io/notes/survival-analysis/partial-likelihood-score-information/), where p is the weighted treated fraction at risk. This is at most ¼. With D events and N people, the ordinary inverse-information standard error of the log hazard ratio is at least 2/√D ≥ 2/√N. Estimating nuisance coefficients cannot improve this diagonal bound. We allow an extra 0.00005 for rounding before computing the minimum event count.

| Outcome and review label | People | Printed SE | Minimum events |
|---|---:|---:|---:|
| Overall survival, Ivanov 2005 | 299 | 0.1148 | 304 |
| Morales 2018 | 249 | 0.0940 | 453 |
| Alvarez 2016 | 361 | 0.0674 | 880 |
| Hsu 2014 | 534 | 0.0548 | 1,330 |
| Taylor 2023 | 570 | 0.0644 | 963 |
| Progression-free survival, Liu 2021 | 517 | 0.0510 | 1,535 |
| Hsu 2014 | 534 | 0.0792 | 637 |
| Chen 2015 | 364 | 0.0841 | 565 |
| Hernandez 2015 | 215 | 0.1239 | 261 |
| Ibrahim 2022 | 477 | 0.0528 | 1,433 |

Different variance estimators, prior information, weighting, reconstructed estimates, or wrong denominators require separate checks. No event counts were imputed. Passing this test offers no assurance that a study exists.

## Two labels, one partition

In [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13044050/), all 40 rows fall into just three joint cells of two liver-function classifications. Figures 8A and 9A repeat the same groupings and estimates. Recomputing inverse-variance means from the printed log hazard ratios, standard errors and group-specific between-study variances reproduces the plots. The two Results sections give six different answers.

| Child–Pugh / ALBI | Studies | Recomputed overall survival HR | Child–Pugh prose | ALBI prose |
|---|---:|---:|---:|---:|
| A / 1 | 11 | 5.60 | 4.17 | 4.13 |
| B / 2 | 16 | 2.54 | 3.53 | 2.51 |
| C / 3 | 13 | 2.50 | 2.60 | 2.59 |

At study level these columns cannot separately identify two modifiers. Patient-level variation within a row is unknown. Across all 40 rows the calculation gives 3.138 (95% CI 1.794–5.490), matching the main Results. The abstract gives 0.72. Reversing 3.138 gives 0.319. The abstract also reports a significant reduction in severe adverse events by odds ratio, while the Results give a risk ratio of 0.75 (0.46–1.24). Those measures differ and the inference changes.

The review attributes heterogeneity partly to universal adoption of voxel-based dosing after 2015. Table 1 lists 14 voxel-based and four conventional studies after 2015. Across all years it gives 23 voxel-based studies against 28 in the text. The 33 retrospective and seven prospective design counts do agree.

## Where the evidence trail ends

None of the 40 first-surname and year pairs matches a first-surname and year in the 20 references. That test cannot exclude aliases or secondary sources. References 13 and 14 print the same DOI for different articles. Reference 16's [printed DOI](https://doi.org/10.1016/S1470-2045(17)30893-8) resolves to a lung cancer item. Its [PubMed pointer](https://pubmed.ncbi.nlm.nih.gov/29107679/) identifies the actual SARAH trial. The review correctly acknowledges that trial's nonsignificant overall survival comparison with sorafenib. The trial does not validate the pooled claims across comparators.

On 2 January 2027 the [Europe PMC](https://europepmc.org/article/MED/41938734), [Crossref](https://api.crossref.org/works/10.3389/fnume.2026.1784215) and [OpenAlex](https://openalex.org/W7138938376) records each returned zero citing works. Indexing can lag and guidelines may use other routes. We found no demonstrated change in practice.

## Audit trail

[Python](tarebounds.py) pins the [archived XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC13044050.1/PMC13044050.1.xml) and uses manual figure transcriptions from the [publisher PDF](https://www.frontiersin.org/journals/nuclear-medicine/articles/10.3389/fnume.2026.1784215/pdf) (SHA-256 455ff06a08717cde382d3f2aea0c15a41c77ce0468669b91127060b89f825538). Check Figures 8 and 9, panels A and B, pages 9–10. Figure 3 on page 7 is captioned progression-free survival but displays the overall survival summary and OS axis label. We used the subgroup panels for progression-free survival. [Lean 4.37.1](SurvivalAudit.lean) proves the scaled integer information bound given per-event capacity, the event limit and the inverse-information assumption. It does not verify the statistical model or transcription.
