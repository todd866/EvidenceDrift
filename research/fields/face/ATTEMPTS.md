# What does a successful takedown tell us about the face?

> **Working reanalysis · open for review.** AI-assisted calculations from a public sports archive. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Takedown%20denominators). Clarification of the sample counts and the source of the recorded percentages would be especially useful.

One fighter tries a takedown once and succeeds. Another tries ten times and succeeds twice. Give each fighter's performance in that bout the same weight and their average success rate is 60%. Pick an attempt at random and success falls to 3 in 11. Which question makes sense depends on whether we care about a public performance or a repeated physical task.

**The published association between a photographic facial ratio and grappling accuracy reproduces. It survives dropping bouts where the selected fighter never tried. It gets smaller when both fighters count and every attempt has equal weight.** This matters for theories of contests as public displays. A style that works on a particular occasion and a repeated ability to complete a manoeuvre could earn different rewards.

## What was recorded?

[Caton, Hannan and Dixson (2022), Study 3](https://doi.org/10.1002/ab.22027) randomly designated one fighter in each bout as focal. The paper describes 1,367 bouts with all four facial measures on both sides. I find 1,365 such rows in the [4,566-row archive](https://osf.io/download/rzmjc/), 836 with a focal takedown percentage and 683 with both sides' controls and outcomes. The two-row difference remains unresolved. The 683 include 368 distinct fighter labels.

In the 683 focal records, 236 with no attempts and 130 with attempts but no successes all score zero. Four focal percentages differ from landed divided by attempted by more than one percentage point, as do five opponent percentages. I retained the supplied standardised outcome for replication and used the counts for alternative definitions.

I reconstructed the manual eyebrow models from the [R script, lines 556–595](https://osf.io/download/362bk/) with Gaussian maximum likelihood and separate random intercepts for focal fighter and opponent. The reduced model gives a standardised coefficient of 0.128 (model standard error 0.040), matching the reported 0.13. The full model gives 0.135 (0.041). Keeping the full controls and recalculating the fraction from counts gives 4.38 percentage points per archived standard deviation of the facial ratio. Among the 447 focal records with an attempt the estimate is 4.20 points (1.69). Selecting those who tried can itself change the mix of opponents and tactics.

## Put both sides on the same footing

For this comparison I used linear regression throughout, with each fighter's facial ratio, reach, weight, age, height, status, debut date, leg reach and total fight count. The table uses the manual eyebrow landmark. The last column gives approximate standard errors for the pooled slopes, allowing observations involving either of the same fighters to covary.

| Outcome | Focal | Opponent as focal | Both | Both, SE |
|---|---:|---:|---:|---:|
| Any attempt, percentage points | 2.87 | 1.30 | 2.16 | 1.52 |
| Attempts per bout | 0.13 | 0.19 | 0.16 | 0.16 |
| Attempts when at least one | 0.00 | 0.15 | 0.07 | 0.16 |
| Accuracy, no attempt scored zero, points | 4.39 | 1.43 | 2.82 | 0.76 |
| Accuracy among those trying, equal weight per performance, points | 4.19 | 1.66 | 2.78 | 0.83 |
| Accuracy, equal weight per attempt, points | 0.90 | 1.10 | 1.10 | 0.66 |

Of 1,366 fighter performances, 910 included attempts and 300 bouts had attempts on both sides. Weighting by the 4,046 attempts gives an approximate 95% interval of −0.19 to +2.39 points. This weights high-volume performances more heavily. Repeated attempts can be tactical responses to earlier failures, and bout lengths vary. The comparison cannot isolate intrinsic skill. It leaves room for an association with how selectively fighters try.

The other three facial measures give pooled per-attempt estimates from 0.76 to 1.00 points, each with a standard error of at least 0.86. These measures share people and photographs. They are dependent checks.

## How much did the random choice matter?

I held the 683 bouts fixed and randomly picked one side per bout 5,000 times, refitting the full linear regressions using the count ratio with zeros for no attempts. All four slopes were positive in 3,616 assignments. Only 15 reached or exceeded the archived assignment's slopes on all four measures simultaneously. For the manual eyebrow measure alone the middle 95% of assignments ranged from 1.05 to 4.58 points. The archived side gave 4.39.

These are exploratory sensitivity summaries conditional on these bouts. They give neither a sampling interval for the population nor evidence of deliberate selection. The same people can appear in many bouts. For the table, I sum regression contributions by fighter across roles, then subtract the repeated contribution from each unordered pair when estimating variance. This assumes unrelated bouts with no fighter in common are independent. Shared trainers and selection into the competition could violate that assumption.

## Relevance to early contests

A community could value a well-timed display, repeated success or willingness to enter. The same participants can look different under each rule. These results concern takedowns in a modern professional sport. They measure neither skeletal projection nor the [ability to withstand a blow](GRAPPLING.md), and they cannot tell us which performances earned status or descendants in earlier communities.

Consider two families returning each season to the same productive shore. In one history, relatives guarantee a landing and a place to wait out the tide. Young people can compete in public bouts without putting the family's access at stake. In another, a change of host leaves the landing contested. The same families might avoid public fights, travel in larger parties and face more danger on arrival. Counting witnessed contests could put the two histories in the wrong order for exposure to injury.

Parts of this reconstruction have independent support. [Tidal travel simulations](../ecology/TIDEWALK.md) show how much a stopping place could matter. [Historical fisheries](../ecology/SUCCESSION.md) show that the rules for inheriting a house and a fishing place can differ. The link between those rights and fighting is conjectural. Even if public bouts became rarer, the direction of change in head injuries would depend on what happened away from the audience.

## Reproduce

Run `sh replay_attempts.sh` here with curl, uv and Lean via elan. The [script](replay_attempts.sh) downloads and hash-checks the archive. [Analysis](attempts.py) · [full estimates](attempts.txt) · [tests](test_attempts.py). [Lean](Attempts.lean) checks the squared-error identity behind attempt weighting after clearing denominators. Tests compare against explicitly expanded attempts and check overlapping pairs and a simple likelihood case. This reproduces the specified intercept models, without repeating model selection or fitting the separate random-slope extensions.

Credit to Caton, Hannan and Dixson, [OSF scde7](https://osf.io/scde7/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New aggregate analysis. Fighter labels are used internally to group repeated observations. No individual records or photographs are included.
