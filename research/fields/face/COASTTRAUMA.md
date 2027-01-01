# Did coastal conflict put more pressure on the brow?

> **Working reconstruction · open for review.** AI-assisted comparison of published aggregate counts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Tapera%20and%20Cabecuda). A sex breakdown of the 62 reassessed crania and inventories of observable facial bones would help most.

A fishing community could face attacks on the way home and still settle disputes among neighbours with occasional public bouts. Another could keep its landing safe while tolerating frequent blows in contests. The first might leave more projectile wounds and fewer broken faces. Asking which community was more violent would miss the difference that matters for the evolution of a projecting brow.

**At Praia da Tapera, the strongest evidence of projectile violence comes from two pierced vertebrae. The two illustrated male skull injuries are on the side and back of the head.** These remains support a history with more than one kind of danger. They tell us little about the frequency of blows above the eyes.

## Follow the comparison back to its sources

The [fishing study](https://doi.org/10.1038/s41598-021-02888-7) discusses territoriality alongside changing fishing practices. Its references 81 and 82 concern several places. The DOI in reference 82 leads to the earlier study, so I used the title to identify the [Tapera paper, pp. 201–205, Tables 1–2 and Figs. 1–4](https://revistas.usp.br/revmae/en/article/download/89719/92535/128425).

The paper compares 17.2% among men in Tapera's second occupation with 4.8% at Cabeçuda. The first fraction is 5 of 29 men. The second is 3 of 62 people across sexes. Both studies present their interpretations as preliminary. The following comparisons count affected people once each.

| Selection | Tapera | Cabeçuda | Difference in percentage points |
|---|---:|---:|---:|
| Published comparison, different groups | 5/29 | 3/62 | +12.40 |
| All examined adults, broad violence markers | 6/71 | 3/62 | +3.61 |
| Same, set aside one indirect projectile attribution | 5/71 | 3/62 | +2.20 |
| Cranial markers the authors accept | 3/71 | 2/62 | +1.00 |
| Include the disputed cranial case at Cabeçuda | 3/71 | 3/62 | −0.61 |

At Tapera three men were classified with projectile injuries. Two vertebrae from different people show penetration. A third attribution rests on a field account of points between ribs that could no longer be adequately examined. Two other men and one woman had cranial injuries. The discussion mentions two small depressions in the woman. Table 2 counts her once. The researchers report no facial or defensive forearm fractures. They selected 71 of 98 recovered adults based on preservation and skull availability. We lack a count of complete, assessable orbital rims.

At [Cabeçuda, pp. 82–86, Quadro 1 and discussion](https://revistas.usp.br/revmae/pt_BR/article/download/109411/107891/196279), the results describe three male skulls with depressions on the right parietal bone. One lesion had signs of possible infection and the authors explicitly set it aside. Their final three cases comprise two cranial injuries and one forearm fracture from earlier work. A jaw injury with other fractures was judged compatible with an accident. They re-examined crania and relied on prior reports for other bones. That difference in examination weakens even the broad all-adult comparison.

For the accepted cranial counts, a descriptive 95% score interval for the difference spans −7.28 to +8.83 points under independent binomial sampling. Burial selection, differences in diagnosis and clustered conflicts introduce further uncertainty. With men alone, Tapera has two cranial cases among 36. It would exceed the two accepted male cases at Cabeçuda only if at least 37 of the 62 were men. I could not verify that denominator in the report.

## Were all six injuries in one period surprising?

The excavators distinguish three phases by burial arrangement and disturbance of earlier graves. The middle phase accounts for 29 of 36 examined men and 26 of 35 women. Holding fixed the five affected men and one affected woman, suppose each set of people of the same sex was equally likely to carry the recorded markers. The chance all six fall in the middle phase is

```
choose(29,5) / choose(36,5) × 26/35 = 0.234
```

For just the two men and one woman with cranial injuries the corresponding probability is 0.479. This checks how much concentration to expect from the unequal samples. The phases need not span equal time, and age, preservation and exposure could differ. The calculation cannot tell whether injuries occurred during a single raid or years apart. A healed injury can predate the burial phase.

## Where the fishing evidence overlaps

Of the [two Babitonga sites spanning the pottery comparison](../diversity/BAYDIET.md), Forte Marechal Luz appears in the 2001 review with zero violence markers in ten adults. No period split links those ten to the dietary samples. Even with independent sampling and perfect detection, zero of ten gives a one-sided 95% upper limit of 25.9% on the probability of a recorded marker. The Tapera and Cabeçuda comparison covers different communities elsewhere in Santa Catarina. It cannot supply the missing before-and-after comparison within the bay.

I would keep attacks involving projectiles in the coastal reconstruction and leave the rules of face-to-face contests open. A shift in access to fishing grounds might change the risk of ambush, while local rules about status displays could move in another direction. The evidence cannot identify the attackers' origin from a weapon style alone. Nor could an absence of facial fractures distinguish avoidance, effective protection, injuries confined to soft tissue or poor preservation. [The contact simulations](CONTACTMAP.md) ask where the brow might help. The burial evidence here offers no estimate of how often that part of the face was struck.

## Reproduce

Run here with Python 3 and Lean. [Counts and calculations](coasttrauma.py) · [results](coasttrauma.txt) · [tests](test_coasttrauma.py) · [Lean](CoastTrauma.lean). The code uses published counts entered by hand and Newcombe intervals combining Wilson limits. Lean checks the change of sign, the male denominator thresholds and the arithmetic placing the six-case probability between one fifth and one quarter. These formal checks assume the group definitions above.

```sh
python3 coasttrauma.py | diff -u coasttrauma.txt -
python3 -B -m unittest test_coasttrauma
lean +leanprover/lean4:v4.36.0 CoastTrauma.lean
```
