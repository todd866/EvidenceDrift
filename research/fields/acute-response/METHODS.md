# Which patients determine the drug ranking?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMETHODS.md). Please use public evidence only.

In trial 309, carrying the last measured score forward favoured venlafaxine ER by 0.4 HAM-D-17 points. Comparing patients observed at week eight favoured desvenlafaxine by 1.5. The smallest corresponding gaps allowed by rounding are 0.3 and 1.4. These are descriptive rankings. The FDA table supplies tests against placebo and does not establish superiority between drugs. In 317 venlafaxine led under both methods.

## Three flexible-dose trials

Extra reduction in HAM-D-17 score on desvenlafaxine versus placebo, calculated from printed group means. The four p-values below are the sponsor's comparisons reported in [FDA statistical review tables 3.5–3.6](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2008/021992s000_StatR.pdf#page=60).

Trial | Last observation carried forward (primary) | Observed at week eight | Primary p | Observed p | Mixed model p | ETRANK p
---|---:|---:|---:|---:|---:|---:
309 | 0.90 | 3.60 | .381 | <.001 | .011 | .028
317 | 0.72 | 1.70 | .488 | .173 | .074 | .353
320 | 1.60 | 2.83 | .078 | .008 | .012 | <.001

In 309, 14 desvenlafaxine patients, seven venlafaxine patients and zero placebo patients left with only one post-randomisation observation. The reviewer removed these 21 in a separate sensitivity analysis and reran the primary method. Desvenlafaxine versus placebo moved from p=.381 to .0065. In 320 the analogous exclusion (12 versus four) moved p=.078 to .04. The [reviewer linked the imbalance to adverse events](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2008/021992s000_StatR.pdf#page=63). Individual reasons remain unverified.

Carrying forward freezes early scores. Restricting to observed outcomes selects on remaining under observation. A mixed model uses longitudinal observations under assumptions about missingness. None directly recovers the unmeasured outcomes after stopping. A service deciding what to start needs follow-up after discontinuation, including harms and subsequent treatment.

## What the journal reported

The [FDA medical review §6.7.2](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2008/021992s000_MedR_P2.pdf) describes prespecified alternative analyses. The [published paper](https://pubmed.ncbi.nlm.nih.gov/18545056/) explicitly describes post hoc pooling of 309 and 317 and reports a mixed-model advantage of 2.34 points over placebo (p<.001). The reviewer's exclusion exercise is separate. Trial 320 was outside that pool. These selected trials cannot estimate the prevalence of selective reporting.

The desvenlafaxine range was 200–400 mg/day. The [US label §2.1](https://www.accessdata.fda.gov/drugsatfda_docs/label/2023/021992s051lbl.pdf#page=3) recommends 50 mg/day and describes more adverse reactions and discontinuations at higher doses without demonstrated additional benefit.

[Arithmetic](dropout_methods.py) uses transcribed aggregates from indexed FDA text. [Lean](Methods.lean) verifies the conditional 309 rounding bounds in hundredths and cancellation of a shared comparator. Neither checks transcription or sampling uncertainty. Pending independent review.

[What changed at 50 mg in employed adults?](EMPLOYED.md)
