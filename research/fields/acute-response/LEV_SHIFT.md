# What does a negative safety record rule out?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLEV_SHIFT.md). Please use public evidence only.

[Thase et al., Tables 2–3](https://doi.org/10.1017/S1092852916000663) report two kinds of observations in the same four eight-week depression trials. Six people had a treatment-emergent adverse event coded specifically as suicidal ideation (four active, two placebo). Yet 162 people with no recent ideation or behaviour at baseline reached a maximum Columbia scale category of ideation during treatment (111 active, 51 placebo).

Even if all six codes belong to those 162 people, at least 156/162 (96.3%) had no such code. [Lean](LevShift.lean) checks this overlap bound. It is not a reporting violation or a sensitivity estimate against a gold standard. The scale includes passive wishes, the event code uses a different reporting pathway, other codes can apply, and the authors discuss ascertainment explicitly. A model trained on absence of that one code as a negative label would erase these distinctions.

## Separate onset from persistence

| Recent baseline → worst recorded during treatment | Drug | Placebo | Difference, percentage points (approximate 95% interval) |
|---|---:|---:|---:|
| None → ideation |111/1010|51/593|+2.39 (−0.71 to +5.27)|
| Ideation → no ideation or behaviour at any recorded follow-up |73/264|36/150|+3.65 (−5.33 to +12.01)|
| None → behaviour |1/1010|1/593|−0.07 (−0.85 to +0.41)|
| Ideation → behaviour |4/264|0/150|+1.52 (−1.15 to +3.83)|

[Calculation](lev_shift.py) uses unstratified Newcombe score intervals and supplied aggregate counts. The trials had unequal allocation ratios. These are descriptive differences, without adjustment for trial mix, dropout or multiple testing. None establishes a treatment effect. A zero recent baseline does not exclude lifetime history. Maximum severity cannot tell us duration, final status or whether a person improved before worsening. The shift sample requires both baseline and follow-up data.

The [FDA review, Table 81](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2013/204168Orig1s000MedR.pdf#page=126) counts 312/1,294 and 169/754 with ideation among those assessed. The pooled paper uses the same numerators over all 1,305 and 761 safety participants. This accounts for 24.1% versus 23.9% on drug and 22.4% versus 22.2% on placebo. Neither percentage estimates new onset.

## Which rows reproduce the meta-analysis?

[Huang Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5087770/) gives 5/573 and 1/390 for suicidal behaviour. The following reconstruction reproduces RR 2.17 (0.49–9.62), p=.31, including its printed denominators when each placebo group is counted once in the table.

* [Asnis](https://www.psychiatrist.com/wp-content/uploads/2021/02/13186_efficacy-safety-levomilnacipran-sustained-release-major-depressive-disorder-phase-3-RCT.pdf#page=5) reports two cases each on 40 and 120 mg, one on placebo and none reported on 80 mg. Use safety denominators 178 and 180 against the same 176 twice. Leave out the 179 on 80 mg.
* [Sambunaris Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4047313/#T3) supplies 1/215 versus 0/214 among those assessed. Apply a half-cell correction to that comparison. The three comparisons contain 566 placebo entries for 390 people.

Using Mantel–Haenszel risk ratios, combining only the two Asnis doses yields 2.24 (0.37–13.50). Including all three gives 1.73 (0.29–10.16), or 1.97 (0.27–14.69) without the correction. Allowing the entire four-trial assessment shortfall to fall in Asnis gives corrected point estimates from 1.69 to 1.75. The other two trials contribute no further behaviour events in the pooled counts. Double-zero trials provide no direct information to this relative estimator, though they matter for absolute risk. The Asnis zero-event arm has a comparator with an event.

This is a numerical match, not access to the review file. The six people include several behaviour categories. They are not six deaths or even six attempts. Neither comparable safety nor excess risk is established by these sparse results. The studies excluded people at substantial baseline risk. See [other event definitions](LEV_PULSE.md).

[Does the pattern recur in vilazodone trials?](VIL_SHIFT.md)
