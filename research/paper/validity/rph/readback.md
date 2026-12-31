# What disappeared during read-back?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Freadback.md). Please use public evidence only.

A nurse reads the written orders back to the team. A clinician hears something wrong and intervenes. By the time anyone counts queries after rounds, the evidence of that skill may already be gone.

At Regina General Hospital in Canada, the [2017 audit, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5659252/) recorded at least one subsequent clarification in **11/52** rounds with read-back and **55/72** without it. That is a 55.24 percentage point difference. The [closing paragraph on page 396](https://www.cjhp-online.ca/index.php/cjhp/article/download/1702/2638#page=2) reports adoption as local standard care and asserts improved safety and faster treatment. The study measured neither injury nor time to treatment. It measured clarification time for one professional. Which evidence drove adoption remains unknown. This is an external comparator for the trauma project.

## Check the table before interpreting the effect

With 41 zeros, positions 26 and 27 are both zero. The reported median of 0.3 errors per read-back round cannot describe those counts. If rounds without errors take zero correction time, the 1.1 minute median has the same problem. If individual and total times use the same clock and events, a 3.8 minute individual median cannot fit a 2 minute maximum round total. Recover the denominators and timing definitions before calculating savings.

The direction of the recorded difference survives dropping the disputed summaries. Using just the positive rounds and attained maxima of 2 and 9, total events range from 12 to 22 versus 63 to 495. Even 22/2,202 is below 63/3,156 events per order. The intensivist chose whether to use read-back across 11 nonconsecutive weeks in two ICUs. Team, shift and case mix could affect both adoption and query rates.

## Which records would settle the upstream question?

For this calculation alone, suppose every flagged round contained an original defect. Let x and y count **distinct unflagged rounds** with an original defect in the read-back and comparison groups. These can include unnoticed defects. They count early corrections alone only if detection afterwards is complete. Multiple orders in one round count once.

The original defect rate is higher with read-back exactly when
`(11+x)/52 > (55+y)/72`, equivalently `18x > 517 + 13y`.
At y = 0 the first reversal is x = 29. At y = 17 even x = 41 gives a tie. Both histories fit the same published margins.

[Lean](Readback.lean) proves the extreme completions suffice for any partially adjudicated counts. [The audit code](readback.py) implements the rule in certificate. If 13 unflagged read-back rounds are verified initially clean, at most 28 can have had defects. A reversal is then impossible even if no comparison round hid a defect. Twelve clean rounds leave the question open. This is a finite-record bound, with no random sampling assumption. It requires reliable adjudication of the original orders. A blank log cannot certify a clean round. If flags include benign queries or newly introduced problems, reopen flagged rounds too and discard this shortcut.

## What to collect as assumptions weaken

The [order model](Readback.lean) traces one order at a time. The round calculation above uses separate aggregate counts. No order histories were recovered from the paper. The [field search](bowtie.py) compares 128 possible paths without assigning frequencies. Each row below retains all earlier complications. Minimum sets are relative to the candidate fields and the existing late flag.

| Added possibility | Question | Smallest additional record |
|---|---|---|
| Perfect detection, no early correction, every query valid | Initially defective? | None |
| Team corrects an order early | Initially defective? | Contemporaneous correction |
| Later review misses defects | Initially defective? | Correction and independent review of the post-round order |
| Benign queries | Defective order administered? | Residual defect, administration and either confirmed detection or successful rescue |
| Detected problems can remain unresolved | Defective order administered? | Residual defect, administration and successful rescue |
| Patient responses vary | Injury from exposure? | No process-only set suffices |

Prospectively preserve the first written version, intended plan, amendment times and final version. Link order, round, team and shift. Record actual administration, delays, staff minutes by role and independently assessed outcomes. Sample both silent and queried records. Use a blinded reviewer for the initial version before revealing later events.

To study tacit skill, pause a de-identified reconstruction before the correction. Ask different practitioners to mark the first cue and choose an action before explaining it. Compare unaided performance, explanation quality and a learner's transfer to unseen variants separately. Randomise access to the explanation versus a demonstration or both, with equal training time. Hold out whole teams. If cue timing adds nothing beyond written information, that weakens the proposed account of tacit recognition. The present audit cannot tell who recognised what.
