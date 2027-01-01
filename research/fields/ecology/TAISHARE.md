# What could a chimpanzee learn by watching who comes away empty-handed?

> **Working reanalysis · open for review.** AI-assisted reconstruction of published percentages. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Ta%C3%AF%20meat%20access). Counts by hunting role and outcome for each analysis sample would resolve the main uncertainty.

[Food routes](FOODROUTE.md) asks what a witness misses by arriving after a chimpanzee has already determined who can compete.

[Follow-up](MISSEDSHARE.md) calculates what changes when witnesses miss handoffs.

[A separate experiment](WITNESS.md) connects recorded attention to the witness’s own choice of whom to ask for food.

Imagine reaching the carcass after a hunt in Taï Forest, Côte d’Ivoire. You missed the chase. Can you tell who helped by watching who gets meat?

**A complete, unsuccessful request could tell you much more than a visible transfer.** In [Samuni and colleagues (2018)](https://www.nature.com/articles/s42003-018-0142-3), 97% of hunters who begged received meat, compared with 70% of bystanders who begged. Taking these percentages literally, a share is 1.39 times as likely for a hunter. Going without a share is ten times as likely for a bystander. These are multipliers on prior odds in opposite directions. A bystander here is someone who did not hunt. The imagined observer is a third animal.

A missed share need not involve an explicit refusal. The observer has to recognise a request and stay long enough to see how it ends. If unsuccessful requests seldom attract attention, the most informative outcome per observation could scarcely enter social memory. The study did not track what third parties watched or learned.

## Working backwards from the percentages

The paper reports 80% success among adult beggars overall. Suppose all three percentages are pooled over the same observations and rounded to the nearest whole percent, with ties rounded up. Enumerating possible integer tables gives these ranges.

| Candidate denominator | Tables | Hunter before seeing outcome | Hunter given share | Hunter given no share |
|---|---:|---:|---:|---:|
| Methods, 303 | 26 | 34.3–39.3% | 41.9–47.3% | 4.8–6.7% |
| [Figure 1a](https://www.nature.com/articles/s42003-018-0142-3/figures/1), 331 | 28 | 34.7–39.6% | 42.4–47.7% | 4.5–6.2% |

Both descriptions give 32 individuals and 53 events. The methods exclude catchers, scrounging and adults who did not beg from the comparison. The caption may cover a different set. Separately, the paper reports 246 instances of sharing and describes 3 hunters and 54 bystanders who begged without receiving shares. Combining those counts gives 246/303 or 81.2%, incompatible with rounded 80%. These summaries cannot all describe one pooled table under this rule. If percentages average across hunts, the inversion need not hold at all.

Allowing a full percentage point either way (lower endpoint included, upper excluded) admits tables where hunters received a slight majority of shares. **Bystanders still account for over 90% of unsuccessful requests** throughout that wider calculation. These are sensitivity ranges. Repeated observations of individuals and hunts preclude treating the rows as independent trials. This calculation neither reproduces the adjusted regression nor measures food weight.

## Why pay attention?

Suppose an observer must identify a past participant. With equal penalties for both mistakes, guessing bystander every time minimises errors in every nearest-rounding table. Watching the outcome changes the odds without changing that decision.

Now suppose overlooking a hunter costs twice as much as crediting a bystander. The decision threshold falls from one half to one third. Predict hunter after a share and bystander after a miss. Compared with the best constant prediction, this saves **0.158 to 0.175 units of expected loss per observation** across the two sets of tables, rounded to three decimals. That is the most worth paying to see a complete outcome in this toy decision with no other information. The costs are illustrative. Knowing the animals, their partnerships or their locations could change the starting odds and the value of watching.

The distinction matters for reconstructing coastal cooperation. At [Lamalera](ABSENTSHARE.md), boat and craft rights could entitle someone ashore to part of a catch. A transfer could reveal a durable relationship even when it poorly identifies today's crew. [Grooming partners in Taï](CROSSRETURN.md) offer another reason to follow the same pair across occasions. To ask how these histories accumulate, record who witnessed the work, who saw a request through to its end, and whom the witness subsequently joined. These comparisons leave the origins of communication open.

## Reproduce

Run `sh replay_taishare.sh` here with curl, Python 3.9+ and Lean 4.36.0 via elan. The [replay](replay_taishare.sh) checks the source phrases, [enumeration](taishare.py), [output](taishare.txt) and [tests](test_taishare.py). [Lean](TaiShare.lean) proves the decision inequalities and the 90% bound for any denominator under nearest rounding. The wider bands are checked numerically for the two listed sizes. Event records are available by request according to the paper.
