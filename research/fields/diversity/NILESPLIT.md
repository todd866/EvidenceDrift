# Did the populations used to trace the exit already differ when people left?

> **Working figure audit and model comparison · open for review.** AI-assisted measurements of published summary points, with an illustrative contact model. The direct masked comparison and underlying rate curves would improve this analysis.

[What does ancient DNA show about continuity in the Nile valley?](NILETIME.md)

**The reported dates cannot all be literal branch dates on one population tree.** A second problem runs in the opposite direction. A recent genetic midpoint can coexist with much older separation if people later moved between populations. Both issues matter when using present-day geography to reconstruct an exit from Africa.

[Pagani and colleagues](https://doi.org/10.1016/j.ajhg.2015.04.019) found a more recent midpoint with a European reference for a masked Egyptian genome than for a masked Wolayta genome. They favoured a northern exit. A [published critique](https://doi.org/10.3389/fgene.2016.00098) asked when the ancestors represented by those African components separated from each other. If they belonged to one undifferentiated population at the exit, a comparison between descendants alone would have little power to locate it.

## What Figure 3 actually supplies

The two masked points of comparison are Egypt1 and Wolayta. Their direct comparison is missing. Here are the approximate ages in thousands of years at which the relative cross-coalescence rate reaches 50%, reading the dots from the embedded figure and rounding to the nearest thousand years.

| Reference | Egypt1 masked | Wolayta masked |
|---|---:|---:|
| Gumuz | 16 | 21 |
| Yoruba (YRI) | 21 | 37 |
| European ancestry (CEU) | 56 | 61 |

The article text gives 55 and 65 for the last row. Both readings give the same order. The difference is about 5,000 years from the chart and 10,000 from the prose. The bars mark where the rate reaches 25% and 75%. Their overlap cannot substitute for a statistical comparison across people.

![The published midpoint ordering and an independent two-population example where three thresholds coincide despite different dates of separation](nilesplit.png)

### Try taking the dates literally

In an isolated branching tree, two groups that each separated recently from a third cannot have separated from one another much earlier. At any date when both already share the third group's ancestral population, they share one another's too.

* The Yoruba–CEU midpoint is about 75 ka. Their two comparisons through Egypt1 are 21 and 56 ka. Closing that 19 ka discrepancy requires shifting at least one midpoint by **9.5 ka** even if we can change every date in the most favourable direction. A tree achieving this bound exists for all nine observed pairs together. Substituting the article's two prose CEU dates gives 10 ka.
* Suppose we require the missing Egypt1–Wolayta branch date to be at least 55 ka. The path through Gumuz forces at least **34 ka** of adjustment because the older of those two dates is just 21 ka. Dropping Gumuz reduces this bound to 18 ka. The answer depends strongly on the reference.
* Even allowing each date to move anywhere between its plotted 25% and 75% endpoints, the path through Gumuz caps the missing branch date near 27 ka. A tree with a zero date for that pair also fits those boxes.

These are stresses on a deliberately restrictive interpretation. **The 27 ka cap is not an estimate of when northeast African populations separated.** The paper itself discusses gradual separation and recent exchange. The threshold boxes have no confidence coverage assigned to them.

## When later contact hides an earlier division

Consider two populations, each with effective size 10,000. In one history they first separate 30 ka ago, in the other 90 ka ago. In both, lineages can move between them from 25 to 10 ka ago, with symmetric migration rate 0.0015 per lineage per generation. Assume 30 years per generation. This is substantial exchange. A single lineage has about a 39% chance of ending those 500 generations on the opposite side.

| Original separation | 25% crossing | 50% crossing | 75% crossing | Relative rate at 55 ka |
|---|---:|---:|---:|---:|
| 30 ka | 12.56 ka | 15.50 ka | 19.75 ka | 1.00 |
| 90 ka | 12.56 ka | 15.50 ka | 19.75 ka | 0.90 |

The three crossings agree because all occur during the identical recent contact period. At 55 ka the histories differ. One has a common population and the other still has separate populations. At a lower migration rate of 0.0006 the 50% crossings still coincide but the 75% crossings distinguish the histories. With no contact all three thresholds identify the original separation in this ideal model.

This example addresses the interpretation of a possible direct comparison. It does not fit the nine observed curves, infer migration rates or show that the two histories would be indistinguishable from whole genomes. The calculation uses expected coalescence hazards before any estimation or smoothing by [MSMC](https://doi.org/10.1038/ng.3015).

## What this changes for the route question

Our [founder and return simulations](NILEFLOW.md) assigned the northeast branches a separation before the exit. That supplied a geographic contrast by design. The empirical comparison needs evidence that ancestry associated with different places persisted long enough to make such labels informative. Even establishing ancient differentiation would leave open where those populations lived. Both a northern route and a southern route followed by [later redistribution](OOAHUB.md) have to account for the older portions of the curves and the different patterns of rare and common matches.

## Reproduce

Run `sh replay_nilesplit.sh` here with curl, uv and elan. The [code](nilesplit.py) checks the public PDF hash, measures the dot and endpoint rows and calculates the largest tree distances permitted by the upper bounds. For each pair it takes the smallest maximum edge over connecting paths and checks every lower bound. The [Lean proof](NileSplit.lean) certifies the two lower bounds from the rounded inputs. The [tests](test_nilesplit.py) check feasible trees, pixel thresholds and an independent integration of the contact equations. See the [full output](nilesplit.txt).

For two surviving lineages we track whether both occupy the same population. During contact they switch between same and different states at rate twice the migration rate. In the same state they can also coalesce at rate 1/(2N). Conditional on survival, the probability of being together times that coalescence rate gives the instantaneous hazard. We divide the hazard for a sample starting apart by the hazard for one starting together. Symmetry gives identical within-population hazards. At the ancestral merger the ratio becomes one.
