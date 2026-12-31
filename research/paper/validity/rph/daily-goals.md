# When the team becomes easier to predict

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fdaily-goals.md). Please use public evidence only.

A prescriptive code changes the thing we are trying to predict. If everyone acts on the same brief message, an observer with that message can predict the action exactly. If two situations produce that message and require different actions, any deterministic message-only rule fails on at least one. [Lean proves both claims together](DailyGoals.lean). The existence of those situations is an empirical question. A low-dimensional summary can be sufficient for a particular task.

## Where the evidence changes meaning

The [2003 ICU daily goals study, methods p. 72](https://www.jvsmedicscorner.com/ICU-Miscellaneous_files/Daily%20goals%20Pronovost%20J%20Crit%20Care%202003.pdf#page=2) asked nurses and residents to rate their own understanding after rounds. The top two ratings counted as understanding. The [abstract](https://pubmed.ncbi.nlm.nih.gov/12800116/) reports a rise from below 10% to above 95%. A later [AHRQ teaching guide](https://www.ahrq.gov/hai/tools/mvp/modules/cusp/daily-goals-rounds-fac-guide.html) uses this study and recommends nurse read-back. The original survey cannot tell us whether two confident people would name the same goals or anticipate one another's actions.

A [different ICU study](https://pubmed.ncbi.nlm.nih.gov/23159135/) compared the goals people named. Attending-to-nurse alignment was 55% before and 38% after a door card was introduced. Different intervention, people and endpoint. Subtracting these figures from the first study would be meaningless. Neither comparison answers what happens when a private cue changes one person's intended action.

## An experiment with two ways to succeed on the metric

Use matched simulator teams with randomised access to a common default and, independently, a channel for explicitly signalling departures. Give both arms the same frozen cases. Independently vary whether the default fits and whether the actor sees a reliable or misleading cue. Before communication, record the actor's intended action privately. After communication, lock the observer's prediction before revealing the actor's committed action. Keep the goal label, confidence, actual transmission, receipt and prediction separate. Blind the panel setting the target to condition and responses. Allow abstention. Analyse by team and case, including routine cases to measure needless departures.

Consider ten exceptions where the appropriate action is to depart. These counts are constructed.

| Condition | Correct and anticipated | Correct but unexpected | Both expect and follow the wrong default | Predictable | Correct |
|---|---:|---:|---:|---:|---:|
| Starting point | 4 | 4 | 2 | 6 | 8 |
| All departures heard | 8 | 0 | 2 | 10 | 8 |
| Unheard departures abandoned | 4 | 0 | 6 | 10 | 4 |

In this restricted mechanism the observer predicts the default unless a departure is heard. Lean proves the reversal criterion. A surprise can also be wrong in practice. The [paired audit](daily_goals.py) admits all four combinations of prediction and correctness.

## Which cases need adjudication?

For the change in binary action accuracy on the same frozen scenarios, unchanged actions contribute zero even when nobody knows the target. Let D be the net gain on adjudicated pairs and U the number of unresolved pairs where actions differ. The sharp limits are D − U and D + U. Each unresolved pair can favour either arm, provided its target can vary independently across cases. Lean proves the per-case extrema. [Tests](test_daily_goals.py) enumerate 256 two-case designs against all target assignments. Resolving one changed pair removes two units of uncertainty. Stop for a positive sign only when D > U. This is a finite sample bound, without sampling inference.

Keep a separate random audit of unchanged actions. They can hide a persistent shared mistake. The shortcut fails for estimating absolute safety, for different patients before and after implementation, or when the intervention changes the target, timing or consequences of an otherwise identical action. For repeated copies of a single scenario, constrain them to share its target. The independent bounds may then be conservative.
