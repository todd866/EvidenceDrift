# Did Gulf islanders and mainland potters live within a generation of each other?

> **Working reanalysis · open for review.** AI-assisted comparison of three archaeological sites. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Dalma%20dates).

The two charred date stones from Dalma Island in the southern Gulf look like one entry on a map of early food use. **Their estimated growing dates are about 428 years apart.** Only the older fruit fits comfortably within two centuries of the charcoal and ash samples considered here from Bahra 1 and H3 in Kuwait.

[The excavation report](https://www.markbeech.com/pdf/Beech-and-Shepherd-2001-dates.pdf) describes imported painted pottery, apparently local plaster vessels and a burnt layer with a fruit stone and impressions in building material. At the other end of the Gulf, [Bahra shows evidence for local ceramic production](BAHRA.md) and [H3 for seagoing boats](https://doi.org/10.1017/S0003598X0009325X). A date palm fruit fixes carbon over a short period. Its stone offers a useful check on a chronology otherwise dependent on shell reservoir corrections and the age of wood used for fuel.

![Calibrated dates of the two Dalma fruits and two Kuwait contexts, with the fraction fitting a given time span](dalma.png)

## Two finds, two times

The older stone AA-32032 measured 6165 ± 55 radiocarbon years BP. The younger AA-32031 measured 5830 ± 55. Under IntCal20 the middle 95% of the difference spans 220–640 calendar years. Only 0.12% of the paired date distribution lies within one century. IntCal13 gives a median gap of 434 years. The dates support repeated fruit use over a long period. They cannot establish uninterrupted occupation or specify where the fruit grew.

**The context of the younger stone needs checking.** The [2001 report, Table 1](https://www.markbeech.com/pdf/Beech-and-Shepherd-2001-dates.pdf#page=4) assigns AA-32031 to context 4. A [2002 account, note 1](https://markbeech.com/pdf/Beech-2002-JOS12.pdf#page=14) describes redeposited material there. The [2005 table](https://markbeech.com/pdf/Beech-and-Glover-2005-Dalma.pdf#page=5) places the same lab number in context 1014 and assigns context 4 to a separate charcoal determination of 5830 ± 45. I kept the fruit measurements by laboratory identity and left that context unresolved. A direct date on a seed can survive uncertainty over where it was deposited.

## How close are the three sites in time?

Take the older fruit, Bahra's single dated charcoal sample and at least one of the five H3 ash contexts. Ask how often the earliest and latest of those three dates fall within the specified span. Each row allows any starting year.

| Maximum span | IntCal13 | IntCal20 |
|---|---:|---:|
| 30 years | 4.0% | 4.6% |
| 50 years | 10.3% | 11.7% |
| 100 years | 33.9% | 36.2% |
| 200 years | 80.3% | 79.7% |

With the younger fruit, the IntCal20 result at 200 years drops to 0.056%. These are fractions of independent calibrated date distributions. They do not measure the probability of trade. People could have occupied each site for generations outside the sampled events.

The chart uses the single H3 context at 6160 ± 40 BP. That context and the older fruit fall within 100 years in 66% of IntCal20 pairs. Adding Bahra charcoal reduces the share to 28%. If the H3 fuel carbon predates use by 100 years the three-way result falls to 12%. Applying the delay only at Bahra raises it to 36%. These are illustrative delays. Ash composition, shared calibration uncertainty and deposition histories remain unresolved.

## What kind of exchange could this support?

A visiting crew could obtain food from island hosts and carry vessels or techniques between stops. Such an arrangement could survive the replacement of individual partners if later visitors knew where to land and whom to approach. A chain of short exchanges could also move pottery across the Gulf without any one crew travelling its length. Local gathering or cultivation could supply fruit independently of either route. The [DateBack review](https://peercommunityjournal.org/articles/10.24072/pcjournal.561/) discusses uncertainty over early date supply.

I would reconstruct repeated opportunities for exchange. Evidence for one enduring alliance would require finer links between particular households, objects and voyages. This later history illustrates how practices could persist while partners changed. It cannot date the emergence of maritime exchange during the [much earlier human dispersals](HUBTIME.md).

## Reproduce

Run `sh replay_dalma.sh` with curl, sha256sum, uv and Lean via elan. The script checks the [measurement tables](https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS0003598X25000134/resource/name/S0003598X25000134sup001.docx) and [calibration curves](https://intcal.org/curves/). The [annual calibration](BAHRAAGE.md) assumes terrestrial carbon, independent dates and a uniform calendar prior. No marine dates enter. The top curves are scaled separately to their peaks. The lower panel integrates the full distributions.

For the table, condition on the fruit and charcoal years. If they fit the allowed span, each H3 date must lie within that span of both to qualify. Calculate the probability that all five miss this interval and subtract it from one before averaging over the shared pair. This avoids counting the same pair repeatedly.

[Calculation](dalma.py) · [Results](dalma.txt) · [Tests against enumeration](test_dalma.py) · [Lean](Dalma.lean). Lean verifies the interval intersection rule only.
