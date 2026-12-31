# Who could eat at the next landing?

[Could relatives on opposite sides of the bay eat differently?](ESTATES.md)

[What if people at one burial ground had very different childhoods?](COBERN.md)

> **Working reconstruction · open for review.** AI-assisted reanalysis of published aggregates and isotope measurements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Plettenberg%20Bay%20comparison)

Two neighbours on a productive shore could attend the same gatherings, marry into one another's families and still eat different food most days. They could also defend separate hunting grounds. The difficult case is a community that welcomes visitors **when its neighbours are in trouble** and otherwise keeps the best catch for residents. The visits that matter most for survival might account for very little of a lifetime's protein.

There is an unusually close comparison in southern Africa. [The 2006 study](https://doi.org/10.1086/504163) argues for mutually exclusive territories around Robberg/Plettenberg Bay and Matjes River Rock Shelter, about 14 km apart, between 4,500 and 2,000 years BP. It explicitly depends on the burials representing the people using those sites. I went back to two earlier Cape Town studies to see how tightly food, people and tools line up.

**My best reading is that neighbouring communities had enduring differences in everyday provisioning. How far those differences extended into visiting rights, marriage and political allegiance remains open.** Routine pooling of identical meals across the bay is hard to reconcile with the dietary contrast if the samples are contemporary and representative. A rule excluding all visitors is also a stronger claim than the evidence requires.

## What the smaller sample actually separates

I extracted the 36 successful collagen nitrogen measurements from [Muller's 2001 thesis, Table 5.6, printed p. 59](https://open.uct.ac.za/bitstreams/489812f4-0d46-4af6-8858-96e617ad224b/download#page=70). This is a check on an earlier sample, which includes poorly dated material. It cannot reproduce the later study's period selection.

| Burial grouping | Measurements | Mean δ¹⁵N (‰) | Sample SD (‰) |
|---|---:|---:|---:|
| Robberg and Plettenberg Bay | 17 | 15.52 | 1.71 |
| Matjes River with Piet se Bank | 19 | 12.99 | 2.92 |

The difference is 2.53‰. The pooled t statistic of 3.12 agrees with the thesis to its reported precision. Of 323 possible cross-group pairs, the Robberg side is higher in 242, equal in five and lower in 76. Even choosing the most favourable threshold on these same measurements, assigning everything above it to Robberg misses 10 of 36. **Those ten are classification errors. They count neither migrants nor exceptions to a territorial rule.** Different food choices within a territory could produce them.

I checked two possible objections.

* **Grouping and time.** Leave out both Piet se Bank measurements and the Plettenberg Bay entry dated 5,980 BP. The gap rises to 2.65‰. The rest still lack comparable date coverage. In Table 5.6 the dated Robberg entries cluster well after that early date, while the Matjes rows have no direct dates listed. The thesis draws on earlier dates elsewhere. The table alone cannot establish contemporaneity.
* **A few unusual burials.** In the original grouping, remove the three highest Robberg values and three lowest Matjes values. The difference is still 1.28‰. This is the smallest possible difference after dropping three per side. In the narrower grouping, removing six from each side can reverse the contrast. Many different burial selection processes remain possible.

The high Robberg nitrogen values fit greater consumption of protein from high in the marine food chain. Nearby seals are one candidate. The thesis also compares mussels from three stations and finds no clear local nitrogen difference there. That helps with one baseline concern. Mussels alone cannot establish the isotopic baseline of every food, and the incomplete Matjes food remains prevent a direct comparison of seal consumption. Shellfish and seal eaters could both live by the sea.

## Do the tools mark the same boundary?

[Ludwig's 2005 study, Table 3.1 and pp. 29–31](https://open.uct.ac.za/bitstreams/4aef2392-31d4-4c8d-8990-46ee6cb57d86/download#page=36) compares Nelson Bay Cave on Robberg with Matjes River. In the Wilton assemblages there are 27 backed or double scrapers against 73 segments at Nelson Bay and 147 against 89 at Matjes. Segments are another class of stone tool. Using them as a reference gives 37 versus 165 scrapers per 100 segments. This ratio describes the collections. It does not measure effort per household.

The timing changes the interpretation. At Nelson Bay these scrapers cluster around 4,500 BP or earlier. The Matjes count comes from a layer spanning roughly 8,000–3,300 BP whose internal distribution could not be recovered. The two post-Wilton columns record zero such scrapers and zero segments, with very few ordinary small and medium scrapers. Those columns provide no ratio at all.

Even holding the Nelson Bay ratio and all 89 Matjes segments fixed, at least 33 Matjes scrapers would have to belong to a comparison window for its ratio to exceed Nelson Bay's. We do not know that count. In reality the segments would need dating too. The large whole-layer contrast could reflect a difference in the timing of manufacture. **Counting diet and tools as two independent observations of the same political frontier would overstate what we know.**

## What could have moved?

The [thesis discussion, printed p. 75](https://open.uct.ac.za/bitstreams/489812f4-0d46-4af6-8858-96e617ad224b/download#page=86) considers possible marine intake at Whitcher's Cave about 12 miles inland. The higher of the two nitrogen examples cited there dates to about 5,960 BP. The lower dates to about 2,750 BP. Old reports of shells lack detailed context. Combining that earlier dietary signal with the later coastal contrast would create a trading route out of observations separated by millennia.

Three histories remain worth carrying forward.

1. Households may have held exclusive rights to a seal colony while maintaining wider kin ties. Food could cross a boundary more easily than hunting rights.
2. People may have chosen different daily foraging grounds within a shared political community. Distance to the colony, crew membership and divisions of labour could sustain the difference without patrols.
3. Residents may have admitted other families during rare shortages. The [modern comparison of simultaneous demand](SHOALS.md) shows why occasional rights could matter even where routine food sharing was limited.

The strongest next evidence would link **the same time interval** across food remains, childhood and later diets, and movement between geologically distinguishable places. Childhood residence inland with a marine diet would make provisioning worth investigating. Childhood movement to the shore with a shift in diet would strengthen a residential history. Coastal movement between similar geological settings might remain invisible. None of those findings alone would tell us who could refuse admission.

For a much earlier submerged coast, the lesson is that people living within walking distance can experience very different food economies. We should allow for such differences inside a coastal network before attributing skeletal variation to a coast versus interior division. This Holocene example supplies no observation of ancient maritime travel, fighting or facial selection at 100,000 BP.

## A check on the combined summary

[Printed p. 71](https://open.uct.ac.za/bitstreams/489812f4-0d46-4af6-8858-96e617ad224b/download#page=82) reports a combined Matjes summary of 33 with a spread of 1.5‰. If that spread is a sample SD and all 17 successful Matjes rows alone are retained, the smallest possible combined SD is about 2.16‰. Adding observations at the original mean minimises the enlarged sum of squared deviations. Including the two Piet se Bank rows raises the minimum to 2.19‰. Also, 35 and 33 give 66 degrees of freedom under a standard pooled two-sample t test, whereas the text gives 70. Group membership, reporting conventions or transcription could explain these discrepancies. I have left the combined summary out of the reconstruction. This check applies to that thesis passage alone.

## Reproduce

Run `sh replay_bay.sh` here with curl, uv and Lean via elan. The [script](replay_bay.sh) retrieves the 2001 thesis or reads a local copy specified by `BAY_PDF`. The [analysis](bay.py) checks its SHA-256, extracts the nitrogen column, joins a split decimal and prints [aggregates](bay.txt). The four runs use the original grouping, both exclusions, only the Piet se Bank exclusion and only the early burial exclusion. The four tool counts are manual inputs from the cited 2005 table. [Tests](test_bay.py) check moments, ranks, threshold errors and deletion bounds. [Lean](Bay.lean) checks the centring identity, the variance inequality for the 17 rows and the scraper threshold. It assumes the numerical inputs and verifies no historical claim.
