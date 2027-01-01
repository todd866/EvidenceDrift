# What did Gulf communities make for themselves?

> **Working reanalysis · open for review.** AI-assisted comparison of pottery chemistry and archaeological context. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Bahra%20pottery).

A fragile unfired pot at Bahra 1 in Kuwait provides an unusually direct clue to who was making things on the Gulf coast. Its chemistry is closer to the site's Coarse Red Ware than to its Ubaid Ware in every comparison below. **The case for local craft production is stronger than the identification of a particular clay source.**

This matters for the [genetic gradient](HUBTIME.md). Its clearest Gulf advantage comes from groups 5,000–10,000 years old. During that broad interval people around the Gulf already had ways to move goods, skills and obligations between communities. A coastal settlement could receive fine vessels from afar while maintaining its own production of everyday pots. The people learning a craft, supplying the clay and transporting finished goods could have different travel histories.

## What connects the evidence?

[Smogorzewska's excavation study](https://doi.org/10.15184/aqy.2025.13) reports Coarse Red Ware at about 47% of the assemblage, mat impressions on vessel bases, firing evidence and an almost complete unfired vessel with lugs. The published Bahra date table has 33 marine shell entries and one charcoal entry. The printed limits extend from 5742 to 4849 BC. A [recalculation](BAHRAAGE.md) found two apparent calibration settings. Applying the stated adjustment throughout gives about 5628–4850 BC. These are site dates, subject to marine reservoir assumptions for shell. The endpoints give neither a continuous occupation nor a date for the unfired pot.

Nearby H3 provides [independent evidence of seagoing boats](https://doi.org/10.1017/S0003598X0009325X). [Carter's regional synthesis](https://discovery.ucl.ac.uk/10062263/7/Carter_globalising_interactions_in_the_arabian_neolithic_and_the_ubaid.pdf) connects Mesopotamian pottery to an exchange network extending to the Gulf mouth. A vessel used when hosting visitors might help establish obligations or signal standing. Routine provisioning and repeated small exchanges could also move pots. The chemistry cannot tell us whether hosts controlled access, whether anyone owed a return gift, or how often families moved with the goods.

## Rechecking 40 fired samples

I compared 20 Ubaid and 20 Coarse Red samples from the published chemistry table. For each held-out sample I predicted the ware with the nearer average chemical profile. All rows bearing its identifier were withheld together. I used the remaining fired samples to scale each element by its standard deviation. A second calculation compared the logarithm of each concentration relative to the sample's geometric mean. That removes a common multiplicative change in concentration.

| Element set | Correct with standardised concentrations | Correct with centred log ratios |
|---|---:|---:|
| 25 positive columns | 37/40 | 34/40 |
| Also remove Pb | 37/40 | 33/40 |
| Also remove Ca, Sr, Ba, Na, P, K and Mg | 38/40 | 32/40 |

I excluded nickel throughout because four values are printed as zero. The smaller sets test sensitivity to the large reported Pb values and to dropping several elements together. These are selected specimens from one site. Correlated sherds, clay preparation, use and burial deposits limit extrapolation. These counts measure recovery of ware labels. They cannot establish geographic origins.

![Distance to the two ware averages. The unfired pot P2 falls below the equal-distance line under both methods.](bahra.png)

Dots show fired samples against full-group averages for display. Crosses show geological samples and the unfired pot P2. Below the diagonal the red ware is closer. With 25 elements P2 is closer to red under both methods, although 34 of 40 held-out fired samples are closer to their own class than P2 is to red in log ratios.

## Where did the clay come from?

The study associates geological samples P4, P5 and P6 with Coarse Red. All three are closer to red in both 25-element comparisons. Yet in log ratios each is farther from the red average than 37 of 40 fired samples are from their respective held-out class averages. Directly comparing P2 to the six geological samples gives a different nearest neighbour depending on the metric.

- Standardised concentrations put P4 first, then P5 and P6.
- Log ratios put P1 first, then P4 and P3. With the reduced 17-element set P3 comes first.

The geological comparison has only six candidates and no distant control deposits. Even a stable nearest match would leave other sources possible. A transport experiment comparing local clay before and after preparation and firing would help distinguish processing effects from geographic differences.

**One inventory ambiguity matters for replication.** Table S3 lists U1 and U10. Table S4 contains two different profiles labelled U10 and no U1. I preserved both rows without assigning either to U1. Dropping both gives 32/38 correct with log ratios, with P2 still closer to red. The printed ware means agree with the extracted columns within .006 concentration units.

This gives a concrete example of specialised local production alongside long-distance exchange in the later Gulf. Bahra supplies no genetic link to the groups in the gradient, and there is a gap of tens of millennia to the proposed Pleistocene hub. The example shows how an economic network could work. Its antiquity remains a separate question.

## Reproduce

Run `sh replay_bahra.sh` here with curl, sha256sum, uv and Lean via elan. The script checks the publisher's [inventory and dates](https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS0003598X25000134/resource/name/S0003598X25000134sup001.docx) and [chemistry](https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS0003598X25000134/resource/name/S0003598X25000134sup002.pdf). [Code](bahra.py) · [Results](bahra.txt) · [Tests](test_bahra.py) · [Lean](Bahra.lean). Lean checks only conditional distance inequalities and the reversal under rounding.
