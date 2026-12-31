# Who gets to watch the pilot?

> **Working note · open for review.** AI-assisted comparison of interviews and approximate figure readings. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Piloting%20and%20learning). [Read the larger historical reconstruction](RETURN.md).

Being allowed on a boat can be an education. A novice can watch the pilot abandon a route that worked the previous day, see the change in the water and notice whose advice the pilot takes. The person who controls the invitation can influence who acquires those judgements.

In a [Fijian interview study, author manuscript pp. 7–10](https://www2.psych.ubc.ca/~henrich/pdfs/Klineetal_TeachingLifeHistoryFiji.pdf#page=7), observation was mentioned for boat piloting in 78.6% of the relevant responses and teaching in 21.4%. These are accounts of learning, not fractions of hours or measured contributions to mastery. The researchers themselves discuss the importance of extended practice.

Two other accounts help put that finding in context. In [American Samoa, p. 4](https://repository.library.noaa.gov/view/noaa/50653/noaa_50653_DS1.pdf#page=4), interviews describe women learning shoreline octopus fishing and clam gathering from grandmothers and other women in their families. A [Fijian advice study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3049092/) found that people identified as good spear fishers were particularly likely to be named as potential sources of fishing advice. That question concerns whom someone would ask. It cannot tell us who allowed a novice on a trip or who first took a child to the reef. The Fijian studies include overlapping communities.

## What counts as an important skill?

The first study counted how often respondents mentioned each skill as important for success. The researchers added boat piloting and traditional medicine because they were demanding specialities. Neither had received a mention in that question. A task may be essential to a group even when few people need to master it.

I read the centres of eight points in Figure 1A, page 11, and joined them by activity to Table 1. In the embedded 842 by 595 image, the vertical scale runs from approximately row 397 at zero to row 160 at one. The [code](pilots.py) records the readings. The average estimated teaching fraction is 42.4%, close to the reported 42.6%. An ordinary least-squares fit gives a slope of 0.00390 per mention and R² of 0.538, close to Table 3. This reuses the published figure and does not replicate the interviews.

| Activities retained | Estimated change in teaching percentage points per ten mentions | R² | Absolute permutation tail |
|---|---:|---:|---:|
| Eight | 3.90 | 0.54 | 1,322 / 40,320 |
| Six spontaneously named | 4.17 | 0.58 | 38 / 720 |
| Omit piloting only | 3.01 | 0.43 | 457 / 5,040 |
| Omit medicine only | 4.95 | 0.71 | 61 / 5,040 |

The positive slope survives excluding both additions. The two additions pull in opposite directions. The permutation column counts assignments of the importance scores whose absolute covariance with the teaching fractions is at least as large as observed. The two zero scores remain labelled. The activities share respondents and differ in how they were selected. Exchangeability is doubtful, so these fractions describe sensitivity to rearrangement. They are separate from the manuscript's regression tests.

Allowing each plotted centre to move one pixel either way gives an eight-activity slope of 3.74–4.06 points per ten mentions. Between 972 and 1,786 permutations could qualify under the conservative bounds in the code. Each comparison bounds the change in the sum and difference of the two covariances by the sum of absolute coefficients. The bounds need not be jointly attainable. They do not address bias in what people remember or count as teaching.

One detail for checking in this manuscript version is the reported standard deviation of 9.3 for importance on page 7. The eight Table 1 counts give a sample standard deviation of 25.62. Dividing by the square root of eight gives 9.06. I cannot identify the intended calculation. The fit above uses the counts directly.

## Who gets a second chance?

Suppose half the crews admit a particular novice. On each trip there is an independent one-in-four chance of encountering a condition worth seeing. Compare seeking access to the same crew each time with drawing afresh from a large pool each time. The fixed crew either admits the novice every time or never does. Everyone has the same expected number of trips across these hypothetical assignments.

Across eight opportunities, the chance of seeing the condition once or more is 45% with the fixed crew and 66% with fresh draws. For seeing it at least twice, the probabilities are 32% and 26%. With eleven opportunities the fresh draws overtake the fixed crew even for two observations. The change comes from the households that would otherwise be permanently excluded. This assumes the second observation is equally useful with any pilot. A continuing teacher who knows what the learner missed could change that ranking.

These probabilities are invented to distinguish access from instruction. No interview here measures ancient admission rules. A family that owns equipment, a grandmother who knows the reef and a visitor with reciprocal rights could all shape the same child's education.

## Reproduce

From this directory with Python 3.11+ and Lean installed, run

~~~sh
set -eu
python3 pilots.py > /tmp/pilots.out
diff -u pilots.txt /tmp/pilots.out
python3 -m unittest test_pilots
lean +leanprover/lean4:v4.36.0 Pilots.lean
~~~

[Output](pilots.txt) · [tests](test_pilots.py) · [Lean](Pilots.lean). Tests enumerate the slope extremes, check permutation bounds on a subset and enumerate trip outcomes through 12 opportunities. Lean checks the ten-to-eleven reversal and variance bracket. The [source PDF](https://www2.psych.ubc.ca/~henrich/pdfs/Klineetal_TeachingLifeHistoryFiji.pdf) used for manual readings has SHA-256 `f83b164240143738a0d425e48708ac7328ff38d68ffd318db3bc252ccf019d26`.
