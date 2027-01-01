# Which face would we give the people who brought shells inland?

> **Working reconstruction · open for review.** AI-assisted comparison of published measurements and excavation contexts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Qafzeh%20brow%20comparison). Better information about the relationship between the two excavations would be particularly valuable.

Suppose only one of two skulls survived at Qafzeh. One would suggest a much more projecting brow than we see in a later person buried by the Sea of Galilee. The other would suggest a less projecting brow. **Neither skull comes from the layers where excavators found the marine shells.**

I would give inland families a continuing role in the history of the shore. Relatives could bring ornaments home, receive them from visitors or wear them for years before losing them. Their descendants might use the same cave for burial after switching to another way of showing affiliation. A new community could also have taken over the terrace. Choosing a face for the shell carriers from the later burials quietly assumes continuity, then assumes that a particular individual represents the group.

## Join the records before reconstructing a community

The [provenance inventory, Table 1](https://www.researchgate.net/publication/357064373_Aspects_of_Health_Status_in_Pre-Sedentism_Populations_of_Southwestern_Asia_Evidence_from_Qafzeh_Site_Lower_Galilee) places Qafzeh 6 in the old excavation's layer L, correlated there with XVII, and Qafzeh 9 directly in XVII. The first placement depends on that correlation. Even a secure match to a layer cannot show that two people knew each other. [Shell finds](../ecology/TERRACE.md) come from XXIV through XXI. The burial in XXII is Qafzeh 11, who has no brow score in this comparison.

What about a lifetime of swimming? The [ear canal inventory, supplement pp. 3–5](https://doi.org/10.1371/journal.pone.0220464.s001) gives grade zero on both sides for Qafzeh 6 and on the recorded right side for Qafzeh 9. These assessments include cast evidence. Absence of a bony growth cannot rule out water exposure, particularly in a young person. Both a coastal household visiting the interior and a family that seldom approached the sea could leave these observations.

## One comparison changed meaning

The [2014 study, Table 1 and discussion](https://doi.org/10.1086/677209) uses a combined index of projection above and between the eyes relative to forehead breadth. The authors noted how close recent male forager and agriculturalist means (87.0 and 83.5) were to the one scored early individual they classified as female, Qafzeh 9 (83.2). They included that individual in the earlier pooled mean. They also explained the unequal sex selection across periods.

A [2021 reassessment](https://pubmed.ncbi.nlm.nih.gov/34505621/) favoured a young male who died before completing skeletal and dental maturation. [Tables 3–5](https://www.researchgate.net/publication/354497016_Qafzeh_9_Early_Modern_Human_from_Southwest_Asia_age_at_death_and_sex_estimation_re-assessed) show that the pelvic metric classification favoured male across observers. Ankle equations split 18 to 6. These equations reuse bones and measurements. Counting them as independent votes would overstate certainty. Damage, incomplete growth and transfer of reference standards to ancient people remain concerns. A [2024 dental study](https://www.sciencedirect.com/science/article/pii/S0047248424000204) still uses a probable female assignment.

I would retire this particular example as a secure female benchmark. Relabelling the specimen changes **nothing** in the pooled difference. Its influence appears when deciding whom to include.

| Earlier selection | N | Mean index | Difference from 13 later scores |
|---|---:|---:|---:|
| All scored | 9 | 148.99 | +49.04 |
| Exclude Qafzeh 9 for maturity sensitivity | 8 | 157.21 | +57.27 |
| Exclude both Qafzeh skulls | 7 | 156.50 | +56.55 |
| Unqualified male labels in Table 1 | 6 | 164.30 | +64.35 |
| Same plus Qafzeh 9 | 7 | 152.71 | +52.77 |

I held the later sample fixed as printed throughout. These are selection checks. A fully age-matched comparison would require reassessing maturity across the whole series. [Brow growth](GROWTH.md) gives reason to separate development from adult activity but supplies no reliable correction for this individual.

## What if just one skull survived at each site?

I used the [published table](https://www.researchgate.net/publication/271799237_Craniofacial_Feminization_Social_Tolerance_and_the_Origins_of_Behavioral_Modernity) with its 80,000-year division. Four sites contribute two scored individuals each. Their absolute within-site differences are 79.0 at Qafzeh, 20.6 at Skhul, 63.3 at Mladeč and 6.0 at Minatogawa. The other fourteen sites each supply one score. I enumerated all sixteen ways of retaining one per site.

* Across seven earlier and eleven later sites the earlier mean exceeds the later one by **41.05 to 61.58** points. This holds even if preservation favours the smaller score in every earlier pair and the larger in every later pair.
* Restrict the comparison to the Levant. The only later score is [Ohalo II H2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12246208/), 100.8. With one each from Skhul and Qafzeh, the earlier mean is still higher by 23.25 to 73.05 points. With Qafzeh alone, the difference is **+61.4 or −17.6**.

The broad shift in these measured fossils deserves weight. Its timing within regions and the role of coastal life remain open. The calculation cannot recover missing sites, estimate how common either face was or establish descent. A history of reduced direct fighting and one of changing diet, growth and ancestry must both explain variation within the sampled places. Neither can assign fighting exposure from a brow score. Even a protective advantage would depend on [where the eye sits relative to the bone](LINKED.md).

## Reproduce

Run here with Python 3 and Lean. The [calculation](contemporaries.py) uses sums for singleton sites and paired scores in tenths. To check a fresh Table 1 transcription, pass a tab-separated file with period (early or late), site (Qafzeh and Ohalo as spelled here), sex (M for unqualified male) and brow (dot for missing), with rows in publication order and a header using those four lower-case names. [Output](contemporaries.txt) · [tests](test_contemporaries.py) · [Lean bound and local sign check](Contemporaries.lean).

```sh
python3 contemporaries.py | diff -u contemporaries.txt -
python3 -B -m unittest test_contemporaries
lean +leanprover/lean4:v4.36.0 Contemporaries.lean
```
