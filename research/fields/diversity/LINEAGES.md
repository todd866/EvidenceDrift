# Which way did families move when the shore moved?

[Which way did the families go?](HOUSEHOLDS.md)

[How much can distant references recover at Oakhurst?](WITNESSES.md)

> **Working reconstruction · open for review.** AI-assisted demographic thought experiment. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cape%20lineage%20direction). All genetic quantities below are simulated or calculated from invented histories. No ancient population was fitted.

Imagine three generations of settlements, each lasting many human generations. At first the busiest place is a river mouth. Later the mouth moves and a spring inland attracts more families. Their children still learn from relatives who work near the water. In the last period a productive new landing draws families back.

A genetic history could carry evidence of all three movements. The leadership of the crews could have remained in the same families throughout. **Where people had children, where they learned a craft and who could admit them to a landing are distinct questions.** Here I ask how far the first can be answered if the earliest shore has disappeared.

My working preference is for [connected places whose relative importance changed](../ecology/CORRIDORS.md). A coast that repeatedly supplied people to the interior deserves a serious comparison with its reverse. I would hesitate to decide between them from which side has more genetic diversity. Even the shortest version of this history can defeat that comparison.

## Two histories with the same three averages

Call the populations coast and inland. For illustration, let them exchange ancestry for 400 generations, about 105,000 to 95,000 years ago at 25 years per generation. At the older boundary all remaining lineages enter a common ancestral population. A local genealogy is the family tree of copies of one position in DNA. Two copies meet when they trace back to the same ancestral copy.

In history A, an inland lineage traced backward enters the coast at rate 0.004 per generation. A coastal lineage enters the interior at 0.001. The larger backward rate corresponds to a larger contribution from coastal ancestors to inland descendants. History B interchanges the rates and the effective sizes. These rates are per lineage. Counts of moving households, births minus deaths and net migration would require more information.

| Model expectation at the younger date | A | B |
|---|---:|---:|
| Effective size, coast | 3,414.13 | 2,000 |
| Effective size, inland | 2,000 | 3,414.13 |
| Mean generations to a shared ancestor, two coastal copies | 19,460.86 | 19,460.86 |
| Two inland copies | 19,460.86 | 19,460.86 |
| One from each | 19,841.30 | 19,841.30 |
| Chance that a younger inland copy traces to the coast 200 generations earlier | 50.57% | 12.64% |

I deliberately tuned one effective size until the two within-region means agreed. Swapping the regions then leaves all three means unchanged. The effect survives rounding the tuned size to 3,414 within 0.024 generations. It depends on allowing drift to differ. Fix both sizes at 2,000 and the within-region means differ by 424 generations. Across 36 combinations of exchange rates, durations and ancestral waiting times the code finds a matching size separately in each. This demonstrates ambiguity in these summaries. It gives no frequency for such histories in nature.

