# Did bonobos move toward the person who seized the toy?

> **Working reanalysis · open for review.** AI-assisted reconstruction of [Krupenye and Hare](https://doi.org/10.1016/j.cub.2017.11.061) and comparison with [Lucca and colleagues](https://pubmed.ncbi.nlm.nih.gov/39600132/). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Bonobo%20role%20assignment). Trial order, actor identities by role and the tie allocation schedule would improve the reconstruction.

**Eighteen adult bonobos made ten more approaches to the person who seized a toy after seeing the interaction. A model in which the demonstration changes nothing predicts seven more approaches simply from how the roles were assigned.** The model assumes the two blocks could occur in either order. A separate animation experiment still provides evidence that adults distinguished the social scene from its control.

## The person who got fewer approaches became the hinderer

In [experiment 3, PDF pages 5 and 11](https://evolutionaryanthropology.duke.edu/sites/evolutionaryanthropology.duke.edu/files/file-attachments/Krupenye%20and%20Hare_Bonobos%20prefer%20hinderers_Curr%20Bio_2018.pdf#page=5), each bonobo first had four opportunities to choose between two humans offering apple. Whichever human the animal chose more often became the helper. Ties were assigned with an eye to balancing roles across animals. The helper tried to return a dropped toy to another person. The hinderer snatched it away. The animal then had four choices interleaved with demonstrations. Neither of the two actors delivered the apple in this experiment.

Here is the complete change by starting point from [supplementary Table S3](https://ars.els-cdn.com/content/image/1-s2.0-S0960982217315865-mmc1.pdf#page=4).

| Baseline approaches to future hinderer | Animals | Increased | Unchanged | Decreased | Net extra approaches |
|---|---:|---:|---:|---:|---:|
| 0 | 4 | 4 | 0 | 0 | +5 |
| 1 | 7 | 2 | 4 | 1 | +2 |
| 2 | 7 | 4 | 1 | 2 | +3 |

The aggregate rises from 21 to 31 of 72 choices. The helper still ends up ahead, 41 to 31. Four animals with no room to move down account for half the gain. Eight other animals were excluded for repeated nonchoice, so this is a result among completers.

## Replaying the assignment

Suppose an animal chose the same person once in the first block and three times in the second. The hinderer gains two. Reverse the blocks and the other person becomes the hinderer, again gaining two. For a one-to-zero history, reversing the blocks instead changes a loss into a gain. At two choices each, a fair role draw averages to zero change for that ordering.

For each animal I held the two observed choice counts for a particular actor together and gave each ordering equal weight. Across animals I used independent swaps. I then reassigned roles and combined all outcomes by exact arithmetic. The same side sequence was used in both blocks, so a block swap preserves more of the protocol than mixing individual trials.

| Assumptions under no demonstration effect | Mean gain | Chance of gain ≥10 | Chance of signed rank sum ≥ observed |
|---|---:|---:|---:|
| Keep labels fixed when swapping blocks | 0 | 2.6% | 2.2% |
| Reassign roles and draw ties fairly | 7 | 31.7% | 29.2% |
| Preserve known tied assignments, vary new ties | 7–10 | 28.1–65.6% | 25.4–65.6% |
| Shuffle eight individual trials per animal, reassign roles and draw ties fairly | 9.77 | 56.3% | — |

The first row illustrates the cost of ignoring assignment. The paper reports a two-sided Wilcoxon result of p = 0.032. Our columns are **one-sided** conditional tail areas. For ranks I discard unchanged pairs and average tied ranks. Block swaps preserve all absolute changes. For the third row I keep the observed role whenever the original baseline tied and stays tied. I give every newly tied case either the least or most favourable possible orientation. These are sensitivity bounds under that convention. The actual balancing procedure may link animals. The trial shuffle conditions on each animal's total for one actor and loses within-block order.

These are alternative models of repeated choices. Fatigue, anticipation, learning that neither actor delivers food, and changing interest can break exchangeability. The seven is a conditional expectation using both observed blocks. Subtracting seven from ten would not identify a causal effect. An informative comparison would repeat the same assignment procedure in a group watching a neutral object transfer, or randomly assign the two roles before baseline.

## Was dominance the attraction?

Experiment 2 used the live toy scene with food delivered by the chosen actor and roles counterbalanced across animals. Adults chose the hinderer **68 times in 112 trials**. Experiment 4 used animated figures competing for space. Adults chose the dominant figure 44 times in 72 trials and its counterpart in a control animation 39 times. Five animals increased, one decreased and twelve tied across conditions.

I linked adults by exact subject label in Tables S2 and S4, checking age agreement. Of eleven in both tasks, six chose the toy snatcher more than half the time. Three chose the dominant figure more often than its control. **Two met both criteria.** A simple independence benchmark given these margins is 6 × 3 / 11 = 1.64. This tiny overlap sample gives little leverage on a stable individual taste for dominance. A common response across animals could also leave little individual variation. The two tasks change the actors, the stakes and what counts as success.

## Does the hill task separate humans from bonobos?

In experiment 1 a figure pushed a climber down a hill. In the control it pushed an inanimate object down. The adult result survives the concern about role assignment in experiment 3. Nine adults chose the downward figure more often in the social condition and six tied. None went the other way.

| Sample | Hinderer in social scene | Downward figure in control | Difference |
|---|---:|---:|---:|
| Bonobos aged 9 or older | 42/60 | 27/60 | +25.0 points |
| Bonobos under 9 | 18/36 | 15/36 | +8.3 points |
| Human infants aged 5.5–10.5 months | 153/302 | 117/265 | +6.5 points |

The [ManyBabies replication, PDF pages 7 and 13](https://www.jfkominsky.com/PDFs/ManyBabies4.pdf#page=13) reports the opposite choice labels. I recovered the unique integer counts consistent with its rounded percentages and took complements. The authors found no clear infant preference or condition difference. Of 1,018 tested, 567 were included. Infants were assigned to separate conditions. Bonobos made four choices in each condition. Development, stimulus details and reward procedures differ. The same direction in this table establishes neither a shared trait nor a species difference.

## What might an observer be learning?

A bystander watching someone seize a resource might learn who can control access, whom to monitor, or whose support could matter. Approaching that individual for food, trusting them to return property and choosing them as an ally are different decisions. The experiments measure approach. The social history behind it remains open.

For a coastal crew the person who takes custody of a catch might redistribute it, keep it, or enforce a prior claim. [Who sees the handoff](MISSEDSHARE.md) and [who has a claim without being present](ABSENTSHARE.md) jointly shape what the act tells a witness. A useful primate comparison would follow a witness across opportunities to approach, relinquish an object and recruit support from the same partner, recording how often that partner actually controls food.

## Reproduce

Run `sh replay_bonchoice.sh` here with curl, uv and elan. The [replay](replay_bonchoice.sh) downloads three PDFs into temporary storage. The [analysis](bonchoice.py) and [tests](test_bonchoice.py) verify their hashes and check the exact distributions against direct enumeration. [Output](bonchoice.txt) includes all four adult summaries and additional overlaps. [Lean](BonChoice.lean) proves that the expected gain averaged over both orders with fair ties is nonnegative for each pair and verifies the aggregate seven. Exchangeability and the tie rule are assumptions.
