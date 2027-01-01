# A diver and her two mothers

> **Working simulation · open for review.** AI-assisted comparison of synthetic households. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Diving%20through%20marriage). No participant records or measured genetic effects enter the model.

Suppose a village register shows that 96.4% of divers had mothers who also dived. Could every one of those women have entered the occupation through her husband's family?

**Yes, if people usually marry someone whose mother did the same work as their own.** The [Jeju Haenyeo Association](https://www.jejuhaenyeos.com/en/story) describes mothers and mothers-in-law teaching women to dive. The [regional counts](DIVERCOAST.md) leave those ties unobserved. Here I use two imaginary villages to ask what even a complete mother–daughter register could miss. Teaching, formal access and participation are distinct in real life. The model combines them into one decision about who dives.

## The same register can hide different histories

In both villages, one woman in ten dives. People form couples before women take up work. In 96% of pairings, the partners come from homes where their mothers had the same occupation (diving or other). For the remaining 4%, partners are drawn across the village and may still match. Within each pool pairing is random.

* **Through marriage**, each woman follows her mother-in-law's occupation.
* **Through mother or village**, 96% follow their own mothers. The remainder draw an occupation from the village proportions independently of their partners.

Both rules give daughters of divers a 96.4% chance of diving and other daughters a 0.4% chance. They give exactly the same joint proportions for mothers and daughters at the point of recruitment. Yet among divers, **100% versus 92.944%** have a mother-in-law who dived. A family that takes on an apprentice by marriage can pass expertise to someone who shares no recent ancestry with her teacher. The teacher's son still contributes half of each child's autosomal inheritance.

Consider a hypothetical variant initially at 2% that increases a diving woman's expected contribution to the next generation by 5% per copy within her occupation. It has no direct effect on men or other women. Hold the share of births from divers at 10%. The same mother–daughter pattern now accompanies different village allele frequencies.

| Generations | Through marriage | Through mother or village |
|---:|---:|---:|
| 200 | 5.84% | 3.96% |
| 616 | 28.57% | 14.60% |
| 3,700 | 97.20% | 98.88% |

For the first rule every child of a diver has a father raised by a diver. The second rule lets more fathers raised elsewhere enter those households. This changes how strongly the variant concentrates in families where selection operates and how rapidly it moves out. At 616 generations, children of divers carry the variant at 55.51% versus 20.44%. Among children of other women the figures are 25.58% versus 13.95%.

**The direction can reverse.** Reduce the village partner draw from 4% to 1% and match the second village's occupation draw to that 1%. After 616 generations the totals are 24.65% through marriage and 30.76% through mother or village. In this case the first village has a higher frequency among children of divers (85.19% versus 64.87%) and a lower one in the much larger remainder (17.92% versus 26.98%). At zero mixing both family rules coincide. With completely random pairing the baseline totals differ by less than 0.001 percentage points.

The 4% example was selected after scanning the grid. It gives the largest absolute gap at the stated baseline after 616 generations. Reducing the advantage to 0.5% brings the largest gap across partner draws below 0.083 percentage points at that horizon. These are sensitivity results. The 3,700-generation exercise stretches the rules across roughly 100,000 years at 27 years per generation. There is no evidence here of any one institution persisting that long.

## What to ask about a household

The useful cases are couples whose mothers did different work. In the baseline only 2 × .1 × .9 × .04 = **0.72%** of couples qualify. If only the husband's mother dived, the first rule gives the wife a 100% chance of diving and the second gives 0.4%. A survey could ask both how she learned and who granted access to the grounds. A record of village endogamy alone would miss occupational matching.

More generally let r be the probability of choosing the same maternal occupation by rule. Let a and b be the probabilities of following the woman's mother and her partner's mother respectively, with village recruitment taking the rest. Let X be the difference in diving rates between women whose mothers dived and those whose mothers did other work. Define Y analogously using mothers-in-law. Under these assumptions,

    X = a + r b             Y = r a + b
    X − r Y = (1 − r²) a   Y − r X = (1 − r²) b

At r = 1 even both contrasts together identify only the sum. Near that limit, small recording errors can strongly affect estimates. Shared residence, economic shocks or training before marriage could invalidate the equations. The [Lean file](DiverLinks.lean) checks the scaled algebra and the coincidence at perfect matching. It cannot verify the behavioural assumptions.

## Reproduce

The [model](diverlinks.py) starts both sexes in Hardy–Weinberg proportions in each maternal occupation. It forms pairs by both mothers' occupations, assigns the wife's role, weights each pair by 1 + sK for diving wives with K copies and by one otherwise, then normalises births separately within each role. One gamete comes from each parent. Each child's new household category is the mother's current work. Unlike [DIVERKIN](DIVERKIN.md), this version limits direct selection to women and assigns work after pairing. It omits migration, drift, fertility differences between occupations and feedback from skill to partner choice. No particular variant, skeletal trait or ancient community is inferred.

Run `sh research/fields/face/replay_diverlinks.sh` from the public root. [Replay](replay_diverlinks.sh) pins Python 3.13, NumPy 2.4.3 and Lean 4.36.0. [Tests](test_diverlinks.py) independently enumerate parental genotypes for one step, check matching across the grid, neutrality, isolation and the reversal. [Output](diverlinks.txt) includes extrema over 101 partner draws from 0 to 1 in steps of .01 for three workforce shares, four effects and four horizons.
