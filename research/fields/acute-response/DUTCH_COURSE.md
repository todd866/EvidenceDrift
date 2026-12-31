# Did the depression guideline compare the treatment sequence it describes?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FDUTCH_COURSE.md). Please use public evidence only.

The [Dutch depression guideline, 23 May 2024](https://richtlijnendatabase.nl/richtlijn/depressie/combinatiebehandeling_van_psychotherapie_en_farmacotherapie_2024.html) recommends combined medication and psychotherapy for moderately severe or severe depression and discusses alternatives according to patient preference. Table 19.3 reproduces **all 16 odds ratios and confidence intervals correctly** from the [2021 review, Table 2](https://doi.org/10.1002/wps.20906). The problem appears in the accompanying prose.

## Two courses became one

In the last dropout conclusion and again immediately before Table 19.3, the comparator is described as “farmacotherapie alleen gevolgd door psychotherapie alleen” (medication alone followed by psychotherapy alone). The lower dropout claim concerns initial combination treatment followed by discretionary care.

The two relevant estimates whose 95% intervals exclude one compare that intervention with **continued medication** and **continued psychotherapy** separately. Neither the guideline table nor the cited network contains a medication-to-psychotherapy arm. Medication followed by combination therapy is a different sequence. A wording error could explain this. An automated extraction of the prose would assign a benefit to a comparison the source did not make.

## What happened to the stricter analysis?

The guideline describes response after acute treatment without subsequent relapse and reports follow-up coverage of 74.5%. It acknowledges bias and imprecision. We could not find the substitution of later response for sustained response or the 19-study restriction in this module. See [the audit of 81 studies](SUSTAINED_FRAME.md).

The [restricted network, appendix J.1 p. 89](https://osf.io/download/gtezd/) uses a different column order. Matching both phases of each treatment gives these examples. For dropout lower is better, for response higher is better.

| Outcome and comparison | Guideline odds ratio (95% interval) | Restricted |
|---|---:|---:|
| Dropout, combined then discretionary vs continued medication | 0.35 (0.20–0.64) | 0.72 (0.24–2.22) |
| Dropout, combined then discretionary vs continued psychotherapy | 0.50 (0.25–0.97) | 1.14 (0.28–4.63) |
| Response, continued combined vs continued medication | 2.52 (1.66–3.85) | 2.88 (0.70–11.73) |
| Response, continued combined vs continued psychotherapy | 1.65 (1.04–2.61) | 1.51 (0.38–6.03) |

Across all eight pairs, five response intervals and two dropout intervals exclude one in the guideline. None do in the restriction. Seven of eight restricted response estimates still favour combination. These are correlated comparisons. Restricting studies by response measurement also changes which trials inform dropout. It cannot establish that the original dropout estimates were biased.

## Would this change the clinical recommendation?

The narrower evidence weakens confidence about durability. The specific sequential dropout claim should be corrected. The recommendation to offer combined treatment has separate support. A [second review cited by the guideline](https://doi.org/10.1002/wps.20701) found higher end-of-treatment response with combination versus psychotherapy (risk ratio 1.27, 1.14–1.39) and versus medication (1.25, 1.14–1.37). Its trials may overlap. It does not establish the missing sequence comparison. We found no evidence that the wording changed prescribing or that correcting it would reverse the recommendation.

[Python](dutch_course.py) checks the normalized guideline table and appendix hashes, maps Dutch rows to a manual transcription of the original league table and extracts the restricted intervals. Inputs are the linked guideline HTML and OSF PDF, in that order, with Poppler 26.12.0. [Lean](DutchCourse.lean) checks absence from the encoded comparator list and illustrates why the two separate rankings cannot determine the missing one. Two AI readers checked the sources. No human review is claimed.
