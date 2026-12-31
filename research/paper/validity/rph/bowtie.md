# When does a missed change become an injury?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fbowtie.md). Please use public evidence only.

A scheduled scan can reveal an important change, a nurse can notice it first, or neither signal may reach the team responsible for acting. The chart records fragments of this process. [The repeat imaging study](rescan.md) motivates the question. Its published data do not calibrate the mechanisms below.

Following the [CAA bowtie structure](https://www.caa.co.uk/safety-initiatives/working-with-industry/bowtie/about-bowtie/how-does-bowtie-work/), the hazard is an evolving intracranial injury. The **top event** is an actionable change that the responsible team has not recognised by the agreed deadline. Define the deadline and actionability criteria before outcome review. Clinical observation, escalation and reassessment are grounded in [NICE NG232](https://www.nice.org.uk/guidance/ng232/chapter/recommendations). The gates, timing assumptions and policy simulations here are research hypotheses.

    change → bedside sign × timely exam   ┐
           → timely scan × result review ┴→ concern reaches team?
                                               │ no
                                          missed change
                                               │
                                  later rescue succeeds? → intercepted
                                               │ no
                                     responsive to timely care? → pathway injury
                                                          competing injury ↗
                                                         outcome → linked record

Each channel can detect the change in the model. A failed handover defeats both. The current version treats a timely informative scan as perfectly sensitive and allows no false alarms. It collapses gradations of urgency and assumes a single deadline. A missing chart entry means no positive record. Documentation and linkage determine which positives are recorded.

## Let the model choose the next measurement

[Lean](Bowtie.lean) supplies the structural equations, alternative interventions and audit fields. [The search](bowtie.py) groups scenarios with identical records. It finds every smallest set of extra fields that forces agreement on a target, or returns a pair that still disagrees after all fields are disclosed. All fields cost one unit. The chart contains timely imaging, recorded recognition and recorded adverse outcome. Counts are numbers of logical possibilities, with no inferred frequencies.

| Assumptions relaxed cumulatively | Paths | Extra information identifying a miss | Extra information identifying pathway injury |
|---|---:|---|---|
| Perfect detection and recording, no rescue or competing harm, every miss causes injury | 4 | Already determined | Already determined |
| Bedside signs, exams, acknowledgement and handover can fail | 64 | Already determined through outcome | Already determined through outcome |
| Chart and follow-up can omit events | 256 | Independent endpoint | Independent endpoint |
| Rescue and competing harm possible | 1,024 | Reference assessment + receipt | Add rescue status to those two |
| Responsiveness to timely care varies | 2,048 | Reference assessment + receipt | Unresolved with all eight fields |

The first row builds success into the assumptions. In the second row every miss still causes harm and nothing else does. The third row explains why better linkage can appear to solve the problem. The fourth breaks that inference. In the fifth, even complete observed outcomes can leave preventability unknown.

The [proof](Bowtie.lean) gives two cases with the same record, miss and adverse outcome. One has no observable sign but a functioning imaging route. The other has visible signs and a broken handover. An extra scan helps only the first and a repaired handover helps only the second. A second proof changes the unobserved response to an unperformed scan while keeping all eight audit fields fixed. A comparative design can estimate average policy effects under suitable assumptions. It cannot reveal both potential outcomes for a single episode.

## Collection protocol to pilot

Link measurements by episode, responsible team and time. Preserve unknown, absent and not applicable separately before constructing any binary indicator. The search assumes ideal measurement of each selected field. It cannot create a reference assessment for an unscanned patient.

| Field | Proposed measurement and failure check |
|---|---|
| reference | Independent adjudication of actionable change by the deadline. Blind reviewers to subsequent outcomes. Record disagreement, evidence available and unassessable cases. |
| exam, signal | Timestamped baseline, serial findings and first concern, including clinician or family concern without a score change. Separate no examination from an examination with no change. |
| review, transfer | Acquisition, report, acknowledgement and receiving-team confirmation times. Independently check receipt of the relevant concern. A message sent alone cannot establish recognition. |
| rescue | First escalation after the deadline, who initiated it and whether timely recovery was still possible. Adjudicate uncertainty. |
| endpoint, competing | Common follow-up window across services, linked unplanned care and competing explanations. Review attribution separately from occurrence. |

Start with reference ascertainment and confirmed receipt in a consecutive sample including overrides and transfers. Test whether those fields can actually be measured reliably. If they cannot, retain bounds on misses. For mechanism attribution, add the channel and escalation timestamps even though they are redundant for the binary miss under ideal measurement. Validate each gate by seeking exceptions, such as an acknowledged result without comprehension or a change first recognised outside both channels.

## A second patient changes the question

[Queue extension](BowtieQueue.lean). Suppose adding the index review consumes the only timely slot unless spare capacity or an alternative reviewer is available. Ten constructed shifts have two index losses averted, four displaced reviews and four competing patients needing timely attention. If the last two groups never overlap, two losses are averted overall. If they coincide, two additional losses occur. Equal unit losses and deterministic response are assumptions.

The service therefore needs linked queue entry, urgency before delay, deadline, service start, alternate reviewer and subsequent outcome for other patients on the same shift. A delay and an adverse outcome together cannot establish that the delay caused the outcome. The competing need in the proof is counterfactual. Estimate policy effects across shifts with protected capacity, accounting for spillovers and case mix. No individual-level chart comparison can substitute for that design.

## Choosing a question from real margins

[One-bit replay](one_bit.py) uses the Perth margins and [repeat imaging counts](rescan.md). It minimises the worst remaining interval width among threshold questions on one count. It separately checks whether both answers settle the direction.

* For deaths among people with a trauma call, the best age band is 75–84 when standardising to the whole cohort, 65–74 for the called population and 85+ for the uncalled population. Only the target weights changed.
* Under the strong selective-imaging assumption, asking whether at least two unobserved post cases worsened minimises width. Asking whether at least one worsened resolves the sign. Without the assumption neither period's count alone guarantees the sign. These are hypothetical results under common ascertainment. Routine charts may never contain the answer.

The mathematical result concerns distinguishability inside a specified model. A new mechanism earns its place when it predicts a distinguishable failure, changes the minimum measurements or shows why a claim requires a different design.
