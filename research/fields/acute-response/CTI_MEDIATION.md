# Did family relationships prevent later admissions?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCTI_MEDIATION.md). Please use public evidence only.

The [family analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC3966976/) of the [New York trial](CTI_RETURN.md) assigns 52% of the programme effect on psychiatric rehospitalisation to improved family relationships. Randomisation covered the nine-month programme as a whole. Nobody randomised which relationships changed, when they changed or how.

## What changed first?

Table 2 distinguishes frequency of family contact from satisfaction with relationships. At nine months the assignment-by-time estimate for satisfaction was +0.66 (p=.02), while contact frequency was +0.08 (p=.67). At 18 months the estimates were +0.61 (p=.04) and +0.47 (p=.02). There is an earlier signal worth investigating. A count of calls and visits cannot tell us whether someone had a trusted person to call in a crisis or was being monitored against their wishes.

The mediation analysis used change in perceived relationship quality from baseline to month 18. The outcome included any overnight psychiatric emergency or inpatient stay during the final three six-week intervals ending at month 18. A family might rally after an admission, or a crisis might damage trust. The authors acknowledge possible reverse causation. The final rating cannot date the change.

## Which percentage?

In Results, the assignment coefficient falls in magnitude from 1.24 to 0.64 when both family measures enter the logistic model. The authors report an indirect coefficient of −0.60. Dividing by the reported total gives 0.60/1.24 = **48.39%**. The remaining coefficient gives 0.64/1.24 = **51.61%**, close to the published 52%. Allowing half a unit in the last printed decimal for each coefficient gives 47.77–49.00% for the reduction. A different calculation would need documenting. We cannot infer the source of the discrepancy.

Neither fraction establishes how many admissions family support prevented. [Nested logistic coefficients can change scale](https://pmc.ncbi.nlm.nih.gov/articles/PMC2857773/). The change from p=.04 to p=.32 does not test the difference. The reported Sobel test gives p=.10.

## Two histories with exactly the same observations

Synthetic counts per 100, unrelated to the trial estimates. Assume the final rating perfectly reflects the early state in the first history.

| Assignment | High rating, return | High, no return | Low, return | Low, no return |
|---|---:|---:|---:|---:|
| Usual care | 4 | 36 | 24 | 36 |
| Programme | 7 | 63 | 12 | 18 |

1. The programme raises the probability of a high family state from 40% to 70%. Return risk is 10% in the high state and 40% in the low state. The entire nine-point reduction runs through family circumstances.
2. The programme reduces returns from 28% to 19% through another route. Later, 4/28 and 7/19 of those who returned give high ratings in the respective arms, as do 36/72 and 63/81 of the others. Changing the later report cannot prevent an earlier return.

[Lean](CTIMediation.lean) checks the cell equalities, intervention examples and rounding inequality in thousandths. [Python](cti_mediation.py) checks the exact probability products and rounding endpoints. The example addresses these final observations alone. Earlier observations can constrain the histories.

## What would discriminate?

Use the existing nine-month measure before the late outcome window. Report missing observations by arm, prior admissions, illness trajectory and baseline relationships. Explicitly model the timing of housing stability, since the paper adjusts for housing after assignment and it could itself be a programme pathway. An earlier rating improves temporal ordering but leaves confounding possible. A separately randomised offer of a defined family intervention could test that component. The mechanism problem leaves the original homelessness comparison intact.
