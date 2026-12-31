# Which trial results can a paired-summary audit see?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Foutside.md). Please use public evidence only.

A [predefined PubMed search](outside_plan.md) found 4,075 randomised-trial reports mentioning noninferiority in 2020–2025 outside Health Technology Assessment. Only 22 (0.54%) carried both indexed fields. The earlier [single-journal audit](hta.md) had 31 of 31, using a different search and journal. This comparison measures the reach of the audit. It cannot estimate how many summaries were actually written, read or published elsewhere.

Of 1,042 journal abbreviations, 17 supplied pairs. Four of 40 records in Human Vaccines & Immunotherapeutics and two of seven in Annals of Medicine had pairs. None of the 127 NEJM or 93 Lancet records did. Two of 997 records with a PubMed grant entry and 20 of 3,078 without one had pairs. Missing grant metadata says nothing reliable about who paid. Even a genuine association could reflect how journals deposit XML. The [metacarpal fracture record](https://pubmed.ncbi.nlm.nih.gov/36455163/) put an update in the technical field and a conventional scientific abstract in the plain-language field.

Review ledger covers all 22. Eleven excluded, two unresolved and nine with an explicit favourable decision. Eight of nine communicated a positive comparison. The remaining one endorsed an alternative without a direct parity statement. None of nine communicated the numerical margin or interval. Excluding pupil dilation, eye pressure and ST resolution as intermediate measurements leaves six favourable reports. **No clear failed clinical test entered this comparison**, so these records cannot replicate or refute the earlier two of five. In particular, the absence of a numerical margin cannot be used as a proxy for misleading reassurance.

Two useful counterexamples survived screening. A [midwifery report](https://pubmed.ncbi.nlm.nih.gov/35038990/) acknowledges population size and precision in ordinary language, though its technical abstract lacks a clear formal mortality verdict. An [antibody study](https://pubmed.ncbi.nlm.nih.gov/38687024/) preserves an unsuccessful criterion and its interval in the summary. It falls outside the clinical endpoint analysis. These are single-reader AI interpretations. The snapshot retains journal and grant strata plus paired identifiers and hashes. [The replay](outside.py) verifies the fields, not the interpretation. Counts are by report. Some title or abstract matches only discuss other studies.

## Ten bleeding events

The [contraceptive trial abstract](https://pubmed.ncbi.nlm.nih.gov/39279689/) prints 280/574 for 50.5% unscheduled bleeding or spotting in cycles 2–6. That fraction gives 48.8%. The only compatible integer is 290. The [Swedish assessment, study LPRI-424/302, Table 12](https://docetp.mpa.se/LMF/Dienogest_Ethinylestradiol%20Exeltis%20prolonged-release%20tablet%20ENG%20PAR_09001bee83e5028c.pdf#page=22) gives 290/574, the same comparator 171/235 and the same 15.9–28.6 point interval. The populations and matching comparisons support linkage. The regulator also gives 716 treated in the dienogest arm versus 706 in the abstract. Neither source supplies individual rows here. We cannot identify the stage at which the differences arose.

The abstract's 22.3 points matches subtraction of the displayed percentages. Raw regulatory counts yield 22.24 points. The abstract states a noninferiority analysis was planned and reports a significant advantage without explicitly reporting the noninferiority verdict. This is why it remains unresolved in the abstract-only ledger.

### What could actually change?

Hold the regulatory denominators fixed and vary only the first event count. Positive values mean fewer bleeding events per 100 participants with dienogest. For people outside the table, assume a binary outcome can be assigned and exhaust all assignments. These are identification bounds on completed sample proportions, without sampling uncertainty.

| Population | 280 events | 290 events |
|---|---:|---:|
| Observed 574 / 235 | +23.99 | +22.24 |
| Treated 716 / 288 | +0.44 to +38.67 | −0.96 to +37.27 |
| Randomised 734 / 294 | −1.78 to +40.08 | −3.14 to +38.72 |

Among 142 and 53 treated participants outside the table, loss of the advantage with 290 events requires at least 136, 138 or 141 additional dienogest events if the comparator has respectively zero, one or two. With three or more comparator events, reversal is impossible. [Lean proof](Bleeding.lean) and [exact calculation](bleeding.py). With all randomised participants the sign is already unresolved under both counts. No assumption that missing people experienced bleeding, or that treatment-specific bleeding was defined after discontinuation, is warranted.

The published interval favours dienogest. Even the adverse completed treated point estimate stays above the −9 point noninferiority boundary. These calculations do not reconstruct a confidence interval under attrition or overturn the trial. They show why a systematic reviewer extracting counts could derive a different sensitivity result from a reader using the reported percentages.

[Full-frame arithmetic audit](adjacent.md) examines the 4,075 reports independent of summary availability.
