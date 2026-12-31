# Did a shared style travel farther than the people who made it?

[When could we see both the travellers and the gifts?](HIGHLANDS.md)

> **Working reconstruction · open for review.** AI-assisted comparison of published measurements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=African%20bead%20networks). A dated production sequence between the sampled sites would be especially informative.

**I would reconstruct long chains of relationships with strong local preferences.** A family visiting the coast could take home a shell. Its neighbours could copy a way of wearing it with materials available inland. A visitor might be recognised by a small difference in design even when both communities knew how to make the same object. Under that history, contact and regional distinctiveness can grow together.

## What moved?

Near the period of interest around 100,000 years ago, the [Skhul and Oued Djebbana study](https://pubmed.ncbi.nlm.nih.gov/16794076/) supports deliberate transport of marine shells. The 100–135 thousand year attribution comes from sediment on a Skhul shell. It cannot date the Algerian example. At [Qafzeh](QAFZEH.md), shells reached an inland cave roughly 45–50 km from the ancient shore. A beach visit, a gift from a visiting family and a series of exchanges are all live possibilities.

Younger African ostrich eggshell beads offer a way to ask what a network looks like when people can reproduce an ornament inland. [Strontium evidence from Lesotho](https://sites.lsa.umich.edu/brianstewart/wp-content/uploads/sites/1097/2023/06/Stewart_etal_2020PNAS.pdf) supports long-distance movement of material. It cannot tell us how many hands a bead passed through. [Ancient DNA](https://doi.org/10.1038/s41586-022-04430-9) independently supports deep interactions among African populations. The proposed 80–20 thousand year interval is inferred from younger genomes. Neither result identifies a particular coastal route. Ostrich shell is a different material and these later sites are an analogy for transmission, with no demonstrated descent from the earlier shell traditions.

## One close comparison and a wider difference

[Miller and Wang](https://doi.org/10.1038/s41586-021-04227-2) propose an early stylistic link between eastern and southern Africa followed by disconnection. They explicitly flag the influence of Border Cave and the absence of local manufacture evidence at the three early southern sites. I asked how much of the apparent divergence survives when a cave with many beads carries less weight.

In phase I (50–33 thousand years ago), Border Cave supplies 12 of 14 southern beads. Its average diameter is **6.83 mm**. Enkapune ya Muto supplies 13 of 25 eastern beads and averages **6.93 mm**. The two samples also have similar amounts of shell around the hole. Half the difference between outer and aperture diameters averages 2.18 and 2.11 mm respectively. This is a geometric proxy for a circular centred hole, not a direct measure of thickness or a particular drilling technique.

Yet **all four eastern site means exceed all three southern site means**. The closest pair differs by only 0.096 mm. Individual beads overlap. The same ordering holds among five eastern and four southern sites in phase III (19–11.6 thousand years ago), with a closest gap of 0.493 mm. Four of seven early sites are represented by a single bead. Treating every site as equally informative would give considerable power to those four objects.

| Maximum weight per site | Early east minus south | Later east minus south | Widening |
|---|---:|---:|---:|
| 1, equal sites | 1.70 mm | 2.10 mm | 0.40 mm |
| 3 | 1.12 mm | 2.25 mm | 1.12 mm |
| 5 | 0.90 mm | 2.33 mm | 1.43 mm |
| 17, equal beads | 0.61 mm | 2.35 mm | 1.74 mm |

Each site retains its full mean. Its weight is the smaller of the number of beads and the stated cap. Equal bead weights describe the recovered objects. Equal site weights describe the sampled places. Neither estimates the number of people using a style. **The gap grows under every weighting tried, but how much it grows depends heavily on which question we ask.** Differences use unrounded means.

The most serious limitation is historical. Three eastern sites recur across these phases. **No southern site does.** The intervening 33–19 thousand year phase has just one southern bead. We cannot watch the southern communities in this sample abandon the early design. A change in the places represented could contribute to the apparent break. A genuine disruption of travel remains plausible, especially if other evidence shows that families lost access to intermediate stops.

## Which history fits?

I would give most weight to networks that moved particular goods or practices over long distances while allowing local conventions to persist. The close Border Cave comparison makes that history worth pursuing. The overall ordering also fits independent production under similar practical constraints. A cord must fit through the hole and a bead must survive drilling. Without source or workshop evidence for these specific beads I cannot rank direct visits above transfer through neighbours.

A crucial political distinction is whether an ornament travelled as a finished gift, whether a craft worker travelled, or whether someone taught outsiders. A group could depend on partners for gifts while retaining its own language, alliances and rules for settling disputes. If a productive coast disappeared, its inland partners might retain an obligation to exchange tokens long after changing the material and design. Equally, a network centred on inland water sources could draw marine goods inland. A marine origin for the material alone gives little leverage on where the institution began.

## Checks and reproduction

I used the [archived CSV](https://github.com/alsjmonsoon/Ostrich-egg-shell-bead-data/tree/0367c8dc0ade05b6999da748f701429c4f11d047), retaining 1,516 populated rows and using the supplied phases. All 39 early beads have both diameters. The two-outcome comparison gives Pillai's trace 0.1502, F(2,36) = 3.1803 and p = 0.0535, close to the printed 0.15, 3.2 and 0.052. The small p difference is unresolved. This test assumes independent observations and cannot establish equivalence.

The main table uses all 71 later outer diameters. The separate paired analysis omits three missing apertures. It enumerates all allocations of the site means to regions of the observed sizes and counts absolute differences at least as large as observed. For early outer diameter that is 2 of 35 allocations. Spatially clustered sites need not be exchangeable. These are descriptive comparisons, with several outcomes and no adjustment for multiple searches. The radial measure is derived from the other two. Dates are pooled across wide intervals and no allowance is made for measurement error or several beads belonging to one strand.

With Python 3.11+, curl and Lean 4.36.0, run from this directory

~~~sh
set -eu
python3 beads.py > /tmp/beads.out
diff -u beads.txt /tmp/beads.out
python3 -m unittest test_beads
lean +leanprover/lean4:v4.36.0 Beads.lean
~~~

[Code](beads.py) · [aggregate results](beads.txt) · [tests](test_beads.py) · [Lean](Beads.lean). Lean checks the two regional orderings and closest early gap given the site totals. It makes no claim about the route of transmission.
