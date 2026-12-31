# Can a mean score tell us how many people benefited?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPEER_TRACE.md). Please use public evidence only.

The [2022 rapid synthesis, Tables 7 and 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC9047264/) reports a favourable social integration result for adding self-help agencies to community care. It lists 505 as total sample size. That is the eight-month count in the [participatory trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC7518881/), whose baseline denominator is [disputed across reports](PEER_POWER.md). The review carries forward the F test. I found no corresponding entry for the [board-and-staff trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC7012386/), where the adjusted difference in change favoured usual care by 29.63 points (SE 7.20) on the same scale. Eligibility required a primary or explicit social focus. The reason for absence is unresolved. This was a narrative synthesis. No pooling or change to a clinical recommendation is established.

## The clinical translation fails without an event

The participatory trial describes a 10% difference in average integration improvement as an absolute risk reduction, yielding ten people needed to engage. The other paper describes a 15% difference as about 6.6 referrals needed to harm. Neither Results passage gives a binary event definition or arm risks from which to reproduce those interpretations. I found no such conversion in the main Methods. The review does not repeat these numbers.

Take ten people per arm. In usual care five improve by 20% and five by zero. Either everyone in the programme improves by 20%, or two improve by 100% and eight by zero. Both programmes beat usual care by ten percentage points on mean improvement. For a response defined illustratively as at least 20% improvement, the first gains 50 percentage points of responders and the second loses 30. [Lean](PeerTrace.lean) checks the arithmetic. These are examples, not reconstructed patients. The scale, threshold, observation time, missingness rule and arm event risks would make the clinical claim checkable.

## Two independent checks on Table 2 in each paper

For ordinary univariate F tests, partial eta squared is F × numerator df divided by (F × numerator df + residual df). In the participatory trial all five sphericity-assumed rows disagree with that identity even allowing for printed precision. All five printed values agree with the displayed lower-bound df instead.

| Outcome | Printed | From df 3,491 | From df 1,493 |
|---|---:|---:|---:|
| Empowerment |.008|.02380|.00803|
| Social integration |.024|.06900|.02401|
| Self-efficacy |.022|.06405|.02221|
| Symptoms |.009|.02670|.00903|
| Hopelessness |.009|.02595|.00877|

The reviewed F of 12.13 yields p below .001 under either displayed pair. This discrepancy does not erase that result. One cannot infer which df belong to the original fit. Fractional corrected df should not be reconstructed from rounded integers.

In the board-and-staff trial, the model footnotes give residual df 124. For a one-df coefficient test use F = t squared. Allowing half a final printed unit on both inputs, 11 of 30 pairs fail at 124. Only 123 fits all 30 among integers from 1 to 162. This is consistent with a reporting discrepancy. It does not identify a missing participant or show a reversal. [Recalculation](peer_trace.py) uses the PMC manuscript tables. Publisher proofs and original model output remain unchecked.

[CORE event risks and the cost of excluding missing questionnaires](PEER_NET.md)
