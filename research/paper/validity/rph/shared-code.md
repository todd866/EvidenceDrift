# What a team can leave unsaid

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fshared-code.md). Please use public evidence only.

“5,000, maintaining 5,000” puts a reading and a belief about a clearance in separate places. A third number might be a request. This is a teaching example. It makes no claim about required phraseology. An instructor can find out whether the student understands the distinction by making the numbers disagree.

A convention creates an expectation about what another person will do. That gives a prescriptive rule two distinct empirical questions. How good is the action it selects? How well can other people anticipate and check the action? A team can coordinate perfectly on a poor plan.

## Where the compression happens

[SharedCode.lean](SharedCode.lean) gives the receiver a local track keyed by identity. Removing the location field preserves the full message exactly when the track returns the sender's location. Either can be wrong about the world. The theorem concerns reconstruction of the report. Checking the report against reality requires another source.

Two field orders both decode correctly when shared. With unequal values, a sender who changes convention alone loses every encounter with a receiver still using the old order and gains every encounter with a receiver using the new one. In the toy model each failed decoding costs one unit. Switching pays when encounters with adopters exceed encounters with holdouts by more than the switching cost. Equal-value exercises reveal nothing about this difference. The distribution of colleagues one actually encounters matters more here than an institution-wide adoption percentage.

A receiver can also use local knowledge to select an action. The formal test asks whether worlds with the same message and context require the same response. In the worked conjunction, neither input suffices alone. The binary context represents a judgement already made. The model leaves open how much experience, time or sensory information producing that judgement requires.

## A test of deliberate code formation

Use simulated handovers. Separate current observation, agreed plan, request, accountable person and next check. Preserve the source plan independently. A sender can misremember it and the receiver can repeat the mistake faithfully.

1. Randomise teams to learn one of two equally long field orders. Pair learners within and across conventions. Include an unstructured comparison with the same facts and time budget.
2. Cross equal and unequal observation/plan values with current and stale shared records. Vary whether the sender states the supposedly shared field. Rotate scenarios across teams and keep variants of a case out of the same learner's test set.
3. Before discussion, collect the sender's intended message, the receiver's reconstruction, their independently chosen next actions and when each would seek clarification. Then record repairs and final decisions. Blind scoring to training arm.
4. Estimate the matched-order advantage on unequal cases minus its advantage on equal cases. Separately estimate the extra cost of omission with stale versus current context. Analyse at the randomisation unit and retain team membership. Measure agreement, correctness against the source, response time and unresolved mistakes separately.
5. Test unfamiliar cases with and without access to a local cue. Stratify by experience. A larger cue benefit for experienced receivers would motivate a transfer experiment. Experience itself was not randomised. A matched-order benefit confined to speed would narrow the claim to efficiency.

## An empirical warning about the unit of measurement

A [Canadian trauma chart review, Tables 2 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3851478/) reports 10/11 versus 9/11 median documented primary tasks with and without a trauma team leader. The article's body explains the medians. Its abstract describes completion in language that can invite a patient-level reading. The data describe documentation and the authors explicitly discuss missing records. They did not test the above convention.

[Reconstruction](surveys.py) builds binary matrices with 274 and 234 rows. Each pair exactly reproduces all eleven group task counts, both group medians and the pooled median. Two-sided tie-corrected asymptotic Mann–Whitney tests give the reported rounded p = 0.003 with or without continuity correction.

| Synthetic primary records | Leader, all 11 | No leader, all 11 | Difference | Rank p without continuity correction |
|---|---:|---:|---:|---:|
| A | 86/274 | 34/234 | +16.86 pp | 0.003139 |
| B | 40/274 | 56/234 | −9.33 pp | 0.002633 |

These are existence witnesses. No probabilities attach to them. They match the specified summaries, with no claim to reproduce the original software settings, patient covariates or unreported dependencies. Task-specific contrasts are unchanged. A higher rank distribution can coexist with fewer complete checklists. Counting every task equally also leaves clinical appropriateness unresolved.

The four-item secondary survey is a control. Under the ordinary even-sample median, 4/4 requires at least 138 of 274 complete. A median of 3/4 permits at most 117 of 234 complete. Lean proves that the direction survives. Yet at most 197 of 274 could have all four, from the blood gas count alone. A reported 100% median is compatible with 154 of 274 complete in the reconstruction, matching p = 0.004.

For this particular missing comparison, two additional aggregate counts would suffice. Ask how many charts in each arm contained all eleven tasks. For shared understanding, even a complete chart leaves the receiver's interpretation unknown. Collect the paired reconstructions before participants can reconcile them.

## Can someone read it back perfectly and still be wrong?

Yes. Imagine two people who disagree about the first two slots. The second person interprets the message using their own convention and then speaks it back using that same convention. The two swaps cancel. Even a thousand flawless echoes cannot distinguish these parsers. This also explains why simply making the values disagree can fail. The instructor must change the question.

Ask the listener privately to enter the observation, the plan they believe is in force and the request into separately labelled fields, in shuffled question order. Preserve the sender's intended meanings and the authoritative plan separately. An interpretation that agrees with the sender can still disagree with the plan.

[Grammar.lean](Grammar.lean) proves a general criterion. Write down the sequence of values that each slot takes across exercises. All stable role-to-slot maps can be distinguished exactly when the slots have distinct sequences. This includes a listener who uses the same slot for two different questions. One exercise with three distinct values works under perfect reporting. With two symbols, two exercises suffice.

### A check that allows a slip

Use two neutral symbols A and B in a simulation. For five exercises choose the following underlying facts. Present them in the convention under test, without these column labels. Randomise exercise order while retaining the key.

| Exercise | Observed | Understood plan | Requested |
|---|---|---|---|
| 1 | B | A | A |
| 2 | A | B | A |
| 3 | A | B | A |
| 4 | A | A | B |
| 5 | A | A | B |

Every pair of columns differs in at least three places. One wrong answer therefore leaves at most one compatible column for a given role. Lean proves uniqueness and the length bound for this separation requirement. Each binary exercise separates at most two pairs. Three pairs need at least nine separations altogether.

[The replay](grammar.py) tests the narrower case of six fixed permutations. It allows every answer on one exercise to be wrong together. All 216 clean or corrupted logs decode uniquely. Each of the 4,681 ordered binary designs of length zero through four has an explicit ambiguous log. A log fitting no permutation is a reason to examine the model. Two or more slips can also mimic another parser.

### What a hospital could learn

In simulation, randomise whether a case has a stale shared record and whether the sender states the omitted fact. Collect the semantic answers before repair, then the next action, reason for querying, repair and elapsed time. Hold the message fixed in a separate comparison while varying a contextual cue available only to the receiver. Include cases where the cue is misleading. Compare with an independently specified scenario target and allow adjudicators to mark several actions acceptable. Keep naturally occurring frequencies separate from these deliberately difficult exercises.

This separates three questions. Did we decode one another? Were our shared premises sound? Could someone recognise the exception and get the plan changed? A compulsory format could improve the first while making the third harder. The [ICU audit](readback.md) counts later queries. A reduction could reflect earlier correction or fewer challenges. Link each query to the original order and capture silent disagreements privately to distinguish those paths. The five exercises diagnose a particular coding failure under fixed assumptions. They establish neither clinical competence nor benefit.

[Daily goals](daily-goals.md) tests how a rule can make a colleague easier to predict by changing what they do. Paired simulator cases distinguish a better forecast from a worse action.
