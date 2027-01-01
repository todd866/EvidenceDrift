# When should separate crews compare their work?

> **Working analysis · open for review.** AI-assisted recount of published group outcomes and a new timing model. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Timing%20of%20contact). The participants were university students playing a computer game.

A coastal community might need several crews to develop different methods and a way to bring them together before a voyage. What would count as evidence that the arrangement worked? A useful distinction is whether the community ever produced both advances and whether it could combine them once they existed.

**In a human experiment, seven of twelve groups with delayed contact reached both advances. All seven combined them. No fully connected group reached both, so the experiment leaves their ability to combine two available advances unmeasured.**

## The experimental record

[Derex and Boyd, Results and Figure 2](https://maximederex.github.io/assets/pdf/derex2016.pdf#page=2) report 144 participants in groups of six. In one condition each player could observe the other five after each trial. In the other, three pairs worked separately for 36 trials, followed by scheduled visits over the remaining 36. Participants earned individual rewards. The outcomes below count groups at the end of 72 trials. A and B label two lines of development, each with a third stage required for the final combination.

| Information access | Neither third stage | A alone | B alone | Both | Final combination |
|---|---:|---:|---:|---:|---:|
| Immediate | 2 | 6 | 4 | 0 | 0 |
| Delayed visits | 0 | 4 | 1 | 7 | 7 |

The final column is a subset of the preceding column. The difference in reaching *anything* at stage three is modest, 10 versus 12 groups. The larger contrast is in reaching *both*. Two-sided Fisher comparisons give P = 0.478 and 0.00458 respectively, treating groups as independent. These are exploratory checks. Groups could share a recruitment session and the available totals cannot account for this.

The seven overlaps are the **minimum possible** given that eleven delayed groups reached A and eight reached B. The two margins alone force at least seven overlaps in twelve groups. The seven combinations are therefore especially interesting as evidence of successful integration in those groups. With only seven opportunities, a two-sided exact 95% interval for the conditional success probability still stretches from 59% to 100%. For the immediate condition, zero of twelve reaching both gives an upper endpoint of 26.5% for *reaching both*. It supplies no estimate of conditional integration.

The authors describe three unsuccessful groups whose pairs pursued the same line and two that initially differed but converged after contact. I found no trial-by-trial participant file in the article or the [author's publication listing](https://maximederex.github.io/publications/). Those descriptions and a plotted example cannot recover the distribution of discovery times.

## Can the later model account for the difference?

I gave the [reconstructed search model](CROSSSEARCH.md) six choices per trial for 72 trials. For the first d trials three independent pairs share discoveries internally. Then the entire group pools its repertoire and shares every subsequent discovery. Choices within a trial are simultaneous. The real experiment allowed visits, observation and deliberate copying. Pooling is an idealisation. The task in the [later simulation](https://pmc.ncbi.nlm.nih.gov/articles/PMC7048420/) also differs from the [human game](https://doi.org/10.1073/pnas.1518798113), which scored repeated items and let players inspect previous results.

| How three items are selected | Combined by trial 72 with immediate pooling | With pooling after trial 36 |
|---|---:|---:|
| Independent draws, duplicates waste a turn | 0.03–0.07% | 1.20–2.51% |
| One player selects two distinct items, partner may duplicate | 0.05–0.10% | 3.10–6.08% |
| Sequential draws without replacement | 0.11–0.20% | 16.72–26.77% |
| Redraw the entire triple until distinct | 0.57–0.94% | 20.50–31.15% |

Each range covers all 36 assignments of initial item weights in the reconstruction. Delayed pooling helps throughout this table. The first rule, which tracked the archived simulation's early progress most closely, gives a particularly poor account of the human point estimate of 58.3%. These are different tasks and schedules. The comparison shows how much the quantitative prediction depends on the assumptions.

## The timing depends on how people search

I evaluated every integer delay from zero to 72. Under independent draws, waiting until trial 68 to pool maximised the chance of finishing across all assignments. The model makes it easy to combine two mature techniques, so only a few trials of shared work are needed. At delay 72 the separate pairs can collectively have both advances but there is no shared trial left to combine them.

I then kept the probability of a wasted turn fixed at each state and let valid attempts explore uniformly. With 10% exploration the peak was at trial 67. With 100% exploration it moved to trial 10, and waiting until trial 36 **reduced** completion from 5.83% to 4.89%. The experiment tested two schedules. It cannot establish an optimal meeting date.

An even simpler comparison clarifies why the skills of small crews matter. Suppose each pair succeeds independently with probability r and completes just one line, equally likely to be A or B. With perfect pooling, the chance of having both is 1 − 2(1 − r/2)³ + (1 − r)³. At r = 0.5 it is 28.1%. At r = 0.9 it is 66.8%. Biasing successful pairs nine to one toward the same line drops the latter to 24.1%. This calculation assumes no extra difficulty combining the results.

For a coastal history I would ask what sustained capable crews between meetings, how access to different materials shaped what each tried and how long joint testing took. Seasonal gatherings, craft privileges and the [ability to return to a teacher](CAMPS.md) could all matter. The experiment leaves open whether the same incentives held in an economy where failure could cost a crew its boat.

## Reproduce

Run `sh research/fields/ecology/replay_pairwindow.sh` with uv and Lean via elan. The [runner](replay_pairwindow.sh) uses [code](pairwindow.py) with manually transcribed published counts, the [earlier transition model](crosssearch.py) and no individual records. It computes the distribution of the highest shared stage on each line by raising the pair's joint cumulative probabilities to the third power, then advances the pooled states. The [report](pairwindow.txt) gives probabilities as fractions. [Tests](test_pairwindow.py) independently enumerate all three-pair state combinations and check the endpoints and group counts. [Lean](PairWindow.lean) checks the overlap bound and the equal-choice count.
