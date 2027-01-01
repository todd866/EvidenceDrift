# A shell beneath a later shore

> **Working source audit · open for review.** AI-assisted comparison of published radiocarbon ranges and model inputs. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Buried%20shore). The age differences below are sensitivity bounds. They have no assigned probability.

A shallow shell deposit lay beside a hearth on the Farasan Islands in the Red Sea. Marine sand covered it. A substantial shell mound later accumulated above the ridge. Someone counting only deposits deep enough to estimate accumulation rates would find the later activity and miss the earlier visit at exactly the same place.

**The shell associated with the buried hearth predates the oldest dated material in the overlying mound by 325–606 years** if the ages fall inside their printed ranges. Including the lower context changes how long sites set back from the shore appear to lead the shoreline record. Just one set-back site then determines whether their lead is unambiguous.

## Two records at JE0087

[Hausmann and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC6561681/) explicitly discuss this earlier activity and the protective effect of burial. Their Table 1 addresses accumulation in deposits with measurable depth. Their [supplementary workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC6561681.1/pone.0217596.s001.xlsx) records additional samples. I linked row 39, OxA-28618, to the shallow deposit using its site, position below the beach ridge, species and age. The dated sample is a marine shell. The link to the hearth depends on archaeological context.

* OxA-28618 spans 6,295–6,506 calibrated years before present. The deepest dated pair in the mound, one shell and one charcoal sample, each spans 5,900–5,970.
* At JW3120, set back from the shore, the older shell spans 6,290–6,590. It could be 216 years younger or 295 years older than the buried shell. The ranges permit visits in the same year, centuries apart or anywhere between. They cannot establish that the same people used both places.
* At JW1705 the oldest shell spans 7,030–7,360. Even the next oldest date there is at least 1,980 years younger. Using the full span as a continuous occupation would fill a large gap by assumption.

## How early does each setting appear?

For each setting I took the largest young endpoint and the largest old endpoint across all included dates. These are bounds on the age of the oldest included sample. Subtract the shoreline interval from the set-back interval. Positive values mean the set-back sample is older. The geography follows the paper's site classes, with the early JE0087 context treated as near the former shore as the authors suggest. Both settings are on islands. The set-back sites can be only hundreds of metres from the shore.

| Included samples | Set-back lead in years | Lead after dropping JW1705 |
|---|---:|---:|
| 55 dates in Table 1 | 1,020 to 1,460 | 280 to 690 |
| Those dates plus the buried JE0087 shell | 524 to 1,065 | −216 to 295 |
| All 62 workbook dates, deliberately ignoring context | −840 to −290 | −1,580 to −1,060 |

I favour the middle comparison for the history of activity. The final row shows what goes wrong if every shell beneath a mound is assumed to represent human activity on that shoreline. It is driven by OxA-31174, a Nerita shell below JW1807. Its age alone cannot establish human collection or the position of the shore at that date.

I used the endpoints as independent limits for arithmetic. The reported 95.4% ranges can hide gaps in the calibrated distributions. Shared reservoir corrections, stratigraphic order and model dependencies can further restrict combinations. These bounds describe the surviving samples. The oldest sample need not date first settlement. No loss fraction or population size follows.

## What the model files contain

All 55 Table 1 identifiers, sites, radiocarbon ages, uncertainties and calibrated endpoints agree with the workbook. All seven additional dates are marked below the base. I found 115 radiocarbon entries representing the same 55 distinct identifiers in the [OxCal model document](https://pmc-oa-opendata.s3.amazonaws.com/PMC6561681.1/pone.0217596.s002.docx), after normalising punctuation and laboratory prefixes. The underlying ages match. Five laboratory uncertainty entries differ in at least one model.

| OxA number | Table uncertainty in radiocarbon years | Values found in model text |
|---|---:|---:|
| 28008 | 29 | 30 |
| 28071 | 31 | 29 |
| 28384 | 30 | 31 |
| 28385 | 31 | 30 |
| 31455 | 37 | 30 and 37 |

The first four belong to JW1807, the fifth to JE5656. The text cannot establish which inputs produced the final ranges. I did not rerun OxCal. The endpoint comparison uses the published ages throughout.

## What travels back to the last interglacial?

At Abdur in Eritrea, [stone tools in uplifted reef deposits dated to about 125 ± 7 thousand years ago](https://www.sciencedirect.com/science/article/abs/pii/S003101820300659X) put people directly in a coastal environment. Edible species nearby make harvesting plausible. Natural reef deposits can also contain those species. The tools give stronger evidence for presence than for the share of marine food in the diet.

Abdur preserves a shore through uplift. Farasan preserves one earlier activity surface through burial beneath a younger shore. A reconstruction can allow people to return to a productive coastal district while moving working places and camps across it. It must also allow long absences. The same layers could result from unrelated groups finding the district attractive centuries apart. Neither site establishes seafaring, political organisation or a coastal origin for human complexity. The Holocene dates offer no calendar correction for the Pleistocene.

For the [exposed Cape shelf](SHELFAREA.md), the practical implication is to record sealed thin deposits separately from accumulation-rate samples. A deposit can be excellent evidence of a visit even when its depth cannot support a rate. Compare [what people carried to El Mnasra](MNASRA.md) and [the Farasan rate comparison](SELECTION.md).

Run `sh research/fields/ecology/replay_buriedshore.sh` with curl, uv and elan. The [replay](replay_buriedshore.sh) verifies the three source hashes through the [analysis](buriedshore.py), compares [all results](buriedshore.txt), runs [tests](test_buriedshore.py) and checks [Lean](BuriedShore.lean). Lean verifies the two endpoint inequalities and examples of both possible orders, conditional on the intervals.
