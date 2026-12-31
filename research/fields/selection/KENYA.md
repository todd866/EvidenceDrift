# Does adding psychotherapy to cash improve well-being?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FKENYA.md). Please use public evidence only.

[Haushofer, Mudida and Shapiro, February 2023 working paper](https://haushofer.ne.su.se/publications/Haushofer_Mudida_Shapiro_Cash_Therapy_2023.pdf) studied a transfer worth USD 1,076 in purchasing power, five weeks of Problem Management Plus (PM+), both, and a pure control in rural Kenya. The two-stage design involved 233 villages and 5,756 people. Table 3 uses 5,309 observations except happiness (5,302) at approximately one year. This population was selected for poverty rather than diagnosed depression. See also the [J-PAL summary](https://www.povertyactionlab.org/evaluation/impact-cash-transfers-and-psychotherapy-well-being-kenya).

[Extraction](kenya.py) uses Table 3, where several estimates differ slightly from the surrounding prose. All signs below face towards improvement. Effects are in control SD units for each measure. The add-on column subtracts cash from both. Interaction further subtracts PM+ alone. Tests use reported village-clustered comparisons, columns 6 and 8. Reconstructing standard errors from the arm-level errors would lose their covariance.

| Outcome | Cash | PM+ | Both | Add-on (p) | Interaction (p) |
|---|---:|---:|---:|---:|---:|
| Well-being index | .24 | −.01 | .28 | .04 (.56) | .05 (.61) |
| Less distress, GHQ-12 | .17 | −.03 | .07 | −.10 (.19) | −.07 (.52) |
| Less perceived stress | .17 | .02 | .24 | .07 (.27) | .05 (.46) |
| Happiness | .20 | .04 | .14 | −.06 (.42) | −.10 (.31) |
| Life satisfaction | .23 | −.03 | .40 | .17 (.08) | .20 (.10) |
| Less disability, WHODAS | .02 | −.01 | .00 | −.02 (.80) | −.01 (.96) |

All four index components favour cash over PM+ alone at the point estimates. None of the six add-on or interaction tests clears .05. This leaves room for meaningful effects in either direction. The intervention arms differ in village exposure to treatment, so these are programme comparisons including possible spillovers. The trial cannot supply the missing core-only outcome in [Niger](NIGER.md).

## Statistical weights and patient priorities answer different questions

The paper increases the weight of measures that contribute less redundant information. Who values a change in which outcome is a separate question. Consider two illustrative valuations of the four components in table order, excluding the index and disability.

* 50%, 20%, 20%, 10% gives −.031 for adding PM+.
* 10%, 20%, 20%, 50% gives +.077.
* Equal weights give +.020.

These weighted sums use standardised component estimates. They are neither restandardised index effects nor observed patient preferences. [Lean](Real.lean) confirms the opposite signs under nearest-hundredth rounding. Sampling uncertainty is much larger than the rounding allowance. The calculations do not establish a subgroup harmed by therapy. They show what is lost if an AI receives only the composite estimate and is asked to rank these options under different priorities. Identifying a group-level interaction still leaves unresolved how to value its components or predict individual outcomes.

## One design check for a participant-level replication

Section I.B describes ten randomly chosen eligible households per village. Outside combined villages the team also sampled two nearest eligible neighbours per initial household. Assignment within cash-only and PM+-only villages was independent of that distinction. Combined villages treated their whole selected sample. Geography could therefore change the composition of the compared samples if a household's chance of being a nearest neighbour tracks its outcomes. Restricting all arms to the initial random draws, preserving design weights and clustering, would test sensitivity to this sampling difference if the draw flag is available. That would still leave village spillovers. We have not estimated the size or direction of either effect.

[What happens in a distress-screened Kenyan trial?](NAIROBI.md)
