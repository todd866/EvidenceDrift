# Whose freedom does a constraint protect?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FSYSTEM_ETHICS.md). Please use public evidence only.

A person threatened in the street loses the freedom to move safely. Someone subjected to an unnecessary treatment order loses control over their own body and daily life. A family asked to provide round-the-clock supervision may have little practical freedom left. The same person can occupy several of these positions over time. Each loss belongs in the account, even if a service records only admissions or symptom scores.

## Scale changes the question

Imagine two people approaching a single-lane bridge from opposite ends. Each can enter or wait. There are four joint choices. A rule against simultaneous entry removes one. A fair, enforceable alternating schedule further restricts immediate choice and can give each person a dependable opportunity to cross. A rule always granting one side priority might prevent the same collisions while indefinitely excluding the other. The collision statistic cannot distinguish the two arrangements. A smaller set of instantaneous moves can coexist with a larger set of reliably attainable destinations. This toy example assumes both sides comply and the timetable works.

This is one way to understand the exchange between Lahontan and the Wendat statesman Kandiaronk as presented in [Graeber and Wengrow, chapter 2](https://www.thetedkarchive.com/library/david-graeber-david-wengrow-the-dawn-of-everything). The passage concerns dependence on money, hierarchy and subsistence. Lahontan anticipates social dislocation and starvation. His interlocutor imagines later generations adapting after a destructive transition. It is a mediated literary dialogue, not a verbatim record or a position shared by all Indigenous peoples. A comparison of survivors' freedom alone would condition on survival under each regime. A defence of the existing order that counts only deaths during transition would omit ongoing harms and alternative ways of coordinating.

## What a projection preserves

Let X contain the histories, affected people, time horizon, available alternatives and constraints relevant to a choice. Let S(X) be what the institution records. Fix a binary decision D, including how ties are handled. A rule using S can recover D everywhere **if and only if any two states with the same S require the same decision**. This is a statement about a given rule. It supplies no moral authority for that rule.

The [Lean proof](SystemEthics.lean) establishes both directions and two examples. Suppose b is the burden imposed by a restriction and h the harm it would avert compared with an available alternative, in hypothetical common units. At fixed b = 2, h = 1 and h = 3 give opposite decisions under h > b. A record of burden alone loses this distinction. Even the one-bit answer to h > b collapses (2,3) and (2,5), which separate under h > 2b. A summary sufficient for one weighting can fail after a change of priorities. Neither threshold is a clinical recommendation.

More generally, for a family of legitimate decisions, any two states separated by even one member must remain distinguishable. Adding affected parties or time horizons can refine this partition, never coarsen it if all earlier decisions are retained. Strict refinement requires an actual separating pair. A system can add many measured variables without adding any. Conversely, one omitted hazard can be decisive. This gives an operational sense of increasing complexity without assuming a smooth manifold or a universal law of increasing geometric dimension.

If rights are treated as constraints, first exclude impermissible options. Then compare feasible alternatives. If the feasible set itself changes with an omitted fact, test the same condition on each action's eligibility. A risk estimate does not settle eligibility. The key quantity for intervention is how much harm it prevents relative to an attainable alternative, along with what new harms it creates.

## What the violence evidence permits

This targeted source comparison separates medication exposure, legal compulsion, receiving services, public safety and safety of the patient. It contains overlapping studies. The reviews cannot be pooled again as independent evidence.

| Contrast | Observation | Limit |
|---|---|---|
| [Swedish register study](https://pubmed.ncbi.nlm.nih.gov/24816046/) | Within individuals, violent conviction rates were lower during periods on antipsychotic medication, HR 0.55 (95% CI 0.47–0.64). | The comparison removes fixed differences. Crisis timing, substance use, support and treatment engagement can change. A conviction also requires detection and prosecution. This does not estimate the additional effect of coercion. |
| [Two US randomised comparisons](https://pmc.ncbi.nlm.nih.gov/articles/PMC4164937/) | Police contact or arrest for violence against another person, RR 0.82 (0.56–1.21), 416 participants. | Both excluded people with a history of violence from randomisation. The interval admits benefit and harm. Neither rare fatal attacks nor immediate emergencies are identified. |
| [Cochrane review](https://www.cochrane.org/evidence/CD004408_compulsory-community-and-involuntary-outpatient-treatment-people-severe-mental-disorders) | One trial found less victimisation among patients under outpatient commitment, RR 0.50 (0.31–0.80), 264 participants, low-quality evidence. | This includes violent and nonviolent victimisation. Additional care could explain some protection. The patient is also a potential beneficiary of public safety measures. |
| [OCTET](https://pubmed.ncbi.nlm.nih.gov/23537605/) | Median initial compulsory outpatient treatment was 183 versus 8 days. Readmission was 59/166 versus 60/167, adjusted RR 1.00 (0.75–1.33). | The comparator was shorter supervised leave. Readmission cannot stand in for violence, subjective recovery or the full burden of restriction. |
| [2025 review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11886974/) | Among 11 studies, only two papers were randomised. The three-study serious criminal behaviour analysis yielded OR 1.01 (0.52–1.97), I² 98%. | Large between-study disagreement and wide uncertainty make a confident universal claim in either direction untenable. |

A [longitudinal review in psychosis](https://pubmed.ncbi.nlm.nih.gov/40091674/) found criminal history and substance misuse associated with subsequent violence. Diagnosis alone cannot substitute for an assessment of specific conduct, imminent threat, exposure and protective circumstances. Results about outpatient orders do not determine the response to a concrete emergency.

## How to audit a policy

Compare equally resourced voluntary care with the proposed compulsory policy where genuine clinical and legal equipoise exists. Separately record emergency action, duration, renewal, access to independent review and return to voluntary care. Record services actually offered so an unfunded comparator cannot silently answer a question about coercion. Include deaths and people lost to follow-up in the accounting.

Measure injury to others and to patients, loss of liberty, harms from treatment, housing, patient-defined functioning, family demands, staff injuries and service workload separately. Use person-time and absolute event counts. Check differential surveillance against injury records where possible. Distinguish a decrease in actual harm from relocation to families, police or another service. Report who was excluded, particularly people at high immediate risk. Treat missing evidence for that group as unresolved.

The ethical design question is whether a less restrictive arrangement can preserve safety while expanding practical options for all affected people. Where interests genuinely conflict, identify who decides, how that authority can be challenged and when it expires. AI can expose missing comparisons. It cannot acquire a mandate to choose whose losses count through predictive accuracy alone.

Lean 4.36.0 verification
