# Could two fishing communities exchange partners and keep eating differently?

[Who gets taught when the boats move?](APPRENTICES.md)

[Who belonged together at a Baltic fishing settlement?](AJVIDE.md)

> **Working reconstruction · open for review.** AI-assisted reanalysis of published summary tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brittany%20coastal%20networks)

Consider two settlements linked by marriage. A newcomer eats with the household that receives them. Children learn where to collect shellfish from the people who raise them. Marriages could connect the settlements for centuries while each retains a distinctive diet. A different arrangement could put a visiting family in charge of its own provisioning, preserving a dietary difference within the receiving village.

At two Late Mesolithic cemeteries in Brittany, **the difference in estimated marine protein between sites survives every choice of one grave to leave out at each site.** Yet a woman and child buried together at Hoedic had similar, relatively low marine estimates and no detected close biological relationship. Both the observed difference between places and the exception within one place deserve an explanation.

## How much depends on who was sampled?

I regrouped the estimates in [Simões and colleagues (2024), Dataset S1 and Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10927518/). Give each grave letter equal weight within a site so that one heavily sampled grave cannot count as several independent households. A grave could contain people who lived at different times. This weighting is a sensitivity check.

| Included marine protein estimates | Hoedic graves | Téviec graves | Hoedic minus Téviec, percentage points | Grave pairs with higher Hoedic estimate |
|---|---:|---:|---:|---:|
| All 18 | 8 | 5 | 18.88 | 39/40 |
| Adults only | 7 | 4 | 20.55 | 28/28 |
| Excluding carbon values tagged AMS | 5 | 3 | 18.45 | 14/15 |
| Only people with genomic data | 3 | 1 | 17.69 | 3/3 |
| Excluding Hoedic grave J | 7 | 5 | 20.88 | 35/35 |

Equal weight per person gives 68.19% versus 49.49%. Removing the highest Hoedic grave and lowest Téviec grave still leaves over 16 points between the remaining grave averages. Among people whose published 95.4% date spans intersect, 47 of 50 cross-site comparisons run in the same direction. These reuse individuals and the dates themselves incorporate a dietary correction. Interval overlap cannot establish a meeting.

**The exception matters.** The only reversal in the full grave comparison pairs Hoedic J with a Téviec infant. Within Hoedic, graves C and J each contribute an adult and a child with overlapping date ranges. Their grave means differ by 13.48 points. This is a comparison of two pairs. It offers little basis for deciding whether the woman and child in J travelled together, shared care locally, or were associated in death for other reasons.

### What the estimates can bear

The estimates concern protein, with no direct measure of hours swimming, boat ownership or rights to the catch. Their model uncertainties are substantial. Propagating the published standard deviations gives a standard deviation for the 18.88 point contrast of 5.14 points under independent errors, 13.67 if errors move together within each site but independently across sites, and 0.29 if one common standardized error moves every estimate. These are illustrative covariance assumptions, excluding sampling variation. A systematic difference in food baselines between islands and mainland could also change the estimates.

I use the numeric marine entries in column S, rows 7–28, counting the combined H1 result once at row 21. The AMS exclusion follows column O including both H1 inputs. The acquired carbon measurements vary in precision. I use the first letter of each burial code within site, ages as labelled in S1, and columns U–V for dates.

## Where the genetic evidence reaches

The paper reports no first-degree pairs among the eight coastal people assessed for kinship. Two more distant connections involve the deepest burial in Téviec K. All three Téviec genomes come from K. The dietary comparison therefore covers several graves on that side where genetic relationships remain unknown. At Hoedic, the reported lack of close kinship within J makes a biological mother and daughter pairing unlikely. It leaves the social relationship open.

[Supplementary Note 5 and Table S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC10927518.1/pnas.2310545121.sapp.pdf) distinguish two questions. The reported allele-sharing tests support affinity with western hunter-gatherers and find no clear Anatolian farmer signal. In the three-source model, **all nine coastal fits have a negative farmer coefficient and all are marked infeasible**. Four also have nominal fit p below .05. A negative share has no demographic interpretation. Setting each negative value to zero would create artificial certainty. This table supplies no reliable upper limit on farmer ancestry. Even a perfect ancestry estimate would leave open a lifetime spent among neighbours of different ancestry.

## Reconstructing an older coast

Imagine a landing fails as the shore shifts. A household that can send a child to relatives across the water may preserve access to a skilled crew even as its own settlement disappears. Under local apprenticeship the child's adult diet might resemble the receiving settlement. Under inherited provisioning rights it could still resemble the old one. If contests over access are concentrated among a few crew members, people with similar diets can also have very different histories of facial injury.

This is why the history of a coast needs at least three maps over time. Who raised children, who shared food, and who had surviving descendants? The Brittany graves give a partial view of diet and some links among relatives. They cannot establish who taught whom or whose descendants survived. For a coast 100,000 years ago these are possible arrangements, with no warrant to transfer a particular residence rule or date of origin. Compare [Odake](JOMON.md), [childhood diet at Yoshigo](YOSHIGO.md) and [access to crews](CREWS.md).

## Replay

Run `sh replay_brittany.sh` here with curl, uv and Lean 4.36.0 via elan. The [runner](replay_brittany.sh) retrieves the [spreadsheet](https://pmc-oa-opendata.s3.amazonaws.com/PMC10927518.1/pnas.2310545121.sd01.xlsx) and supplement from PMC version 1. The [analysis](brittany.py) pins both by SHA-256 and checks [aggregate output](brittany.txt). [Tests](test_brittany.py) enumerate the grave omissions. [Lean](Brittany.lean) checks the deletion bound given the scaled totals and extrema. This reuses published diet and ancestry estimates. It does not refit the isotope model or process genome sequences.
