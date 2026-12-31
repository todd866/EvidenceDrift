# What disappears when a hospital visit stands in for a year of self-harm?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSHIFT460.md). Please use public evidence only.

At least **140 young people** in SHIFT had a positive first-year interview history without a matching positive first-year hospital endpoint in the published counts, even allowing for four people with uncertain timing. The trial measured both. Its authors explicitly [discussed the possibility](https://eprints.whiterose.ac.uk/id/eprint/128502/1/SHIFT%20Monograph.pdf#page=195) that family therapy might alter whether families seek help.

## Compare the same year

The [trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC5835764/) randomised 415 young people to family therapy and 417 to usual care. Its primary 18-month comparison of time to repeat self-harm leading to hospital attendance found no clear difference (adjusted hazard ratio 1.14, 95% interval 0.87–1.49). The following reconstruction uses the **first 12 months** only.

| First-year count | Family therapy | Usual care |
|---|---:|---:|
| [Hospital endpoint positive](https://eprints.whiterose.ac.uk/id/eprint/128502/1/SHIFT%20Monograph.pdf#page=120) | 91 | 82 |
| [Interview timeline available, Table 64](https://eprints.whiterose.ac.uk/id/eprint/128502/1/SHIFT%20Monograph.pdf#page=129) | 260 | 200 |
| At least one positive quarter | 186 | 131 |
| Minimum interview positives outside the hospital count, before timing allowance | 95 | 49 |

Even if every hospital-positive participant was also interview-positive, at least 317 − 173 = 144 interview positives remain. Subtract four more because the investigators coded four people with unknown timing positive at every time point. The bound concerns missing overlap in published endpoints. It does not prove that 140 people never sought care, that records were complete, or that every interview was accurate. The 317 and 173 counts have different ascertainment and cannot be divided to estimate sensitivity.

## What can the quarterly summaries recover?

For family therapy, 164 had a positive first half and 148 a positive second half. The union was 186. Therefore exactly 126 had both. For usual care the corresponding calculation is 113 + 106 − 131 = 88. Those are coded histories among respondents. Neither duration within quarters nor continuing symptoms between reports is known.

| Coded pattern | Family therapy / 260 | Usual care / 200 | Possible difference in percentage points |
|---|---:|---:|---:|
| Both halves | 126 | 88 | +4.46 |
| At least two quarters | 126–153 | 88–112 | −7.54 to +14.85 |
| First and last quarters | 75–110 | 40–72 | −7.15 to +22.31 |
| Every quarter | 49–93 | 16–59 | −10.65 to +27.77 |

Changing the time resolution changes what is identifiable. Retaining every reported first-year quarterly, forward cumulative and backward cumulative total still permits **opposite rankings** for every-quarter recurrence. Removing the four uncertain positive histories from whichever arm has the higher rate cannot by itself reverse the both-halves ordering or eliminate the two opposite examples for all four quarters.

[Python](shift460.py) represents the 16 possible quarterly histories by aggregate frequencies. It checks each extremum with both a feasible integer histogram and a matching linear inequality using exact integer arithmetic. [Lean](Shift460.lean) verifies the per-history lower-bound inequality, both-halves arithmetic, unmatched count bound and opposite comparisons. These are identification bounds from Table 64. Additional linked data could narrow them. They are not confidence intervals.

## What decision does this support?

Interview coverage was 62.7% versus 48.0%. The first-year respondent difference cannot establish that one treatment caused more self-harm. Even holding all coded responses fixed, allowing every missing interview either answer permits an all-randomised difference for any recurrence between −38.63 and +50.75 points. The hospital comparison retains a separate use for planning acute services.

A more informative release would cross-tabulate interview patterns, missing interviews and hospital attendance by arm, pooling sparse cells for confidentiality. Ask whether support changed recurrence, willingness to seek help, or both. [ED-SAFE 2](EDSAFE2.md) poses a related question in a different population. The SHIFT counts cannot supply a correction factor for that study.
