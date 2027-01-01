# A chimpanzee ends up with exclusive access. Did it shut anyone out?

> **Working reanalysis · open for review.** AI-assisted arithmetic from a [sanctuary experiment](https://www.nature.com/articles/s41598-024-68159-3) and [supplementary table S1](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-024-68159-3/MediaObjects/41598_2024_68159_MOESM1_ESM.docx). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Chimpanzee%20food%20routes). A reconciliation of trial counts would help.

[Watching the apparatus](ROPEWATCH.md) reconstructs all four printed percentages from the archived plotting values and asks when a rival could use the activity to decide whether to compete.

Imagine arriving in time to see food drop where only one chimpanzee can reach it. Did the animal divert the food away from a dominant competitor? In this experiment **about 22% of routes ending in exclusive access had been changed from shared access**. Most already pointed that way. A witness who saw the initial arrangement as well as the outcome could learn something quite different from a late arrival.

Ten chimpanzees could operate a seesaw before releasing food. One route allowed both animals to compete. The other gave only the subject access. Sometimes the subject started near the control that changed the route. Sometimes it had to pass the release mechanism first. The authors asked when animals would change the route. Here I ask how often those changes altered the balance of access, and what the end state reveals about the preceding action.

## Count both directions

I used the integer counts in S1. A route switched twice counts as unchanged, following the authors. The planned design gave each subject twelve trials in each of four conditions. I place the single missing trial in the far, initially shared cell because one row reports five changes at 45.4%, consistent with truncating five out of eleven. This allocation is an assumption.

| Start relative to control | Shared to exclusive | Exclusive to shared | Total changed | Net extra exclusive | Final exclusive |
|---|---:|---:|---:|---:|---:|
| Near | 45/120 | 23/120 | 68 | +22 | 142/240 |
| Far | 16/119 | 0/120 | 16 | +16 | 136/239 |

Near the control, 45 of 142 exclusive outcomes followed a diversion (32%). Far away, 16 of 136 did (12%). Pooled, that is 61 of 278. Conversely, 23 of 98 near outcomes where both could compete came from opening access. The far count was zero. These fractions depend on the experimental starting frequencies. They describe the information available to a hypothetical observer. The study did not test observer learning.

The large difference in activity has a much smaller counterpart in access. Of the 52 additional changes near the control, 46 cancel in the aggregate because 23 run each way. That leaves six. This accounting pairs counts across trials without assuming the same animal performed both actions. Comparing each animal's net count near versus far, **three gained more near, three gained more far, and four tied**. One animal contributed a difference of seven. Omitting that animal changes the pooled difference from +6 to −1. These are counts relative to the starting allocation. They do not measure an individual causal effect or replace the paper's model of changing the route.

## A discrepancy worth carrying through

The paper reports 25.9% changes from shared and 7.1% changes far. Ordinary rounding of pooled counts with the denominators above gives 62 and 17 changes respectively, each one higher than S1. The near percentage of 28.4% cannot arise by ordinary one-decimal rounding with either 239 or 240 trials. Weighting, reporting or coding could differ. The [trial archive](https://doi.org/10.5061/dryad.5tb2rbp9w) required access unavailable on this replay, so I cannot resolve the difference.

Adding one far diversion gives 62 of 279 exclusive outcomes (22.2%), a net contrast of five and a reversal on omitting the same animal if the added diversion belongs to any of the four observed far changers. This checks one plausible perturbation. It leaves the near percentage unresolved.

## What was at stake?

[Reward measurements](https://www.nature.com/articles/s41598-024-68159-3/tables/1) give the choice economic weight. With the banana initially headed for competition, subjects obtained an average of 0.25 bananas when they left the route alone and 0.97 when they diverted it. Those actions were self-selected. The article and table use conflicting labels for divisibility, so I identify the reward directly. Actual consumption can differ from access. A movement that opens access could reflect exploration, motor habits or a willingness to compete. Calling it generosity would require independent evidence.

A chimpanzee might benefit from attending to a rival's hands even if the rival has no interest in communicating. The action changes what is worth doing next. In a repeated relationship, remembering who controlled the route could also affect whom to approach later. Compare [what a failed request reveals at Taï](TAISHARE.md) and [what observers actually chose after watching strangers](WITNESS.md). The same distinction matters for reconstructing [inland shell transport](INLANDLIMPETS.md). Control over passage could be socially consequential long before the visible distribution, even when nobody makes a public display of giving.

Run `sh replay_foodroute.sh` here with curl, uv and elan. It checks the supplement hash, extracts counts without recording names, compares the [report](foodroute.txt), runs [tests](test_foodroute.py) on rounding and enumerated paths, then checks [Lean](FoodRoute.lean). The proof covers the counting identity and conditional bounds. The [script](foodroute.py) handles the table and deletions. Pass an absolute directory containing `seesaw.docx` to reuse a local supplement.
