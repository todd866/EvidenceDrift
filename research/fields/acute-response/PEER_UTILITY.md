# When does a missing interview change the funding case?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPEER_UTILITY.md). Please use public evidence only.

[CORE Table 3 and regression results](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2023.1031159/full) report separate estimates of 0.011 additional quality-adjusted life years (QALYs) and £261 saved. At £20,000 per QALY these give £481 net monetary benefit per participant. The QALY interval spans −0.043 to 0.065. This calculation concerns a point estimate only.

## Time matters

The 12-month analysis uses questionnaires at baseline, four and **eighteen** months. With straight lines between observations, one year of area under the utility curve is (7u₀ + 27u₄ + 8u₁₈)/42 for survivors. Thus an observation six months after the horizon contributes 19% of the estimate. Linear interpolation assumes that part of a later change had already happened. A shock after month twelve could violate this assumption.

Of 221 programme participants, 48 lacked the four-month observation and 99 lacked the eighteen-month observation. No programme deaths were reported. Consider a hypothetical full cohort with the published adjusted contrast as starting value. Lower only the missing programme observations by d relative to their assumed values, holding all other inputs fixed. The unadjusted area change is exactly −d × (27×48 + 8×99)/(42×221). Applying that shift to the adjusted contrast is a sensitivity model. It does not refit the regression, infer missing values or change observed responses.

| Programme-only decrement at both visits | Net benefit per person |
|---:|---:|
|0|£481|
|0.05|£256|
|0.10|£31|
|0.11|−£14|
|0.15|−£194|

Health gain crosses zero at 0.0489 and net monetary benefit at 0.1069. Neither threshold establishes that a differential this large occurred. At four months alone it takes 0.1722 to remove net benefit, at eighteen months alone 0.2819.

**Common disadvantage largely cancels.** The control arm has 51 and 96 missing of 220. Under the same trapezoid rule, a 0.10 decrement on both sides shifts net benefit by only +£14.38 using nominal counts. Removing up to four control slots at each visit from this penalty to allow for deaths gives a lower sensitivity value of −£15.92 for that shift. This brackets slot arithmetic only. Exact death dates and last observed values are needed to model the paper's separate death trajectories. The original authors also evaluated a readmission-based penalty. The programme-only scenario asks a different question.

## A second funding decision

[ENRICH Appendix 2, Tables 15–17](https://njl-admin.nihr.ac.uk/document/download/2044421#page=109) includes 130 programme and 159 usual-care participants in its four-month utility table. The [text](https://www.ncbi.nlm.nih.gov/books/NBK598297/) gives 0.002 QALYs (−0.01 to 0.01), while Table 17 gives 0.003 (−0.032 to 0.032). Whether these use different models is unclear.

Table 17's £2,066 saving supplies 97.2% of £2,126 expected net benefit at £20,000 per QALY. The reported 0.11 in QALY units is net benefit including money, far above the 0.003 health gain. At £13,000, adding 0.003 to 2066/13000 gives 0.162. Even allowing rounding of both inputs this rounds to 0.16, whereas the table prints 0.15. Neither version changes the point decision.

Separately at twelve months, excluding the top 5% of bed-day costs reduced estimated savings from £2,631 to £549, a 79% fall. The researchers report this sensitivity themselves. Excluding costly stays may discard precisely the events the programme aims to prevent. There is no evidence here that those patients were the same people who missed interviews.

[Python arithmetic](peer_utility.py) · [Lean threshold and rounding checks](PeerUtility.lean) · [Cost selection analysis](PEER_NET.md)
