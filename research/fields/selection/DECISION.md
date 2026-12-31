# Which decision would this evidence change?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FDECISION.md). Please use public evidence only.

[Australian Defence aviation safety management](https://dasa.defence.gov.au/safety-management-systems) places responsibility on organisations to control risks. [Australian clinical standards](https://www.safetyandquality.gov.au/national-standards/nsqhs-standards/recognising-and-responding-acute-deterioration-standard) already recognise escalation and knowledge of individual warning signs from people and families. For a psychiatric service, ask which failure is being prevented, who can act on new information, how the person can challenge the decision, and when the control expires.

## One decision, two possible signals

[Lean](Real.lean), namespace DecisionValue, considers a decision maker who can act after observing one of two signals. The entries a,b are probability-weighted utilities of actions A and B under the first signal, c,d under the second. The expected gain from seeing the signal before acting is

    max(a,b) + max(c,d) − max(a+c,b+d).

It is strictly positive exactly when the preferred action strictly reverses across signals. This assumes fixed payoffs, feasible actions and a risk-neutral objective. A study that changes the feasible actions, supplies a safety check, improves future research or helps people deliberate may have value outside this calculation.

Example with 100 people each at 10% and 30% event risk. Predicting 20% for everybody yields Brier loss .16. Giving the correct group risks lowers it to .15. If an intervention costs four units per person and prevents ten units of loss per event, neither group warrants it. Decision gain is zero. At cost two, treating only the upper group gains 100 units per 200 people over either uniform policy. Same finding, different operating conditions. These are hypothetical utilities, not treatment recommendations.

[Full check of a cross-site example](EUNOMIA.md) shows why a report might justify reviewing whose experience is missing but provide little basis for ranking services. A proposed governance response is to arrange independent follow-up, preserve a neutral answer, and review cases where a person says refusal was unsafe. The persons responsible for reviewing and lifting restrictions would need to be named locally. The study does not test that response.

## Where incentives enter

[Rice et al. (2020)](https://doi.org/10.1136/bmj.m2081) located eligible promotion guidelines at 92 of 146 institutions with biomedical faculties. Of those 92, 87 mentioned peer-reviewed publication, 62 grants, one data sharing and none registration. These are historical mentions. The study did not score whether a clinical decision changed or measure promotion committee behaviour.

Lean checks the narrow implication that if one project earns more private reward while another has more decision value at equal cost, the rankings diverge. The inequality is an assumption. To estimate it, sample funded and declined proposals with a stated clinical decision before results are known. Blind reviewers to publication outcomes. Record implementation, abandonment, preserved safeguards, harms and reasons for inaction alongside publication and career outcomes. A defensible decision to retain current practice can be useful. Counting policy changes would recreate the incentive problem.

[What did the prediction buy?](STRATIFIED.md) follows two development models into a later trial of treatment allocation.

[Which intended treatments disappear before the payer sees a request?](MAINE.md)
