# I heard the food arrive. Did my rival hear it too?

> **Working reanalysis · open for review.** AI-assisted reconstruction of [Bräuer, Call and Tomasello, Animal Cognition (2008)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2757587/), [Table 1, p. 177](https://pure.mpg.de/rest/items/item_1554376/component/file_2227004/content#page=3). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Hearing%20food%20arrive). Pair-level reach counts and the original control analysis would be particularly helpful.

A noise behind a barrier can tell a chimpanzee where to look for food. When the chimpanzee already sees the food, the noise has another possible use. It could warn that a stronger rival now knows where to look too.

In one experiment the researchers could see the subordinate chimpanzee's first move before the dominant approached a bucket. With a single piece of banana, they recorded almost the same total number of early reaches after quiet and noisy placement. **Those totals are compatible with different reach counts in as few as 8 or as many as 26 of the 27 pairs.** Even random allocation within each animal's totals produces about 16 unequal pairs on average. Differences this common would require very little explanation in terms of individual rivalries.

## Three situations for the same eight animals

Each subordinate faced one to six dominant partners. The researchers retained pairs with clear dominance in which the subordinate still went for food at least sometimes. Each pair had two trials per competitive condition. The subordinate saw the food before entering and got a head start. The dominant could hear noisy baiting but could never see the baiting through the barrier. Scoring a reach required an arm movement before the dominant approached either bucket.

| Situation | Reconstructed events | Individual pattern |
|---|---|---|
| Two pieces, one placed quietly and one noisily | 17 quiet and 12 noisy reaches across the same 54 trials | 5 reached more for quiet, 3 more for noisy |
| One piece, separate trials | 24/54 quiet and 25/54 noisy reaches | 3 more for quiet, 2 tied, 3 more for noisy |
| Alone after competition, food hidden from subject | 33/48 approaches to the correct location after noise | 5 above half, 2 at half, 1 below |

The two-piece scores record reaches. I do not assume every trial produced a choice or that reaches were mutually exclusive. In the one-piece trials subordinates obtained 39% after quiet placement and 35% after noisy placement according to the paper. Reaching more often and eating more often can move in opposite directions. The table cannot tell us whether a particular reach paid off.

Three animals reached more for quiet food in both comparisons. All three scored above half alone and together accounted for 14 of the 27 pairs. This is a retrospective grouping. The two-piece pooled advantage for quiet stays positive on every single-animal deletion. The one-piece difference ranges from four fewer to three more quiet reaches on deletion. A single social group, repeated opponents, session selection and extra feeding trials after losing streaks restrict generalisation.

## What aggregation conceals

The table gives each subordinate's average over partners. I recover the unique integer within 0.01 of each displayed proportion after division by the relevant trial count. The tolerance accommodates both truncated and rounded entries. I then assign each partner 0, 1 or 2 reaches per one-piece condition, preserving each subordinate's two totals.

Three animals had quiet surpluses of 1, 3 and 1. Since no pair can supply more than two, these require at least four pairs with fewer noisy reaches. The opposing surpluses of 1, 1 and 4 require at least four pairs in the other direction. One animal with a single partner had equal totals, ruling out 27 unequal pairs.

The [enumeration](heardfood.txt) attains both endpoints and gives 84 possible combinations of directional counts. Between 4 and 14 pairs could reach less after noise, and between 4 and 15 could reach more. The difference between those two counts ranges from −5 to +5. The extrema cannot all occur together.

For a benchmark, independently shuffle the observed reaches among each animal's trial positions within each condition. A partner with one reach has two possible orders, while zero or two have only one. Counting those orders gives a mean of 16.20 unequal pairs. That benchmark keeps individual variation and removes partner preferences. It does not estimate the true number of unequal pairs or model how the experimental sessions unfolded.

## An unresolved control result

With exact recovered fractions, dropping zero differences, averaging tied absolute ranks and enumerating both tails under independent sign reversals, I reproduce both competitive signed-rank probabilities, 0.539 and 0.563. **I cannot reproduce the reported control probability of 0.031** using the same procedure against one half.

The eight control counts differ from three correct by −1, 0, 3, 2, 2, 0, 1 and 2. Two animals are exactly at chance. The six remaining absolute ranks are 1.5, 1.5, 4, 4, 4 and 6. Only a negative rank sum of 0 or 1.5 is as small as observed. That gives three of 64 sign assignments in one tail and 6/64 = 0.09375 across both. The article reports eight animals in this comparison. Its treatment of ties and zeros needs clarification.

If all 48 trials were independent fair guesses, the two-sided binomial probability would be 0.0133. That assumption discards the repeated observations on each animal. The control still shows more correct approaches than errors. The strength of evidence depends on what is taken to vary independently.

## What the information was worth

The [seesaw model](ROPEWATCH.md) asks when a receiver should act on a rival's movements. Here a third party made the sound. To benefit by avoiding noisy food, a subordinate would have to anticipate how the dominant used it and have something better to do. Waiting, taking the other piece and abandoning the only piece carry different costs. Alone, the animal could simply follow the noise.

The paper found no clear group tendency to avoid food the competitor could hear. That leaves several histories open. The animals could have ignored the rival's hearing, remembered the noise poorly, or found it worthwhile to try anyway. A useful follow-up would cross the rival's actual access to the sound with the value of an alternative food source, recording the rival's first movement and both animals' intake. That would separate what the sound predicts from what it pays to do about it.

Run `sh replay_heardfood.sh` here with curl, uv and elan. It checks the source PDF hash, reruns the [analysis](heardfood.py), compares the report, runs [independent small enumerations](test_heardfood.py) and checks [Lean](HeardFood.lean). Lean verifies the lower bound given the six surpluses and counts the lower-tail patterns given the ranks. The optional argument is an absolute folder containing `sound.pdf`.
