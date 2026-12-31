# Can the same NICE table show both a health gain and a loss?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSHIFT_COST.md). Please use public evidence only.

Yes. In [NICE NG225 evidence review J, Table 30](https://www.nice.org.uk/guidance/ng225/evidence/j-psychological-and-psychosocial-interventions-pdf-403069580821#page=89), the two arm means imply fewer quality-adjusted life years (QALYs) with adolescent dialectical behaviour therapy (DBT-A). The incremental row and commentary say more. **The sign matters for what we teach about benefit. Neither reading makes the broad programme cost-effective at the thresholds tested.**

## Two routes from one trial

[SHIFT](https://doi.org/10.3310/hta22120) randomised adolescents to family therapy or usual care. NICE reviewed that comparison directly. Separately, it reused SHIFT to supply baseline risk, transitions and costs for a model of a different therapy, DBT-A. [Pages 84–85](https://www.nice.org.uk/guidance/ng225/evidence/j-psychological-and-psychosocial-interventions-pdf-403069580821#page=84) show a relative risk of 0.69 from four other comparisons, then bring in SHIFT. This is parameter reuse, not a second independent trial of DBT-A.

### Family therapy

[SHIFT Table 100](https://eprints.whiterose.ac.uk/id/eprint/128502/1/SHIFT%20Monograph.pdf#page=187) prints a malformed usual-care cost of £11,0301.58. Holding fixed the printed family therapy cost of £11,563.70 and incremental cost of £1,262.13 implies £10,301.57. That is a conditional reconstruction. [NICE p. 54](https://www.nice.org.uk/guidance/ng225/evidence/j-psychological-and-psychosocial-interventions-pdf-403069580821#page=54) lists £11,564 and £11,030 alongside £1,262. Subtraction gives £534. Ordinary rounding cannot account for £728. The published ratio of about £19,487/QALY is consistent with the larger increment and a gain near 0.065. This does not show that NICE used the erroneous arm mean in its separate DBT-A calculation.

The narrow interval for the five-year cost difference also needs a label. SHIFT ran [30,000 simulations](https://eprints.whiterose.ac.uk/id/eprint/128502/1/SHIFT%20Monograph.pdf#page=59). Assuming independent arm draws, 1.96 times the root sum of squared arm SDs divided by the square root of 30,000 gives £155.50. The published interval £1,106.62–£1,417.62 has exactly that half-width. This is consistent with numerical precision of the simulated mean. It does not show that underlying cost uncertainty is that narrow. The authors report only about a 50% probability of cost-effectiveness at £20,000/QALY.

### Adolescent dialectical behaviour therapy

[Table 30](https://www.nice.org.uk/guidance/ng225/evidence/j-psychological-and-psychosocial-interventions-pdf-403069580821#page=89) gives 4.18 QALYs for enhanced usual care and 4.17 for DBT-A. The printed change is +0.01. Even giving both arm means the full half-unit rounding allowance, DBT-A minus usual care cannot exceed zero. The reported £1,799 incremental cost divided by £268,601 per QALY implies **+0.00670 QALYs**, consistent with the positive row. A transposition would be one possible explanation. Only the underlying outputs could establish which cells need repair.

At £30,000/QALY, even +0.015 QALYs would justify only £450 in extra cost. Allowing the cost to round down to £1,798.50 leaves at least £1,348.50 in negative incremental net monetary benefit. The broad conclusion survives this sign discrepancy. This check holds the rest of the model fixed.

## How much quality of life does avoiding a repeat restore?

[Page 86](https://www.nice.org.uk/guidance/ng225/evidence/j-psychological-and-psychosocial-interventions-pdf-403069580821#page=86) compares a general population utility of 0.94 with 0.68 in a sample of adolescents who self-harmed. The committee questioned both levels but accepted the approximate gap on clinical grounds. A cross-population contrast can include pre-existing differences that preventing a repeat would leave untouched. [Page 94](https://www.nice.org.uk/guidance/ng225/evidence/j-psychological-and-psychosocial-interventions-pdf-403069580821#page=94) describes a much smaller alternative gap from SHIFT.

| Alternative inputs | No repeat | Repeat | Difference |
|---|---:|---:|---:|
| Page 86 ordering | .76 | .80 | −.04 |
| [Table 29 point values](https://www.nice.org.uk/guidance/ng225/evidence/j-psychological-and-psychosocial-interventions-pdf-403069580821#page=88) | .76 | .68 | +.08 |
| Table 29 beta means, α/(α+β) | .80 | .76 | +.04 |
| Pages 87 and 94 | .80 | .76 | +.04 |

The distribution parameters support the last reading. The model file is needed to verify execution. [Table 32](https://www.nice.org.uk/guidance/ng225/evidence/j-psychological-and-psychosocial-interventions-pdf-403069580821#page=93) reports £387,005/QALY with alternative utilities, still above threshold. The £807 non-repeat cost also merits reconciliation with the printed gamma parameters, which imply £824 under a shape–scale interpretation.

## Did this change practice?

[NICE recommendation 1.11.4](https://www.nice.org.uk/guidance/ng225/chapter/Recommendations#interventions-for-self-harm) says to consider DBT-A for young people with frequent self-harm and significant emotional dysregulation. The committee explicitly combined clinical judgment with the economic analysis. A negative population-average net benefit cannot establish positive net benefit for that subgroup. That requires subgroup-specific baseline risks, treatment effects, costs and longitudinal quality of life. No change to the recommendation or actual care follows from these arithmetic checks alone.

[Calculations](shift_cost.py) · [Lean rounding proofs](ShiftCost.lean) · [What the SHIFT quarterly summaries preserve](SHIFT460.md)
