# When different childhoods lead to similar meals

> **Working reconstruction · open for review.** AI-assisted reanalysis of published aggregate patterns. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Cobern%20Street%20paired%20comparison).

A burial ground can bring together people who grew up in very different places. The food available near the end of their lives may have depended on who provisioned them, who controlled their labour and what they could obtain for themselves. How much of that earlier diversity would we recognise from bone alone?

**At Cobern Street in Cape Town, adult diets look more alike in later-forming tissue. Whether that makes childhood geography harder to distinguish depends on which people we compare.** The setting was a colonial port shaped by Indian Ocean slavery. Enslaved and free people could be buried here. The isotope measurements cannot assign an individual a legal status or tell us whether any move was voluntary.

## Following the same people

[Kootker and colleagues (2016), Table 3](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0157750#pone-0157750-t003), bring together earlier dietary measurements and tooth enamel strontium for burials dated about 1750–1827. Dentine records diet during tooth formation. Cancellous bone gives a later dietary signal, with a window that depends on turnover. Enamel strontium reflects sources of food and water during crown formation. None directly measures ancestry or distance travelled.

The [paper's Table 4](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0157750#pone-0157750-t004) reports carbon variances of 11.3 for dentine and 3.6 for bone across 36 and 50 observations respectively. I asked how much narrowing remains when the people are held fixed. This changes the sample as well as the calculation.

| Matched sample | People | Carbon variance, dentine → bone | Nitrogen variance, dentine → bone | Pairs closer in bone |
|---|---:|---:|---:|---:|
| All complete comparisons | 31 | 9.38 → 4.87 | 5.68 → 3.53 | 314/465 |
| Adults with clear lower age ≥20 | 25 | 9.20 → 2.50 | 4.46 → 2.09 | 218/300 |
| Adults with one tooth sampled for strontium | 10 | 0.73 → 0.39 | 1.27 → 1.00 | 29/45 |
| Adults with several teeth sampled | 15 | 13.02 → 3.18 | 4.70 → 2.80 | 81/105 |

Of 35 people, four lack paired carbon data. I kept one dietary comparison per person and excluded young or unclear ages from the adult rows, including a reversed age interval in the XML. Variances are sample variances in ‰². For each pair I measured straight-line distance in δ¹³C and δ¹⁵N, with one per mil on either axis counting equally. Among the 25 adults the median distance falls from 4.02 to 1.90‰. Dropping any one adult leaves the carbon variance ratio between 2.83 and 7.33. In the ten single-tooth adults, nitrogen narrowing can disappear on removing one person.

This supports a shared shift toward a narrower range of food signals. Growth, nursing, tissue averaging, changes in food supply and the selection of people for sampling could all matter. Different combinations of marine foods and C4 foods can give similar carbon signals. These are neither menus nor estimates of time spent at sea.

## Can diet still distinguish childhood environments?

For 23 adults with a first molar, I used the study's broad Cape enamel ⁸⁷Sr/⁸⁶Sr interval of 0.7086–0.7179. Fifteen fall inside and eight outside. The interval draws partly on the burial sample itself and covers multiple geological settings. People who moved can fall inside. Treat these as measurements on either side of a boundary.

Of the eight outside, **three** fall within the study's Cape dietary carbon interval of −18.8 to −13.5‰ in dentine and bone, **four** enter it in bone and **one** leaves it. That makes seven of eight inside on bone alone. The carbon interval was estimated using bone values, so this is a particularly favourable test for later agreement.

To avoid that carbon cutoff, take someone inside the enamel interval. Compare their dietary distance to two other people, one inside and one outside. How often is the person outside farther away? A tie counts half. This ranking would stay constant if everyone's dietary distances simply shrank by the same proportion.

| Who enters the comparison | Inside / outside | Triples | Dentine | Bone |
|---|---:|---:|---:|---:|
| All eligible adults | 15 / 8 | 1,680 | 66.0% | 57.3% |
| Only single-tooth adults | 7 / 2 | 84 | 52.4% | 65.5% |
| Only multiple-tooth adults | 8 / 6 | 336 | 63.4% | 46.0% |
| Triples spanning sampling groups | — | 1,260 | 67.6% | 59.8% |

These are repeated comparisons among 23 people. The single-tooth result depends on just two outside the interval. Three quarters of all triples cross the sampling groups. [The methods](https://doi.org/10.1371/journal.pone.0157750) describe choosing eight people for multiple teeth because of a carbon shift, five for dental modification and four for lack of a large carbon shift. Material availability also limited inclusion. Separating the groups exposes sensitivity to that design. It cannot restore a random sample.

A second calculation compares every mixed pair with every pair inside the interval, including pairs without a shared reference person. The score falls from 66.9% to 57.6%. With equal weights it falls after every single adult omission, and also if the enamel interval expands by 0.001 on both sides. With carbon alone the decline is small and can reverse on one omission. I would carry forward the narrower later distribution with more confidence than the loss of geographical information.

## From a port back to a changing shore

The [southern Cape terrain reconstruction](NEIGHBOURS.md) allows people to work a moving shore and still reach familiar inland hosts. The [Plettenberg Bay comparison](BAY.md) shows that nearby burial groups can have different diets. Cobern Street supplies the converse possibility. People with different childhood environments can come to use overlapping food supplies.

Put those possibilities together and a settlement could have a stable food economy through a great deal of household turnover. Visitors might receive food as relatives, as skilled recruits, as exchange partners or under compulsion. Political organisation determines which possibilities are open to whom. A shared diet could accompany very unequal freedom to move or refuse a dangerous task. Conversely, relatives on opposite sides of a bay might eat differently while retaining the right to call on each other in a crisis.

The colonial history here is independently documented. It provides no estimate of forced movement, migration rates or food sharing on a coast 100,000 years ago. Its value for the reconstruction is that even with a known history of displacement we can lose much of the distinction between people's earlier lives by choosing a later tissue. Interpreting [facial form](../face/RIMS.md) from the political economy at the burial site would require a further account of where people grew up and when they joined that economy.

## Reproduce

Run [replay_cobern.sh](replay_cobern.sh) with sh, curl, Python 3.10+ and Lean via elan. The [parser](cobern.py) checks the SHA-256 of the publisher XML, reads Table 3 and emits [aggregate results](cobern.txt). The source is Kootker et al., [PLOS ONE 11, e0157750](https://doi.org/10.1371/journal.pone.0157750), CC BY. No individual records are distributed here. [Tests](test_cobern.py) check sample sizes, reconstruct variance from squared pair differences and enumerate triples independently. [Lean](Cobern.lean) checks the counts and the decomposition of the pooled score change given those counts. The checks cannot establish migration histories.
