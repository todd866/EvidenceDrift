# Would the PReDicT test pay for itself at the stated thresholds?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fpredict%2FECONOMICS.md). Please use public evidence only.

The [economic evaluation](https://doi.org/10.1192/bjo.2026.11021) reports
positive incremental net monetary benefit in three comparisons where the
printed incremental costs and QALYs imply negative values. This is an
unresolved difference between estimates. It affects a decision based on
the sign of expected net benefit, without establishing that any purchase
occurred or that an intervention is ineffective.

## What was compared

Table 3 gives societal cost declines of €2,588.61 with feedback and €2,601.87
in monitored usual care. The former decline is €13.26 smaller. Neither
decline estimates the effect of monitoring itself. Both arms were monitored,
baseline resource use was extrapolated, and initiation of treatment, natural
history and participation effects remain mixed. The authors acknowledge
this limitation. The actual during-trial contrast in Table 4 is +€99.19
(95% CI −€880.30 to €1,078.67) for feedback from the societal perspective.
The difference of changes and the during-trial contrast have different baselines.

## Reconciliation

For each perspective, incremental net monetary benefit (NMB) equals
threshold times incremental QALYs minus incremental cost, using the same
estimates ([NICE, Table 6](https://www.nice.org.uk/guidance/gid-ta10889/documents/1#page=21)).
Compare Table 4 to [supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13107311.1/S2056472426110217sup001.docx)
S13, UK S14 to itself, and employed S20 to S21. Include both thresholds
and all three perspectives, EQ-5D only. Groups overlap. Counts describe
table cells in one paper.

| Sample and perspective | €/QALY | QALYs | Cost € | Reported NMB € | Implied NMB € |
|---|---:|---:|---:|---:|---:|
| Full, healthcare | 50,000 | .0039 | 210.83 | +43 | −15.83 |
| Full, health and social care | 50,000 | .0039 | 209.60 | +27 | −14.60 |
| Employed, health and social care | 34,000 | .0059 | 238.32 | +4 | −37.72 |

[Extraction](costs.py) verifies the hashes of the [main XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC13107311.1/PMC13107311.1.xml)
and supplement. All 18 comparisons miss even allowing half
of each last reported unit (0.00005 QALYs, €0.005 cost, €0.50 NMB).
As a positive control all nine cost-effectiveness ratios individually fit
that same cost and QALY rounding, allowing €0.50 per QALY ratio rounding.
The full-sample healthcare ratio of €54,630 per QALY itself puts the break-even
price above €50,000. The trial's societal sign remains positive at both
thresholds. All three reported NMB intervals in the reversal rows include zero.

## Could bootstrap averaging explain it?

Even if the bootstrap mean differs from the point estimate, changing the
threshold from €34,000 to €50,000 changes mean NMB by €16,000 times the
mean QALY difference when using the same paired draws. Costs cancel.
This holds with correlated costs and outcomes. [Lean](Costs.lean) verifies
the sum identity, rounding bounds for the three signs and a UK check.

In S13 the three reported increases are €78, €65 and €89. Each allows
±€1 from rounding. They cannot share one mean QALY gain. In UK S14 the
societal NMB falls from €388 to €50 despite positive printed QALY gain,
while the other two rise by €104 and €105. A dropped digit is possible.
In S21 the increases of €100, €98 and €98 touch at €99 under conservative
rounding. That test alone cannot exclude a common mean in S21.

Medians, different regression adjustments, independent draws or a reporting
error could produce different summaries. The published methods mention
bootstrapping and regression but do not give a reproducible bridge between
the estimates. The exact check would use the original NMB code, aggregation
rule and paired incremental costs and effects by draw. No participant records
are needed. A probability above 50% can coexist with a negative mean. No
claim here concerns the validity of those probabilities. The paper itself
concludes that cost-effectiveness remains uncertain.
