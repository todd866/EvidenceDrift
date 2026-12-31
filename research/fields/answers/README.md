# What is someone doing when they answer a depression questionnaire?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fanswers%2FREADME.md). Please use public evidence only.

A person may describe experience, decide how much to disclose, try to regain control or negotiate what happens next. The questioner can also change the options that seem available. In that setting answering is part of the interaction under study. An AI that makes access depend on the answer changes the interaction again.

## Evidence for those mechanisms

In the [PANDA interview study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5566896/), six participants described deliberately rating themselves lower on either the PHQ-9 or the global rating in an effort to influence how they felt. Other accounts involved delayed reactions, fluctuating symptoms and difficulty recalling prior states. Selection was deliberate. Of 86 completers examined, 44 met a mismatch rule using 15% change, 32 with pronounced mismatches were invited and 29 interviewed. These accounts establish that participants described these strategies. They cannot estimate population frequencies or the effect of answering on subsequent health.

A [recorded primary care interaction](https://openaccess.city.ac.uk/id/eprint/24470/) shows the other side. The analysis describes a clinician presenting selected response options in a way that favoured a higher severity rating during a disagreement about treatment. This is a case analysis. Neither study measures the effects of AI deployment.

## How much of the disagreement is directional?

[Table 2 of the prospective cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC8108392/#tab02) uses a different rule. A score change of at least 20% in either direction counts. The other question asks about moods and feelings relative to two weeks earlier, including slight changes. Both are self-reports. The global answer is a distinct communication worth hearing, with its own recall limitations. These are cohort observations, separate from the sertraline trial. The PANDA qualitative and quantitative papers cannot count as independent replications.

| PHQ-9 change | Felt better | About the same | Felt worse |
|---|---:|---:|---:|
| Fell ≥20% | 53 | 29 | 11 |
| Inside band | 76 | 149 | 76 |
| Rose ≥20% | 8 | 36 | 27 |

The published 236/465 disagreements comprise 19 opposite directions and 217 where one measure is neutral. The corresponding BDI-II counts are 35 opposite and 224 neutral mismatches among 468 observations. These totals cannot identify the overlap of the instruments' mistakes. A change inside the band can be nonzero and directionally concordant. The split does not assign blame to either instrument.

## What a decision system loses

Suppose a service wants to hear from everyone reporting worse mood. Triggering solely on the PHQ-9 rise band reaches 27 of 114, leaving 76 in the middle and 11 in the falling band. Adding the middle band reaches 103 but flags 372 people in total. Directly asking is a different information source. This example measures fidelity to a stated concern, not whether intervention was indicated.

Even a model designed after seeing all the outcomes and restricted to the three PHQ-9 bands must miss at least 227 of 465 three-way answers. The most frequent answer per row gives at most 53 + 149 + 36 correct. In the rise band that optimal classifier predicts “same”. This is a finite table bound, with no implication for models with raw items, history or conversation.

[Reconstruction](table.py) reads [the archived XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC8108392.1/PMC8108392.1.xml), verifies its digest and checks all ten disagreement cells. [Lean](Answer.lean) treats private and decision-linked answers as two potential responses to the same binary question. Without a restriction linking them every alternative response list of equal length fits the private observations. A bound on how many people change answers limits the excess count after linking. Equal totals can still conceal opposite switches. Neither theorem estimates actual switching.

## The next discriminating observation

Keep wording, instrument, timing and access to care fixed. Randomize whether an additional optional research answer is private or, with explicit consent, shared with the clinician. Tell participants accurately who sees it. Keep routine safety assessment and access independent. Record refusals and ask why the answer was chosen. A between-group contrast tests the effect of audience on reporting. It does not recover individual switches or test real eligibility penalties. Separately assess how clinicians understand the answers and what patients wanted to change. A small average audience effect alone cannot establish that individual meanings survived.

[Military surveys separate participation, audience and agreement](DISCLOSURE.md).
