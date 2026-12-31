# Would the patient have improved on the same dose?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDOSE_PATH.md). Please use public evidence only.

In [Licht and Qvitzau’s sertraline trial](https://pubmed.ncbi.nlm.nih.gov/11981594/), **56% responded after doubling the dose. Among those who stayed on the same dose, 70% responded.** A follow-up visit after a successful increase can give a persuasive impression that the change worked. The comparison group shows how often that story could be misleading.

## Which decision did the trial test?

Of 1,629 participants starting at 50 mg/day, those without a 50% reduction on the Hamilton depression scale at four weeks moved to 100 mg/day for two weeks. The 295 remaining nonresponders entered a five-week randomised comparison of continuing 100 mg, increasing to 200 mg or adding mianserin (67% response). The authors report p < 0.05 for the lower response with escalation. There was no randomised test here of the **first** increase. The 70% includes any delayed benefit of the earlier change, natural recovery and other influences. It cannot separate them.

Three distinctions matter when carrying this result into practice.

* [CANMAT’s 2023 update](https://pmc.ncbi.nlm.nih.gov/articles/PMC11351064/) discusses increasing the dose or switching for tolerability concerns when improvement falls short of 20% by four weeks. Someone improving 30% by week four and 40% by week six could enter the trial’s randomised phase while already meeting CANMAT’s early improvement criterion. The trial cannot directly settle that guideline decision. [Comparisons of doses assigned at baseline](VORT_POOL.md) answer yet another question.
* [Ruhé et al.](https://pubmed.ncbi.nlm.nih.gov/18830236/) randomised after six weeks of paroxetine. Response occurred in 10/30 with an increase and 10/27 with continued 20 mg plus placebo. The trial stopped for futility and overall dropout was higher with placebo escalation. [Dold et al.](https://pubmed.ncbi.nlm.nih.gov/28903107/) pooled seven double-blind trials across five drugs. The Hamilton score analysis (999 participants) found Hedges g −0.04 (95% CI −0.20 to 0.12). Adverse-effect withdrawals were more frequent with escalation. This evidence gives little support to routine escalation and leaves room for modest effects in either direction. The review overlaps the trial literature and adds no independent cohort.
* [A UK cohort of 931,302 people with depression](https://pubmed.ncbi.nlm.nih.gov/35944378/) classified 2% of first-line antidepressant initiators as escalating, 4% as adding and 18% as switching. [A separate primary care study](https://pubmed.ncbi.nlm.nih.gov/25540076/) found that the practice attended was the strongest reported correlate of higher SSRI dose among the factors studied. Neither measures adherence to the later Canadian guidance. Neither gives the proportion escalating among eligible week-four nonresponders. Prescription records alone cannot tell us why the dose changed.

## How many apparent successes required the increase?

Take the reported 56% and 70% as exact marginal probabilities for one hypothetical population. Assume each person has a binary response under each well-defined strategy at the same horizon. In 100 units, at least 56 + 70 − 100 = 26 must respond under both strategies. At most 56 can. Thus **46.4% to 100% of responders on the increased dose would also respond on the unchanged dose** under those assumptions. The fraction responding only because of escalation could be anywhere from zero to 53.6% of escalation responders.

Allow half a percentage point of rounding either way and the lower limit becomes 50/111 (45.0%). The minimum occurs at 55.5% and 69.5%, since (u + s − 1)/u increases with both rates here. These are compatibility bounds conditional on the input rates. Sampling error, dropout and transport to another setting add uncertainty. These figures are neither confidence limits nor recovered patient outcomes.

## Can a clinician pick the right ten?

Hold even the unobserved joint response counts fixed. Imagine a sign present in ten people before the dose decision. Increase only for those ten.

| Response under the two strategies | Total | Marked in A | Marked in B |
|---|---:|---:|---:|
| Both | 46 | 0 | 0 |
| Increase only | 10 | 10 | 0 |
| Continue only | 24 | 0 | 10 |
| Neither | 20 | 0 | 0 |
| Responses under the selective rule | | 80 | 60 |

Continuing for everyone yields 70 responses in both worlds. The same selective rule gains ten in A and loses ten in B. Even knowing the exact number helped and harmed would leave the decisive relationship unknown. These deliberately extreme examples establish possibility. The trial figures supply no evidence that such a sign exists or that clinicians can recognise it.

The practical audit would record a clinician’s proposed action and reasons **before** randomisation, alongside the dose history, symptom trajectory, tolerability and patient priorities. Compare randomised strategies within those proposed-action groups, then test the rule in other practices. Collect functioning and harms alongside symptom response. That would test whether clinical judgement adds decision value even when clinicians struggle to articulate the cue.

[Lean 4.36.0](DosePath.lean) proves the overlap inequality, rounded bound, policy balance and two witnesses. [Python](dose_path.py) enumerates 31 compatible whole-number tables per 100 and 286 ways to mark ten in the displayed table, giving every total from 60 through 80. Check with `lean DosePath.lean` and `python3 dose_path.py` from this directory. The proofs check arithmetic and logical implications. Trial summaries use published aggregate reports.
