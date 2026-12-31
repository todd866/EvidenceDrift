# What did the combination arm actually add?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMED_CONTRAST.md). Please use public evidence only.

In 11 of 14 depression studies with antidepressant percentages available for all relevant arms, no added-treatment arm had higher recorded use than usual care. Outcomes still favoured offering the additional intervention. This supports a practical decision about adding care. It cannot tell a prescriber whether starting a drug improves the effect of psychotherapy.

## Which studies count?

The [network review](https://doi.org/10.1002/wps.20906) grouped psychotherapy delivered alongside protocolized or routine pharmacotherapy under combination treatment. We took every study in [appendix D.1](https://osf.io/download/gtezd/) containing both a psychotherapy code plus usual care (+TAU → nat) and a usual care control (TAU → nat), each followed by discretionary care. The 22 identifiers cover 29 added-treatment arms and 22 controls, with 2,749 randomized participants. The control is counted once per study.

| Printed antidepressant percentages relative to control | Studies | Randomized |
|---|---:|---:|
| Lower in every added arm | 8 | 939 |
| Identical in all arms or tied at the maximum | 3 | 245 |
| Higher in every added arm | 3 | 572 |
| Unavailable | 8 | 993 |

Two studies report identical percentages. The third reports 97.1% and 100% against 100%. These figures describe study arms. Timing, dosage and adherence cannot be assumed comparable, and the figures need not measure medication changes caused by assignment. Even if all eight missing studies had higher use, at most 11 of 22 could have higher use in every added arm.

## What survives?

We merged the added arms within each trial and pooled log odds ratios for the review's [broad response outcome](SUSTAINED_FRAME.md). Above one favours added care. Intervals are approximate 95% limits.

| Descriptive selection | Studies | Odds ratio |
|---|---:|---:|
| All | 22 | 2.02 (1.53–2.68) |
| All percentages available | 14 | 2.05 (1.45–2.89) |
| No higher use in any added arm | 11 | 2.21 (1.48–3.32) |
| Strictly lower in every added arm | 8 | 2.26 (1.41–3.61) |

The subsets overlap. The larger estimates in some subsets cannot establish that taking less medication helps. Randomization concerned the offered treatment package. Comparing trials by medication prevalence is observational. Trial populations, measurement and background care differ.

The reported direct estimate in appendix G.2.2 is 1.98 across 21 studies. Removing each of our 22 studies in turn yields 1.91–2.16. None rounds to 1.98, with 1.9724 closest. Simply dropping a study under this pooling rule cannot reproduce the published number. This constrains the [earlier alternative mappings](NODE_AUDIT.md) without establishing a source error. We used inverse-variance weights with the published network variance 0.196 held fixed, a 0.5 correction to all cells for zero counts and no additional design adjustments. Variances of zero and 0.4 give 1.82 and 2.11 for all 22 studies.

## Why a medication percentage needs a denominator

An example outside those 22 illustrates the problem. In the [case-management trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC4539297/), participants agreed to avoid starting or changing antidepressants. At entry 64/171 used them and 46/171 were taking therapeutic doses. Four increased to therapeutic doses during the study. Appendix D.1 places 37% beside case management and an asterisk beside the other arm. The published 37% is for both groups together. It cannot validate the control percentage on its own.

[Lean](MedicationMix.lean) constructs opposite treatment interactions with identical aggregate outcomes and identical 50% medication use. This is a mathematical illustration on the risk difference scale. [Python](med_contrast.py) reads the pinned OSF PDF via Poppler, counts the arms and computes the exploratory estimates. Two AI readers independently checked the source counts. No participant-level data or human review is claimed.
