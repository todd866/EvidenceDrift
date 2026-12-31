# Can better records make a field look worse?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FVISIBILITY.md). Please use public evidence only.

A trial can measure the chosen endpoint well while leaving readers unable to check why that endpoint was chosen. At least **325 of 514** depression psychotherapy trials were rated low risk for outcome measurement and simultaneously received “some concerns” for selective reporting. This is a minimum overlap from the margins (479 + 360 − 514). A low measurement rating does not validate the endpoint as a measure of recovery. The middle reporting category includes incomplete documentation and other concerns.

## A change in what could be detected

[Miguel et al., Metapsy preprint, supplement I1 and J1](https://www.metapsy.org/assets/rob/guidance.pdf#page=88) require a prospective registration or protocol for either extreme reporting rating. Subtracting the post-2000 subset from the full table gives the earlier period. The authors explicitly discuss this detection problem. The [extraction](visibility.py) pins the 93-page version because the guidance URL is mutable.

| Publication period | Low | Some concerns | High | Total |
|---|---:|---:|---:|---:|
| Before 2001 | 0 | 53 | 0 | 53 |
| 2001 onwards | 131 | 307 | 23 | 461 |

Imagine complete documentation. Hold the extreme ratings fixed and let the same fraction p of middle ratings in both periods become high risk in expectation. Early risk is then p and later risk is (23 + 307p)/461. The trend reverses at **23/154 = 14.94%**. This is a sensitivity parameter, not an estimated prevalence. The middle category need not contain the same mix in both periods.

[Lean](Real.lean) checks the overlap bound, both directions of the threshold and an exact finite example. Suppose 46 of the 307 later middle cases would receive high ratings. Later risk becomes 69/461 (14.97%). Seven of 53 earlier cases would give 13.21%, eight would give 15.09%. Both completions reproduce every observed reporting count. Even the sign of the historical change is unidentified under this model. A high rating concerns risk of bias, never a finding of intent.

## Do the effect estimates track reporting risk?

In the same preprint, Table K1 estimates Hedges’ g against non-waitlist comparators at 0.451 for low, 0.648 for middle and 0.642 for high reporting risk. Table K2 gives the adjusted low-minus-middle contrast as −0.20 (95% CI −0.31 to −0.09), and low-minus-high as −0.19 (−0.46 to 0.08). The middle-to-high step adds little to the point estimate and is imprecise. Trial era, design and resources may affect both documentation and observed benefit. These are published model estimates, not a refit.

An [earlier depression psychotherapy survey](https://doi.org/10.1002/wps.20900) makes a stronger test of the selection story possible. Of 185 eligible trials, 75 had prospective registration by the authors’ one-month rule, 64 specified both measure and time, 19 had discrepancies and 13 were judged selective. Thus 13/64 (20.3%) is the fraction among assessable trials, 13/75 (17.3%) among prospectively registered trials. Reporting 13/185 as prevalence would implicitly clear 121 unassessed trials.

The apparent benefit in the flagged group was 0.81 SD versus 0.54 elsewhere among classified trials, expressed as positive magnitudes. Restricting to registered primary outcomes left 0.75 in the flagged group. Excluding six trials with an omitted primary outcome left 0.51. Four of six investigators replied that they dropped the outcome before data collection. Removing entire trials changes the study mix. The replies are retrospective. Neither sensitivity identifies how much inflation was caused by seeing the results.

The decisive evidence for a result-driven change would include a dated amendment, when unblinded outcomes became available, and the paired original and revised analyses. Count changes in both directions. Keep unknown timing separate. A discrepancy detectable only because someone kept better records should never count as evidence that undocumented predecessors behaved better.
