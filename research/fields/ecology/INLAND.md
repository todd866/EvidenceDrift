# What could a coastal camp do that an inland camp could not?

[How far did inland connections reach?](ROUTES.md)

> **Working reconstruction · open for review.** AI-assisted comparison of published stone counts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Inland%20comparison). The two shelters may have been used thousands of years apart.

**I would put skilled inland communities into the starting picture of southern Africa.** At Bushman Rock Shelter in Limpopo, people made blades and used scrapers on several materials. At Blombos on the southern Cape coast, people reused substantial fires and worked stone and ochre. Both settings offered opportunities to learn difficult tasks. The distinctive opportunity at the coast may have been what people could do together once they had those skills.

Imagine two workers who know how to shape wood. One joins a party moving between inland water sources. The other repairs equipment at a gathering by the sea. Either might teach children or recruit relatives. The sea adds the possibility of linking distant landings and food grounds by water. That advantage depends on craft, routes, access and return journeys. It would be a mistake to treat the inland worker as evidence for what people could do before they acquired skill.

## The inland evidence

[The Pietersburg phase ‘28’ study](https://doi.org/10.1371/journal.pone.0202853) reports blades in all twelve units in its 2016 stone table. In a separate analysis spanning different collections, 33 of 86 end-scrapers had identifiable use wear. The authors distinguish a recurrent scraping motion from its varied uses, including work on wood, bone and mineral. Traces on 43 working zones do not represent 43 independent tools. No count establishes teaching, continuous residence or movement between the two shelters.

Dating is a real fork in this history. For sample BRS4, Table 6 gives 75 ± 7 thousand years on quartz by the ADM method and 97 ± 10 thousand years on feldspar by PIR-IR290. The abstract gives ±6 for the former. I used the table and kept the two clocks separate. The [Blombos floor study](https://doi.org/10.1017/qua.2020.75) places M3 CI around 88–82 thousand years ago. A contemporaneous comparison is possible under some readings. We cannot assign either community priority or infer a direction of teaching.

## A check on the coastal interpretation

At [Blombos](STAYS.md) the three busy layers have more small pieces per large piece and fewer cores per large piece than the rest of the stone sample. Would that combination pick out a coastal setting?

| Sample | Small pieces | Large pieces | Cores among large | Small per large | Cores per 100 large |
|---|---:|---:|---:|---:|---:|
| Bushman Rock Shelter, twelve units | 11,873 | 1,586 | 9 | 7.49 | 0.57 |
| Blombos CIA, CIB and CIBh2 | 13,411 | 3,050 | 32 | 4.40 | 1.05 |

The inland sample goes further in both directions. I pooled every nonempty selection of inland units, keeping the Blombos comparison fixed. Nine of twelve individual units meet both conditions. All but one of the 924 six-unit selections do. **Every selection of seven or more does.** Using CIB alone, the Cape layer richest in small pieces relative to large ones, eight inland units individually meet both conditions.

This checks sensitivity to which deposits enter the comparison. The 4,095 selections reuse the same material. None supplies an independent replication. Only nine large cores were counted inland. A difference of eight additional cores at fixed large count would reverse the pooled core comparison.

The inland table splits pieces at ≥20 mm versus <20 mm. Blombos reports >2 cm versus <2 cm. Exact boundary cases, screening, raw material, production fractures, clearing and transport can all affect these ratios. If only excess small-piece recovery inland were at issue, removing 4,900 of the 11,873 small pieces would just erase the first contrast. That is a sensitivity calculation, with no estimate of actual losses. Using these ratios to rank either camp by duration or sophistication would require much stronger assumptions.

### A counting question for review

In [Table 8 of the published PDF, p. 19](https://journals.plos.org/plosone/article/file?id=10.1371%2Fjournal.pone.0202853&type=printable#page=19), every final entry equals the small count plus **twice** the large subtotal. For example, GIG gives 47 large and 354 small, followed by 448. The ten large categories already sum to 47. Across all rows the printed 15,045 exceeds the sum of the two size classes, 13,459, by exactly 1,586. The XML agrees with the PDF.

I used the two size columns directly. The methods independently account for the 1,586 large pieces through 1,441 plotted pieces and 145 additions from screening. I could find no third class explaining the difference. Clarification of the final column would help. This issue leaves the paper's large-piece technological percentages intact.

## Which history gains ground?

An inland population capable of sustaining its own technical traditions deserves substantial weight alongside [evidence of inland water and occupation at Ga-Mohana](SPRINGS.md). Neither shelter tells us whether residents were displaced from better habitat. A coastal origin followed by inland dispersal, inland groups reaching the sea, and repeated exchange in both directions all remain possible. I would currently favour a landscape with several centres of expertise over one in which inland people needed repeated instruction from the shore. The two samples cannot establish how independent those centres were.

The question for a coastal advantage becomes whether [repeated gatherings](CAMPS.md) and [recruitment across families](CREWS.md) allowed unusually reliable access to specialists. An inland network linking springs or game movements deserves the same comparison. Skilled work at both sites gives no basis for assigning either community greater exposure to fighting or a particular facial form.

## Reproduce

Counts selected and regrouped from Porraz et al. (2018), [Table 8](https://doi.org/10.1371/journal.pone.0202853.t008), and Douze et al. (2015), [Table 1 and S1](https://doi.org/10.1371/journal.pone.0142151), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Inland PDF SHA-256 `c96f8690298f581a7086fce6e232aba2c4f79d0d70990a40b0e12e5861493add`.

Run `sh replay_inland.sh` here with Python 3 and Lean 4.36.0 via elan. The [enumeration](inland.py) imports the [Cape counts](stays.py). [Tests](test_inland.py) check row arithmetic and every comparison using integer cross products. [Output](inland.txt) gives the full selection counts. [Lean](Inland.lean) checks sufficient bounds for the two selection thresholds given the unit margins, plus the small-piece removal threshold. None of these checks validates comparability of recovery methods.