**More of the genealogy can distinguish the histories.** In A the chance of meeting within the first 100 generations back is 1.34% for a coastal pair and 1.78% for an inland pair. In B these switch. Independent simulations of 500,000 pairs on each side gave 6,569 and 8,892 early meetings in A. The simulation observes exact trees. Real sequence data have linked sites, uncertainty in tree ages and much less direct information. See [work on structure and coalescence](https://peercommunityjournal.org/articles/10.24072/pcjournal.285/) and the [earlier audit of fitted African demographic histories](ROUTES.md).

## What if the oldest coastal sample is missing?

Suppose a single old inland population is available as a reference at 100,000 years ago. Both regions are sampled at 97,500 and 95,000 years ago. All dates are hypothetical. For each of the four younger sets, measure the expected total length of the two branches connecting a younger copy to an old inland copy through their common ancestor. Under a common mutation clock this determines the expected number of differences accumulated along those branches.

| Expected path to the same old inland reference in A | Coastal sample | Inland sample |
|---|---:|---:|
| Middle date | 40,037.56 | 39,585.45 |
| Younger date | 40,101.98 | 39,827.76 |

The two middle values are 452.11 generations apart. First subtract the 100 generations of travel back to the middle date from each younger path. The younger inland value then lies 142.31 generations above the middle inland value. Dividing by 452.11 gives **31.48%**. The younger coastal value lies 35.58 generations below the middle coastal value, giving **7.87%** in the other direction.

This works because a younger lineage must be somewhere at the middle date. If only two possibilities exist, and lineages in each place are exchangeable at that date, the remaining expected path is a weighted average of the two middle values. The difference between those values provides the scale. An old coastal reference is unnecessary for this calculation. A coastal sample at the middle date is essential here. A missing reference throughout the interval is a different problem.

The two numbers give the probabilities of being on the other side at the middle date. Multiple crossings can occur in between. Taking the first probability divided by their sum gives 0.80. This is a relative measure of direction. It does **not** mean that 80% of inland ancestry came from the coast.

## Why keep the dates separate?

I changed the younger 100 generations while keeping the older interval fixed. I compared the calculation above with a shortcut that assumes exchange proceeded at the same rates throughout both intervals.

| Younger interval | Actual relative direction | Constant-rate shortcut | Separate dates |
|---|---:|---:|---:|
| Same exchange | 0.80 | 0.80 | 0.80 |
| Rates exchanged | 0.20 | No positive rate fit | 0.20 |
| Equal rates | 0.50 | 1.90, impossible | 0.50 |
| Both rates halved | 0.80 | No positive rate fit | 0.80 |
| Both rates doubled | 0.80 | **0.15** | **0.80** |

The last row worries me most. The shortcut gives a plausible value favouring movement in the opposite direction. A change in the frequency of visits during a crisis could look like a reversal in which community supplied ancestry.

The shortcut additionally uses the mean waiting time W within the old inland reference. At each lag t, take the inland path minus t minus 2W, divided by the coastal path minus the inland path. Under constant rates p and q, this ratio R(t) equals a × (exp((p+q)t) − 1), with a = p/(p+q). It follows that a = R(t)² / (R(2t) − 2R(t)). This is a deliberately constrained comparator. I am not attributing it to a published study.

## The third community that changes the answer

Now put an unsampled group at an estuary or another inland river. Give it a mean path to the old reference exactly halfway between the middle coastal and inland values. Keep the coastal observations fixed. For the younger inland sample, replace 31.48% from the middle coast with **62.96% from this third group and zero directly from the middle coast**. The rest comes from the middle interior. The predicted younger inland path remains 39,827.76 generations.

All four displayed paths agree. The direct cross-region contribution that looked larger has disappeared. This construction matches a particular set of expectations, not every feature of whole genomes. A second old reference that places the third community away from the same midpoint could expose the substitution. Another reference giving the same mixture would add little. [Ancestry ratio methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3522152/) likewise require an appropriate historical model. The calculation here uses expected branch lengths with dated samples.

Two practical limits apply even with two groups.

* Overestimating the elapsed interval by 25 generations lowers 0.80 to 0.66. Underestimating by 25 raises it to 0.94. A constant clock and dates on the same scale are important.
* Mixing 10% of the other region into both sample labels at both younger dates raises 0.80 to 0.875. At 25% the answer is 1.10, outside the possible range. Misclassified residence can amplify a result. The model assumes equal mixing within each labelled sample.

## What history would I look for?

The most useful surviving material could come from **several inland catchments and two later sets of coastal and inland burials**, even if the oldest landing is lost. For each reference I would compare the predicted mixture across time and ask whether one set of proportions works throughout. I would also check whether the relationships persist when the relevant habitat is assigned from the contemporary coastline instead of the modern map. The [Cape burial comparison](../ecology/ESTATES.md) shows why even nearby dated isotope measurements cannot supply missing kinship information.

A group can draw ancestry from the coast yet retain inland hunting skills, resist a coastal leader and send children elsewhere to learn. A later surge of inland ancestry near the shore could reflect displaced families, marriage ties or a landing attractive enough to draw new workers. Each would give a different history of childhood diet, conflict and bodily demands. Neither ancestry flow nor facial form alone resolves those differences. The geographic direction of a demographic source remains open.

## Reproduce

Run `sh replay_lineages.sh` here with uv and Lean via elan. The [code](lineages.py) follows pairs in states coast–coast, mixed and inland–inland. Each lineage changes region independently. Pairs in the same region merge at rate 1/(2N) for effective size N. The ancestral mean wait is 20,000 generations. A matrix exponential integrates survival up to the older boundary and adds the expected remaining wait. The simulation separately draws competing exponential clocks for the first 100 generations. An additional diagnostic in the [output](lineages.txt) uses independent, perfectly dated binary tree outcomes to ask when the expected difference equals two standard errors. It cannot determine a genome sample size.

[Tests](test_lineages.py) check numerical integration, the no-migration limit, reflection in 36 scenarios, the shortcut, recovery with either ordering of reference distances and failure at a zero contrast. [Lean](Lineages.lean) checks integer polynomial identities for the mixture, a third group at the midpoint, label swaps and the constant-rate shortcut, plus bounds on the rounded reversal. The [runner](replay_lineages.sh) verifies the output. The genetic histories and the sampling dates are scenarios throughout.
