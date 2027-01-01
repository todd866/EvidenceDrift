# What did the control group actually receive?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCHOICE_AUDIT.md). Please use public evidence only.

In a [three-arm trial for social anxiety, Table 2](https://doi.org/10.1016/j.brat.2013.10.007), the mindfulness and acceptance group finished with a mean depression score of 12.41. Group CBT finished at 12.45 and the waitlist at 16.32. The same treatment therefore had a 0.04-point advantage over CBT and a 3.91-point advantage over waiting. Depression was a secondary measure. The trial used last observation carried forward for this table. The small gap between therapies does not establish equivalence.

Both comparisons have a purpose. Someone deciding whether to offer a programme now faces a different choice from someone deciding which existing therapy to replace. A single average labelled “active control” hides that distinction.

## All ten rows in the review

We traced the ten comparisons in [Alkan et al., supplemental Figure S4 and Table S4](https://ars.els-cdn.com/content/image/1-s2.0-S0165178125001210-mmc1.docx) to their reports or abstracts. The last column describes the question the design permits. In multi-arm studies we list the alternatives, without assuming how the reviewers combined them. See the [influence analysis](OTHER_MBI.md) for the numerical reconstruction.

| Study | Comparator and intervention | What changes? |
|---|---|---|
| [Mander](https://doi.org/10.1002/jclp.22695) | Individual therapy with mindfulness, progressive muscle relaxation or usual session opening | How to start the same underlying therapy |
| [López-Navarro](https://doi.org/10.1080/17522439.2021.1889649) | Rehabilitation with or without weekly mindfulness | Extra sessions and content |
| [Chadwick](https://pmc.ncbi.nlm.nih.gov/articles/PMC4967452/) | Usual care with or without group person-based cognitive therapy for distressing voices | Adding a group treatment package |
| [Böge](https://doi.org/10.1016/j.schres.2020.12.008) | Inpatient usual care with or without mindfulness group therapy | Adding a group treatment package |
| [Ahmadpanah](https://pubmed.ncbi.nlm.nih.gov/28721461/) | Citalopram alone, with stress management or with detached mindfulness | Adding therapy versus choosing an adjunct |
| [Anuwatgasem](https://murex.mahidol.ac.th/en/publications/the-effects-of-mindfulness-and-self-compassion-based-group-therap/) | Mindfulness and self-compassion group versus standard treatment in the abstract. Supplement codes PE | Exact control exposure remains unclear |
| [Buxton](https://doi.org/10.1007/s12671-019-01233-4) | Intensive day hospital versus waiting with a medication consultation | Immediate access, contact, setting and therapy |
| [Kocovski](https://doi.org/10.1016/j.brat.2013.10.007) | Mindfulness and acceptance group versus group CBT. The trial also had a waitlist | Choice between group programmes in the review |
| [Koszycki](https://pubmed.ncbi.nlm.nih.gov/32818325/) | Twelve weekly group sessions of adapted mindfulness or CBT for social anxiety | Choice between group programmes |
| [Winnebeck](https://doi.org/10.1016/j.brat.2017.10.005) | Brief training versus psychoeducation and rest | Choice of training content and practice |

The table describes assigned care. Attendance, staff skill and treatment fidelity cannot be inferred from assignment alone. Even the closely matched programmes can differ in several components.

## Holding the treatment arm fixed

In [Metapsy depression-psyctr 24.0.2](https://github.com/metapsy-project/data-depression-psyctr/tree/24.0.2), we matched study label, instrument, treatment code, multi-arm identifier, week and treatment N, mean and SD exactly among mean/SD rows. Twenty-two groups had different control codes. Fifteen included waiting. In all 15 the supplied g against waiting exceeded every alternative. Five crossed zero across comparators, all from two labels.

These are **six study labels**, with eight matches from Propst and three from Scogin. We subtracted the largest other g from the waitlist g, then averaged these gaps within label. The six-label mean gap was .282 and the median .159. Omitting one label at a time gave means from .179 to .335. These are descriptive summaries of a small selected set.

| Label | Matches | Mean extra g against waiting |
|---|---:|---:|
| [Bower](https://pubmed.ncbi.nlm.nih.gov/38917400/) | 1 | .190 |
| [Chesney](https://pubmed.ncbi.nlm.nih.gov/14645783/) | 1 | .127 |
| [Hum](https://pubmed.ncbi.nlm.nih.gov/31374471/) | 1 | .017 |
| Moldovan | 1 | .051 |
| [Propst](https://pubmed.ncbi.nlm.nih.gov/1556292/) | 8 | .797 |
| [Scogin](https://doi.org/10.1093/geront/27.3.383) | 3 | .512 |

Bower links to a later analysis of the same trial. The numbers here use database coding, which can contain [identity errors](ARM_TRACE.md). Matching is a screen. It does not prove all six data extractions are correct.

On the raw scale the common treatment arm cancels. We counted each distinct pair of control summaries once per study and instrument, including both alternatives in Moldovan. All ten endpoint comparisons showed worse scores under waiting. After subtracting baseline differences, eight still did, Chesney tied and Moldovan's comparison with the usual-care code reversed. Different scales and shared patients prevent treating these as ten independent votes.

## When does the direction change?

Let E be the control minus treatment mean at the endpoint and B the same gap at baseline. Consider E − λB, from the unadjusted endpoint (λ = 0) to the difference of changes (λ = 1). This is a sensitivity calculation. Estimating an ANCOVA slope requires information beyond these means. Subtracting changes across different observed samples can also mix attrition with improvement.

| Focal arm and comparator | Baseline gap | Endpoint gap | Difference of changes |
|---|---:|---:|---:|
| Kocovski vs group CBT | −1.19 | +0.04 | +1.23 |
| Kocovski vs waiting | −0.89 | +3.91 | +4.80 |
| Mander vs relaxation | −4.74 | −4.40 | +0.34 |
| Mander vs usual opening | −3.95 | −3.89 | +0.06 |

In [Mander Table 2](https://www.vt-mander.de/papers/Mander_et_al-2019-Journal_of_Clinical_Psychology.pdf) the mindfulness arm started worse. It finishes worse despite improving slightly more. The sign changes only above λ = 440/474 and 389/395 respectively. [Lean](ChoiceAudit.lean) checks the thresholds and the positive endpoint stability condition for rational weights in [0,1]. The original trial's fitted analyses answer more than these descriptive contrasts.

Of 900 database rows, 793 across 412 labels had mean/SD coding and both mean pairs. **34 of 793 (4.3%)** changed sign between λ = 0 and 1, across 29 labels. Fourteen started positive and twenty negative. At λ = .5, 16 had changed direction. Assuming rounding at the last displayed decimal, 28 of 34 remain reversals under all such perturbations. Among 584 rows with identical baseline and endpoint counts by arm, 22 reversed, including 17 robust to this rounding check. Equal counts do not guarantee identical participants.

These are point-estimate signs, not changes in statistical significance or clinical recommendations. The screen cannot determine why a particular analysis was chosen. [Source checks and calculations](choice_audit.py) use Python, curl and PyMuPDF. The two trial PDFs and [Metapsy release, ODC-By](https://doi.org/10.5281/zenodo.7254845) are hash-pinned.
