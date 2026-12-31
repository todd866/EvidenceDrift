# Why do the withdrawal counts point the other way?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLEV_SAFETY.md). Please use public evidence only.

[Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5087770/) reports 405/1,583 withdrawals on levomilnacipran and 324/1,040 on placebo. Read literally that is 25.6% versus 31.2%, while the paper reports a risk ratio of 1.24 favouring placebo. Crude rates alone cannot diagnose an error in a stratified estimate. The trial flows explain the mismatch.

## Count each participant once

| Trial | Drug started / stopped / adverse-event stops | Placebo started / stopped / adverse-event stops | Dose comparisons |
|---|---:|---:|---:|
| [Asnis](https://clinicaltrials.gov/study/NCT00969709?tab=results) |537 / 169 / 51|176 / 38 / 3|3|
| [Bakish](https://clinicaltrials.gov/study/NCT01377194?tab=results) |376 / 89 / 31|186 / 32 / 3|2|
| [Gommoll](https://clinicaltrials.gov/study/NCT00969150?tab=results) |175 / 40 / 14|182 / 33 / 4|1|
| [Sambunaris](https://clinicaltrials.gov/study/NCT01034462?tab=results) |217 / 54 / 17|217 / 45 / 7|1|
| [Montgomery](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2013/204168Orig1s000StatR.pdf#page=84) |278 / 53 / 26|279 / 68 / 18|1|
| Total |1,583 / 405 / 139|1,040 / 216 / 35|8|

Use started minus completed for the first four registries. For Montgomery use FDA Table 21 treated and completed, with adverse-event stops inferred from the [paper's rates](https://pubmed.ncbi.nlm.nih.gov/23656841/) of 9.4% and 6.5%. FDA Table 14 uses the larger randomised population and different withdrawal categories. Do not mix these denominators. These safety populations differ from the [efficacy analysis](LEV_PLACEBO.md).

Repeating placebo per dose adds 538 entries, 108 withdrawals and nine adverse-event stops. The published placebo numerators match this repeated analysis exactly, but the printed denominator counts people once. Using 1,578 placebo entries reproduces both published risk ratios, both intervals and both I² values. This is a reconstruction from public numbers, without access to the original RevMan file.

| Endpoint | Repeated placebo RR (95% CI) | Combined arms RR (95% CI) | I² before → after |
|---|---|---|---|
| Any withdrawal |1.24 (1.09–1.42)|1.18 (0.94–1.49)|42% → 56%|
| Withdrawal because of adverse events |3.15 (2.26–4.39)|2.75 (1.87–4.05)|41% → 47%|

[Python](lev_safety.py) applies the paper's fixed Mantel–Haenszel rule below 50% I² and random effects otherwise, with the same variance method as the remission reconstruction. Any withdrawal crosses the model threshold. The recalculated random-effects p is .158. Holding the model fixed instead gives 1.18 (1.015–1.379), p=.031. The repeated calculation gives p=.00084 versus the reported .008 for all causes, a separate discrepancy. [Lean](LevSafety.lean) checks the numerator identities and crude direction change.

The descriptive adverse-event withdrawal rates are 8.8% versus 3.4%. All other recorded reasons combined yield 266/1,583 versus 181/1,040. Stopping for any reason is a poor substitute for tolerability when people can leave because of adverse effects or insufficient benefit. These are recorded reasons, without a causal decomposition.

## Forward check

[Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/27822042/citations?format=json&pageSize=100) returned six indexed citing records in this check. The [blood pressure review, citation 137](https://www.frontiersin.org/journals/cardiovascular-medicine/articles/10.3389/fcvm.2021.704281/full) uses the study in a block supporting blood pressure effects. That passage does not repeat the withdrawal estimate. The [later dose synthesis](https://pubmed.ncbi.nlm.nih.gov/29127931/) explicitly studies adverse-event withdrawals. Its abstract alone cannot establish reuse of these control counts. No clinical recommendation change established.

[What does the heart-rate estimate mean?](LEV_PULSE.md)
