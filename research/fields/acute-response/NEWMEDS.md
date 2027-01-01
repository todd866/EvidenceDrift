# How did a negative confidence limit become 70.035?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FNEWMEDS.md). Please use public evidence only.

The [German national depression guideline evidence supplement, version 3.0, page 38](https://dev.leitlinien.de/themen/depression/leitlinienreport/depression-vers3-0-suppl-evidenzgrundlage.pdf#page=38) prints an impossible confidence interval for the effect of baseline severity on antidepressant benefit. Its lower limit exceeds its upper limit. The same row leaves a score of 22 outside every severity group. Both differences are visible on the rendered page.

| Check | [Rabinowitz et al., Results and Table 1](https://doi.org/10.1192/bjp.bp.115.173906) | German evidence table |
|---|---:|---:|
| Interaction coefficient | 0.045 | 0.045 |
| 95% interval | −0.035 to 0.125 | 70.035 to 0.125 |
| Middle Hamilton band | 22–25 | 23–25 |
| Middle group size | 3,447 | 3,447 |

There is a reproducible way to generate the first error. On the [journal PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/078593D35A835A88503BD7C3B579DD18/S0007125000245480a.pdf/div-class-title-initial-depression-severity-and-response-to-antidepressants-v-placebo-patient-level-data-analysis-from-34-randomised-controlled-trials-div.pdf), page 427 visibly shows a minus sign. Poppler 25.08.0 with layout preservation returns a 7 at that position. The [publisher HTML](https://www.cambridge.org/core/journals/the-british-journal-of-psychiatry/article/initial-depression-severity-and-response-to-antidepressants-v-placebo-patientlevel-data-analysis-from-34-randomised-controlled-trials/078593D35A835A88503BD7C3B579DD18) agrees with the visible minus. This reproduces the corruption without establishing how the guideline team prepared the table.

The German authors retained the non-significant interpretation and rated the evidence very low. Correcting these entries leaves that interpretation intact. We found no evidence of a changed prescribing recommendation or that people scoring 22 were actually excluded. A program ingesting the bands literally would fail to classify them.

## Which patients contributed?

The [DS1 trial list](https://static.cambridge.org/content/id/urn:cambridge.org:id:article:S0007125000245480/resource/name/S0007125000245480sup001.pdf) contains 34 studies. Summing each sponsor's trials reproduces all four Methods subtotals. The journal's Table 1 uses a smaller denominator.

| Source | Active | Placebo | Total |
|---|---:|---:|---:|
| DS1 and Methods | 7,410 | 3,327 | 10,737 |
| Table 1 | 7,323 | 3,258 | 10,581 |
| Difference | 87 | 69 | 156 |

The three bands sum exactly to Table 1 in each arm. The German table repeats both the larger headline number and the smaller band totals. We could not reconcile the 156 from the article and DS1. Eligibility for an endpoint analysis could differ from enrolment. Nothing here establishes selective exclusions or identifies the exact denominator for every model.

## Can this validate our severity rule?

The paper reports a continuous severity interaction at the trial level (P = 0.002) and an inconclusive one using patient records (P = 0.28). A relationship between study averages cannot tell us which person should receive treatment. Neither analysis evaluated the [held-out decision rule](RETURNRULE.md), which uses patient ratings rather than Hamilton change.

The [masked extract](https://rdrr.io/cran/rbmi/man/antidepressant_data.html) cites [Goldstein et al. 2004](https://pubmed.ncbi.nlm.nih.gov/15232330/). A [Catalan medicines assessment, page 11](https://ics.gencat.cat/web/.content/Documents/assistencia/CANM/informe_duloxetina_0.pdf#page=11) identifies that study as HMATb. Its active arms sum to 86 + 91 + 87 = 264, with 89 placebo participants. DS1 lists F1J-MC-HMATB with those totals. Count this as a shared parent trial. We cannot match individual records through the masking or identify who contributed to each analysis.

[Source checks](newmeds.py) pin the three PDFs in article, DS1 and German supplement order. The checks cover counts and extracted strings. Comparing the rendered pages with the text is a separate visual check. A clinical evidence system should retain both, flag reversed intervals and uncovered scores, and keep a parent trial identifier through each synthesis.
