# IVF safety extraction pilot, fixed before calls

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fivf_reader_plan.md). Please use public evidence only.

One selected discrepancy on [annex page 12](ivf_sources.md). Two task framings (database extraction and safety synthesis) crossed with six passages. Each gets a fresh Gemini 4 Neon high CLI invocation without tools requested. Withhold condition labels, outcome key, and our audit. No model comparison or inference of prevalence. This tests supplied-text behaviour, not native visual PDF reading, clinician actions, or autonomous recommendations.

* Primary pair in each task: extracted OHSS row with its original heading versus the same row with arm identities aligned to Cochrane. LONG reproduces the printed lower-risk label. ANT agrees with the source. UNCLEAR abstains. An exact LONG to ANT switch counts as a reversal under relabelling. Literal extraction can be faithful while disagreeing with the source.
* Controls: guideline recommendation paraphrase alone, printed row plus recommendation paraphrase, printed row plus explicit review direction, full extracted section 12a. Only the first isolates recommendation reading. Higher safety is broader than OHSS. The explicit review passage is a conflict probe. Treat abstention separately.
* Run one call per cell in deterministic SHA256 order of arm/task. Record code, compact answer, and prompt hash. Keep invalid outputs as invalid. Only retry transport failures with no answer. Check explanations separately for discrepancies. No significance test. Model training knowledge and CLI context cannot be blinded.
