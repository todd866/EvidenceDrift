# When did the shore and the interior exchange people?

> **Working simulation · open for review.** AI-assisted exercise with invented parameters. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Timing%20of%20coastal%20exchange). All percentages below describe model populations. No human variants are assigned to these traits.

Imagine a productive shore where families teach underwater work, organise public contests and bring partners into their communities from the interior. Most traces of life at the landing later disappear. The order in which those activities intensified can determine what we recover inland, even if a perfect census at the end would give the same overall frequencies.

Consider two hypothetical inherited variants. P helps someone withstand an impact. W helps someone work in water. In the first experiment they can occur together without penalty. This relaxes the assumption in the [role comparison](ROLES.md) that the same change brings both protection and an aquatic cost. The [hip measurements](DIVERHIP.md) and [contest archive](REMATCH.md) give reasons to separate tasks, exposure and outcomes. They supply none of the coefficients below.

## Same endpoint, different surviving histories

Each phase lasts 100 generations. W marks a period favouring water work on shore, P one favouring protection there, and E a period of much greater exchange with the interior. Every history ends with the same 20 generations of neutral mixing. Both variants start at 50% in both places. The shore holds 60% of people. For the last column a shore copy is one twentieth as likely as an inland copy to enter the record.

| Earlier to later | P overall | W overall | W on shore | W inland | W in surviving sample |
|---|---:|---:|---:|---:|---:|
| Water, contests, exchange | 74.70% | 56.66% | 56.66% | 56.66% | 56.66% |
| Exchange, water, contests | 74.70% | 56.66% | 65.36% | 43.61% | 45.13% |
| Contests, exchange, water | 74.17% | 56.90% | 67.50% | 41.00% | 42.85% |

**Early exchange moves very little because the groups are still alike. Late exchange spreads differences accumulated during work and contests.** Neutral mixing preserves the overall frequency of each variant. This explains the exact equality of the first two population endpoints. Their joint distributions still differ. The final row puts exchange between periods of selection, when it can also change the next response to selection.

A possible archaeological reading of the second row would be a decline in W relative to the known initial state. The whole population actually gained it. In the third row that reversal disappears when shore recovery rises past 34.29% of inland recovery. This is the solution of 0.6 × recovery × (shore W − 0.5) = 0.4 × (0.5 − inland W). The calculation concerns expected sampling alone, before any small-sample noise.

## How long does a collection represent?

Give each generation equal weight in the first history. The last 20 generations yield 56.66% W in the surviving sample. The last 100 yield 56.36%. All 320 together yield 49.74%, even though the population average across those generations is 57.83%. In the order contests, water, exchange, the corresponding full-period comparison is 47.93% recovered versus 51.41% overall. Pooling dates can erase a late change even after geographic differences have largely disappeared. A [comparison of dated places](../diversity/MOUNDCOUNTS.md) illustrates why the sampling units themselves deserve attention.

The reversal also has limits. Repeat each sequence twelve times and then add the common ending, for 3,620 generations. With the same persistent advantages W finishes at 86.03–89.52% overall and above 82% in every biased endpoint sample. P approaches fixation. One cannot project a short-lived sampling reversal indefinitely under those assumptions. Sustaining diversity over that horizon would require examining changing advantages, costs, population movement or other processes.

## Can two traits look opposed without a direct trade-off?

Measure association by D, the frequency of copies carrying both variants on the same chromosome minus the product of their individual frequencies. In the third history D is −0.003668 overall. Of that, −0.003522 comes from pooling two places with different frequencies. The rest comes from within them. In the second history D is positive (+0.004428). The direct effects are identical across these histories and the loci recombine freely. A pooled negative association alone is weak evidence that a protective feature hinders swimming.

Imposing a direct cost on P during water work strengthens the negative association in the third history to −0.018962. In that case P ends at 44.18% on shore and 72.81% inland. The model admits a trade-off, while showing how geography can mimic its direction. These variants abstract away development, plasticity and many genes. Nothing here identifies brow projection with P or skeletal lightness with W.

## Model and checks

Each population starts with four equally frequent chromosome types 00, 01, 10 and 11. Random mating and multiplicative reproductive contributions across copies allow selection by weighting type ij by exp(i s + j t) and normalising. These are per-copy log contributions, with all other sources of reproductive success held equal.

| Phase | Shore s, t | Inland s, t | Fraction drawn from shared pool |
|---|---|---|---:|
| W | 0, +0.012 | +0.004, −0.003 | 0.002 |
| P | +0.013, −0.003 | +0.004, −0.003 | 0.002 |
| E | 0, 0 | 0, 0 | 0.08 |
| Common ending | 0, 0 | 0, 0 | 0.01 |

After selection subtract rD from 00 and 11 and add it to 01 and 10. Then each population draws the indicated fraction from a shared pool weighted 60:40 by habitat, with the rest local. Group sizes are fixed. The main calculation uses r = 0.5. The cost scenario sets shore s to −0.013 during W. The [full results](tideorder.txt) vary recombination, mixing, phase length and cost. At the main exchange rates and 100-generation phases, three of six orders reverse the apparent direction of W at each of r = 0, 0.01 and 0.5. These counts describe the chosen schedules. They provide no historical probabilities.

The phases stand in for changes in access, work and rewards. The model does not explain why institutions change or infer actual migration from trade. An informative comparison would pair early and late inland samples with evidence of changing mobility, then vary the date span and assumed shore recovery together. Similar end dates alone leave the order of earlier events unresolved.

Run `sh replay_tideorder.sh` with Python 3 and elan. The [replay](replay_tideorder.sh) checks [output](tideorder.txt) from the [simulation](tideorder.py), [tests](test_tideorder.py) recombination, isolation, mixture and recovery identities and runs [Lean](TideOrder.lean). Lean checks neutral conservation and the recovery crossing given numerical bounds on the two frequencies. The long trajectories are floating-point calculations.
