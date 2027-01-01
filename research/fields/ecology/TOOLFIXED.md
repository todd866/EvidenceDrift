# When the other chimpanzee cannot give a tool back today

> **Working reanalysis · open for review.** AI-assisted comparison of published counts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fixed%20tool%20roles). The order and original coding of transfers would settle several questions.

**At least 29 handovers in response to requests occurred in the final half of the blocks.** In three mother–offspring pairs, the animal holding a useful tool kept supplying it even when the recipient had no way to return a tool in that session. How often the holder offered it without being asked is harder to establish.

## Who had an immediate reason to pay attention?

In [Yamamoto, Humle and Tanaka (2009)](https://doi.org/10.1371/journal.pone.0007416), a stick or straw let one chimpanzee get juice. In the [earlier experiment](TOOLRANK.md) both animals needed a tool held by the other. In experiment 2 only one had a juice task. Each mother held the tool for 24 trials over six sessions. After more than a week without tests the offspring took that role for 24 trials. The animals could still interact outside the task.

Suppose two coastal households depend on each other at different times of year. Observing one household lend equipment for a week tells us little about the eventual balance of exchange. The chimpanzee experiment helps distinguish two questions. Does the supplier need an immediate return in kind? What keeps the supplier responsive to a request when that return is unavailable? The data answer the first within this task. Kinship, earlier training, avoiding persistent demands and future benefits remain entangled in the second.

## How long did it last?

The [corrected Table 2](https://journals.plos.org/plosone/article?id=10.1371/annotation/80db4649-46c1-40af-851b-f01968eec5d7) lists 17, 9, 16, 17, 21 and 18 active handovers following requests in six donor blocks. Each donor has only 12 opportunities in the first half. The excesses are 5, 0, 4, 5, 9 and 6. Their sum gives the lower bound. Five of six donors must have responded in the later half. The summary cannot establish that responses stayed equally frequent.

| Window per donor | Opportunities across donors | Any transfer | Active after request |
|---|---:|---:|---:|
| Last 12 trials | 72 | 58–72 | 29–69 |
| Last 8 trials | 48 | 34–48 | 9–48 |
| Last 4 trials | 24 | 14–24 | 1–24 |

These are separate feasible ranges given the counts. They allow any ordering within a block. A transfer could include taking the tool without resistance. The response counts use the narrower category where the holder actively gave it after a request. The number of unsuccessful requests is unknown here.

**A conditional reconstruction.** The article reports a signed-rank Z of −1.13 for the difference between halves. There are 192 possible vectors of late transfer counts given the donor totals. Dropping zero differences, averaging tied ranks and using the normal approximation without continuity correction, 30 vectors reproduce the rounded magnitude. I allow either direction because the sign convention is unclear. The possible late totals are 61–63 or 67–69, against 65 for an even split. Across these vectors the late count of responses lies between 31 and 67. Ranking zeros by the Pratt method or applying continuity correction yields no match among the other three settings tested. The 29 floor avoids any choice of test convention.

## Which transfers were active?

The original Table 2 duplicated the first experiment. The [replacement image](https://journals.plos.org/plosone/article/figure/image?download&size=large&id=10.1371/annotation/80db4649-46c1-40af-851b-f01968eec5d7.t002.cn) and Results still differ. The comparison below keeps only the same three families, each with 48 opportunities across both directions per experiment.

| Source | Taken without resistance | Given on request | Given unprompted | Active total |
|---|---:|---:|---:|---:|
| Earlier mismatched trials | 14 | 95 | 13 | 108 |
| Fixed roles, corrected table | 10 | 98 | 22 | 120 |
| Fixed roles, prose percentages | 22 | 98 | 10 | 108 |

The corrected categories reproduce the published Pearson comparison against the earlier distribution (χ² = 2.776, p = .250). The prose percentages imply χ² = 1.964, p = .375. I give the corrected table more weight for this reason. Repeated trials within three families limit what that p-value can tell us about other chimpanzees.

The corrected mother and offspring columns each sum to 65, but their sample standard deviations are 16.8 and 9.6 percentage points, respectively. The text gives the opposite order. The bounds above survive a swap within pairs. Pooling also hides changes of −10, +2 and +11 in responses by family. These are counts per opportunity, with no adjustment for how often partners asked. Fixed testing order and prior experience limit any causal comparison.

[A subsequent experiment](TOOLVIEW.md) separates offering a tool from knowing which one a partner needs.

## Reproduce

Run `sh replay_toolfixed.sh` here with Python 3.11+, curl and Lean 4.36.0. [Replay](replay_toolfixed.sh) fetches and verifies both source files. [Code](toolfixed.py) uses the [earlier extractor](toolrank.py) and a manual transcription of the corrected image. The hash pins the image and does not verify its transcription. [Output](toolfixed.txt) gives the conditional ranges. [Tests](test_toolfixed.py) check capacity, pair relabelling, the Pearson calculation and signed ranks. [Lean](ToolFixed.lean) checks the capacity argument and sum of six lower bounds.
