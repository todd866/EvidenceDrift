# Can an AI identify a trial’s primary result?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FREADING.md). Please use public evidence only.

A PubMed trial identifier can lead to a protocol, a subgroup analysis or a secondary report. Two AI readers agreed on the presence of an exact numerical match in four cases, its absence in fifteen and disagreed once. Agreement is useful for triage. Both readers could still miss the same result.

## Masking and selection

[Sample code](reader_sample.py) takes the first 100 pairs in the 382-pair hash queue, excludes 15 trial IDs to reduce prior exposure from project work and logs, then uses a second hash order to select 20 distinct trials. Multiple linked articles give a trial more chances to enter. The choices preceded the comparison but followed earlier project work. This is a pilot, with neither population weights nor guaranteed freedom from prior exposure.

Codex read the current short trial title, first listed primary measure and timing, paper title and abstract without the queued Gemini decisions. Gemini received additional identifiers and indexing metadata via its prompt. Neither reading checked historical registration. Codex required a numerical comparison for the named measure, population, comparison and horizon, accepted compatible wording, and treated significance alone as insufficient. It counted a protocol as a different publication, and accepted an otherwise clear effect without verification of imputation. The second readings and input hashes were committed at ec6d944 before inspecting the paired answers. [Comparison code](agreement.py) checks all 20 hashes and IDs against the private snapshot. The table preserves the first comparison even if a future model changes.

| Codex reading | Gemini exact | Partial | Different | Unclear |
|---|---:|---:|---:|---:|
| Exact | 4 | 1 | 0 | 0 |
| Partial | 0 | 4 | 1 | 1 |
| Different | 0 | 1 | 7 | 1 |
| Unclear | 0 | 0 | 0 | 0 |

Four categories gave 15/20 agreement (illustrative 95% Wilson interval 53–89%, unweighted κ 0.632). Exact versus all others gave 19/20 (76–99%, κ 0.857). Wilson intervals assume independent draws and do not capture selection or shared model errors. The four other disagreements were a protocol (5), an OCD substudy (10), balance tests (16) and an unnamed attention task (20). No clinical adjudicator supplied a reference standard.

## What resolved the disputed match?

In [FIT-PLESE](https://clinicaltrials.gov/study/NCT02432209), the registry field says “Rate of Good Birth Outcomes” at delivery with an approximate study duration. The abstract reports healthy live birth. Gemini held back because the wording and elapsed time were not explicit. Codex accepted birth as the event clock.

The [protocol §10.3.1](https://cdn.clinicaltrials.gov/large-docs/09/NCT02432209/Prot_SAP_ICF_000.pdf#page=55) specifies singleton or twin birth at ≥37 weeks, 2,500–4,000 g and no major congenital anomaly. The [article, Table 3 and note](https://doi.org/10.1371/journal.pmed.1003883) confirms the gestation, weight and anomaly criteria and the same counts. This supports the substantive link. The abstract alone leaves exact cutoffs and multiple-birth handling uncertain. Neither label was changed. The document is a later protocol version, with no inference about the original registration.

The intensive group lost more weight (6.6% versus 0.3%), yet had 23/188 healthy live births versus 29/191 under the exercise comparator (RR 0.81, 95% CI 0.48–1.34). A successful weight intervention and uncertain reproductive benefit can coexist. A retrieval system needs separate fields for what changed, what the trial sought to change, and what matters to the patient.

A second [source check](RICH.md) follows a partial match through a larger trial.
