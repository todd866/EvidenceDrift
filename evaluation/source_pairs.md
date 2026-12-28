# How far can the pooled result move if each source contributes once?

A single trial may appear in a review under several outcomes. A second review may draw on the same trial. Suppose we want one comparison for each source on the left and each comparison needs a suitable source on the right. Some choices will spend the same evidence twice.

The [pairing check](source_pairs.py) enumerates all complete assignments that use each left source exactly once and each right source at most once. It reports the smallest and largest exponentiated mean log contrasts, the row pairs that attain them, and counts on either side of one. It computes the range twice, giving each pair equal weight and then using the supplied precision weights.

## A worked example

These four possible comparisons are invented. Within a row, delta is the log estimate for the left row minus the log estimate for the right row. Weight is the reciprocal variance of that difference.

| left | right | a | b | delta | weight |
|---|---|---|---|---:|---:|
| A | X | a1 | x1 | 0.6 | 1 |
| A | Y | a2 | y1 | −0.1 | 1 |
| B | X | b1 | x2 | 0.4 | 1 |
| B | Z | b2 | z1 | −0.3 | 5 |

Four assignments look possible. Pairing A with X and B with X uses two different rows from X. It fails the source restriction. The other three survive. For A–X with B–Z, equal weights give exp(0.15) ≈ **1.16**. Precision weights give exp(−0.15) ≈ **0.86**.

The CSV interface takes the six columns shown above on standard input, with ordinary decimal numbers, and emits JSON. The Python interface exposes `bounds` and `Edge`. Input rows must use unique row keys across sources. The same row can participate in alternative pairings. A source key must always occur on the same side.

## What the range means

- Decide which outcomes, times, arms and populations can be compared before building the input. Check whether different identifiers refer to the same trial and whether a single registration covers distinct trials. The checker compares exact keys. It cannot verify independence.
- Only sources represented in the candidate pairs enter the calculation. Record exclusions separately. The code rejects duplicate row pairs, impossible assignments and a search that exceeds its limit. The defaults allow 500 left sources and five million attempted steps. Empty input gives no estimate.
- The bounds describe choices within this input. They are not confidence intervals. Counting assignments does not give their probabilities. Log contrasts within 10⁻¹² of zero count as ties. A weight requires its own justification, particularly if the underlying estimates are correlated.

[Tests and counterexamples](../tests/test_source_pairs.py)
