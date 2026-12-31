# How much of the evidence for sustained response tracked who stayed well?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSUSTAINED_FRAME.md). Please use public evidence only.

An [81-study review of adult depression](https://doi.org/10.1002/wps.20906) defined sustained response as acute improvement followed by freedom from depressive relapse. Its main analysis also accepted outcomes that cannot by themselves show when improvement began or whether it lasted. The review disclosed this choice and tested a narrower definition.

## What entered the network?

We counted every arm in section D of the [2021 appendix](https://osf.io/download/gtezd/), pages 28–39. We inherited the review's selection of trials. Each study identifier had one criterion category across its arms.

| Appendix criterion | Studies | Arms | Randomized |
|---|---:|---:|---:|
| Follow-up response, labelled one year | 39 | 98 | 6,739 |
| Response imputed from continuous scores | 18 | 41 | 2,403 |
| Study authors' definition | 24 | 72 | 4,580 |
| Total | 81 | 211 | 13,722 |

The first two rows account for **57/81 studies and 9,142/13,722 randomized participants**. Those are study populations. They do not measure observed follow-up or statistical weight. Total study durations ranged from 24 to 104 weeks. The same final score can follow an early response maintained throughout, a relapse followed by recovery, or a first response just before follow-up. Even perfect conversion of a mean to a response rate cannot distinguish those histories.

The third category also varies. The first study in section D uses absence of hospitalization over two years. That outcome matters, but cannot establish symptom remission. Appendix J.1 includes **19 studies** under the narrower definition. The labels alone cannot identify those 19 or show what information was originally collected in the other 62.

## Does the narrower definition change the result?

All six active strategies compared with standard care in both analyses appear below. Odds ratios above 1 favour active care. The 95% intervals come from [Table 2](https://onlinelibrary.wiley.com/doi/full/10.1002/wps.20906) and [appendix J.1](https://osf.io/5qfuv/), pages 89–90. Discretionary means subsequent care was left to clinical practice.

| Initial treatment and subsequent care | Main | Narrow |
|---|---:|---:|
| Combined, continued | 2.90 (1.68–5.01) | 4.31 (0.73–25.43) |
| Combined, discretionary | 1.97 (1.51–2.58) | 2.00 (0.92–4.33) |
| Psychotherapy, continued | 1.76 (0.97–3.21) | 2.85 (0.72–11.18) |
| Psychotherapy, discretionary | 1.83 (1.20–2.78) | 1.72 (0.66–4.47) |
| Pharmacotherapy, continued | 1.15 (0.69–1.92) | 1.50 (0.49–4.60) |
| Pharmacotherapy, discretionary | 1.10 (0.70–1.73) | 1.16 (0.44–3.07) |

All six estimates favour active care in both analyses. Five rise. Three main intervals exclude 1 and none of the narrower intervals do. These comparisons share evidence. Counting intervals is descriptive. Some narrow comparisons against pill placebo still exclude 1, including continued combined treatment (6.61, 1.40–31.15).

For combined treatment followed by discretionary care, the estimate barely moves, yet the narrow interval allows a small disadvantage through to a large benefit. Restriction changes the studies and network as well as the endpoint. We cannot attribute the change to outcome substitution alone. These results show a loss of precision. They give no clear indication that the broader definition systematically inflated the estimates.

A clinical summary should distinguish later improvement from staying well continuously. The latter requires information about timing, subsequent episodes and observation gaps. See the [linked visit examples](EARLY_COURSE.md).

[Python](sustained_frame.py) checks the PDF hash, extracts arm counts and restricted estimates with Poppler 26.12.0 and compares manually transcribed main estimates. We did not refit the network. [Lean](SustainedFrame.lean) checks two hypothetical histories with identical endpoint totals and opposite durable rankings and proves a necessary condition for reversal when durable response implies endpoint response. That assumption need not hold under every relapse definition. Two AI readers checked the sources. No human review is claimed.
