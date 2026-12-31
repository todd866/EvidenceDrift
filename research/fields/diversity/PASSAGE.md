# Does a second settlement still help when crossings cost lives?

> **Working note · open for review.** AI-assisted simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Costly%20passage). Costs and access rules are scenarios. There are no estimated ancient voyage mortality rates here.

**When crossings were free of mortality, regular movement helped. When one traveller in ten died, regular movement made regional decline more common than isolation.** Sending people specifically to a depleted settlement kept regional risk low across all three assumed costs.

Each row covers 1,200 simulated histories of two settlements over 2,792 years. A regional warning means the combined population fell below 25 females at least once. Both sites ending empty is a stricter outcome.

| Movement | Loss per traveller | Regional warnings | Both empty at end | Departures per 1,000 female-years |
|---|---:|---:|---:|---:|
| Closed | — | 68 | 34 | 0 |
| Regular | 0% | 15 | 7 | 10.03 |
| Regular | 5% | 76 | 34 | 10.05 |
| Regular | 10% | 230 | 106 | 10.06 |
| Repopulation | 0% | 23 | 8 | 0.44 |
| Repopulation | 5% | 21 | 11 | 0.45 |
| Repopulation | 10% | 29 | 11 | 0.46 |
| Evacuation | 5% | 188 | 99 | 0.03 |

At 5% loss, regular movement and isolation gave similar regional results. The difference was +0.67 percentage points with a paired 95% Monte Carlo interval of −0.88 to +2.22. Yet under isolation 522 histories included a local warning, 454 of them without a regional warning. Evidence from a single abandoned landing could mislead us about regional survival.

**Does targeting help simply because fewer people travel?** At 5% loss regular movement generated about 22 times as many departures. In a [second comparison](passage_matched.txt) I chose a 0.45% chance of regular movement each decade after seeing the repopulation travel rate. The resulting departure rates were 0.45134 and 0.45066 per 1,000 female-years respectively. Regional warnings fell from 42 to 22 in 1,200 histories and terminal losses from 20 to seven. The difference in warning risk narrowed from −4.58 to −1.67 percentage points (paired 95% interval −2.64 to −0.69).

The second comparison uses the same environmental histories with new demographic draws after initialization. Matching the average rate still allows different timing, party sizes and directions. The normal intervals measure simulation noise conditional on the chosen rules. They omit uncertainty about the rules themselves and the retrospective choice of travel rate. No comparison establishes that early settlers used these rules.

## Who can move, and which way?

Imagine two landings linked by kinship. After one settlement loses many people, it could call in relatives to help keep the landing occupied. Alternatively, its remaining inhabitants might leave to join the larger settlement. These are opposite directions of movement even when the same households recognise an obligation to help.

The experiment compares four rules, each applied after births and survival every tenth year. An eligible person has a 10% chance of leaving on that occasion. The rules govern relocation, with no automatic return.

* **Closed** keeps both sites isolated.
* **Regular** allows travel both ways at each opportunity.
* **Repopulation** allows movement from the larger site when it has strictly more than twice the population of the smaller one. This includes resettling an empty landing.
* **Evacuation** uses the same trigger but permits movement only from the smaller settlement.

The last two rules use population counts alone. A dwindling community might actually be perched above a failed fishery or have lost its best water source. Then sending people there could be disastrous. The model instead makes every local disaster last only a year and leaves the habitat usable. It also gives both sites the same underlying food capacity and future disaster risk. These assumptions favour resettlement. The rules vary trip volume as well as direction. They cannot isolate the effect of a political institution at fixed travel effort.

## Would sharing a boat matter?

The long simulation samples travel deaths independently. For a separate, exact one-opportunity check, suppose the larger site has 20 females and the smaller six. The repopulation rule applies. Each of the 20 independently has a one-in-ten chance to depart. Two deaths would reduce the combined count below 25. Consider a 5% chance of loss per traveller.

| Travel outcomes | Expected deaths | Probability of regional warning | Probability both sites finish with at least 13 |
|---|---:|---:|---:|
| Independent | 0.10 | 0.447% | 0.138% |
| Entire party arrives or is lost together | 0.10 | 3.041% | 0.187% |

With independent losses the warning probability is the chance of at least two losses in 20 trials at 0.005 each. With shared losses it is 0.05 times the chance of at least two departures. The latter is **6.8 times higher**. The slight rise in the last column has the same cause. Exactly seven must leave and all seven must arrive to leave both sites at 13. Sharing the hazard makes an intact large party more likely too. The ratio is specific to these counts and this cutoff. At 60 and ten, shared losses reduce the chance of both sites finishing above the local cutoff from 93.3% to 90.0%.

This is one reason to distinguish a [year of arrivals](LANDINGS.md) from a single voyage. Dividing a party among boats might spread risk if failures are independent. Boats in the same storm could still share the hazard. A missed destination in a [drift simulation](https://doi.org/10.1038/s41598-019-42946-9) need not mean death.

## What changes from the earlier model?

The [earlier two-site model](PERSISTENCE.md) moved a fixed fraction every year and allowed fractional people. Here each site starts with 325 females drawn into integer ages from the same stable distribution. The [published model](https://doi.org/10.1038/s41559-019-0902-6) counts a female population and doubles the starting number to express an assumed census of 1,300. This extension follows that convention only for the starting census. It has no male population or mating constraints.

The simulation uses the same [age schedule and climate inputs](persistence.py), with independent disasters at the two sites. Each year, conditional on the sampled rates, Poisson draws determine daughters and binomial draws determine survivors by age. Annual disaster probability is 0.14 divided by the generation length. A disaster halves survival for one year. The projected birth count is unaffected that year. The two sites share annual background survival and fertility rates. No outside arrivals occur.

The 1,200 trials run for 2,792 years each. All rules within a trial share starting ages, environmental rates, disaster years and capacity histories. Individual demographic and travel draws vary across rules. Warnings use counts after any movement. A regional warning means fewer than 25 females in total, a local warning fewer than 13 at either site. An empty site can be repopulated. When both sites are empty, the process cannot restart. An earlier warning or a local disappearance alone need not mean permanent loss. The previous fractional experiment and this one differ in both timing and demographic noise. Their numerical difference cannot be attributed to just one change.

## Reproduction

[Simulation](passage.py) · [Results and paired differences](passage.txt) · [Count audit](passage_summary.py) · [Audit output](passage_summary.txt) · [Exact calculation](passage_check.py) · [Additional starting counts](passage_check.txt) · [Tests](test_passage.py) · [Lean](Passage.lean). The exact calculation enumerates departures and arrivals using rational arithmetic. Lean checks the transfer identities and the factor of six to seven given the two binomial expressions. It does not validate any ancient risk estimate. The simulation checks the headcount balance at every travel opportunity.

```sh
export OPENBLAS_NUM_THREADS=1
uv run --python 3.13 --with numpy==2.6.0 python passage.py > /tmp/passage.out
diff -u passage.txt /tmp/passage.out
uv run --python 3.13 --with numpy==2.6.0 python passage.py --matched > /tmp/matched.out
diff -u passage_matched.txt /tmp/matched.out
python3 passage_summary.py > /tmp/passage_summary.out
diff -u passage_summary.txt /tmp/passage_summary.out
python3 passage_check.py > /tmp/passage_check.out
diff -u passage_check.txt /tmp/passage_check.out
uv run --python 3.13 --with numpy==2.6.0 python -m unittest test_passage
lean +leanprover/lean4:v4.36.0 Passage.lean
```
