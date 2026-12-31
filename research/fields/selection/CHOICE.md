# What happens when access depends on demonstrating ability?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FCHOICE.md). Please use public evidence only.

A person can decline a role, lack access to it, or be unable to perform it. If eligibility tomorrow depends on performance today, an initial denial can prevent the very observation that would overturn it. A reliable record of inactivity can then be partly a record of the rule.

[ChoiceDynamics in Lean](Real.lean) models a state, an input and a transition law. The state may include the entire remembered history. If two laws agree on every permitted input from every state, then given a common starting point every permitted input sequence produces identical state paths for all time. A binary example separates the laws in one step when an opportunity opens. Another proof shows how tying access to prior demonstrated performance can keep the system closed forever. Capacity is a parameter of the response law in this example. It is not separately observable in the state.

The first result holds even with perfect observation of the modelled state. More sensors cannot replace an unavailable intervention. Conversely, one well-chosen binary intervention can distinguish the example. The source of the limitation is which changes the design permits. Neither high dimension alone nor a requirement of falsifiability entails it.

## When psychiatry changes the rule

[DAiP, Tinland et al.](https://doi.org/10.1001/jamapsychiatry.2022.1627) randomised 394 adults in France with schizophrenia, bipolar I or schizoaffective disorder and a recent compulsory admission. The intervention offered peer support for recording preferences for future crises. At one year 53/196 versus 79/198 had a compulsory admission, a difference of −12.86 percentage points (reported 95% interval −22 to −4 points). The primary outcome was available for everyone. Empowerment and recovery scale estimates also favoured intervention. Secondary outcomes had missing data and used imputation.

This is a counterexample to the claim that testability requires imposing the same behaviour on patients. The trial standardised the offer of help while leaving the contents of the directive open. Table 2 distinguishes completion (107 intervention participants), use during crisis (29) and compliance with the directive (22). These are distinct events. Many people may never have faced a relevant crisis. Randomisation identifies the effect of the offer under the trial conditions. It does not isolate peer contact, the act of planning or subsequent compliance. It does not estimate how often social constraint causes depression.

## A check on the secondary table

[Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC9171654/#yoi220035t3) lists 79 controls with any admission and 79 with compulsory admission. If these are raw counts over the same period, every admitted control had at least one compulsory stay. Repeat voluntary stays remain possible.

Can the other entries describe those same people? Assume 1.09 admissions on average across 198 controls, and a mean of 0.45 with SD 0.45 for the individual fraction of noncompulsory stays among the 79 admitted controls. Even allowing rounding, the group had at most 216 stays. For k stays with at least one compulsory, the noncompulsory fraction r satisfies r² ≤ r/2 + (k−1)/16. [Exact enumeration](daip.py) checks every feasible pair up to the cap. Summing gives an upper bound of 26.535 on the sum of squared fractions. The printed mean and sample SD require at least 31.089925.

Those assumptions cannot all hold. The denominator of the fraction, imputation across different records or a reporting error could explain the mismatch. The table also prints an unusually asymmetric interval of −0.13 to +0.54 around the overall admission difference of −0.04. No replacement value is assumed. Keep the secondary decomposition unresolved. Neither issue changes the arithmetic of the complete compulsory admission counts.

## What would test the larger claim?

Distinguish a person gaining a valued option from being required to exercise it. Record the options actually offered, whether declining carries penalties, which goals the person chose before treatment, subsequent ability to revise them, suffering and harms to others. Compare the effect of removing an avoidable constraint while keeping support available. If options expand without any improvement in distress or chosen activities, that weighs against the proposed mechanism in that setting. A count of options alone cannot tell whether they are safe, wanted or realistically usable.

[Prior trials and DAiP protocol comparison](CRISIS_POOL.md) separates the legal outcome from reported pressure and checks the pooled result.
