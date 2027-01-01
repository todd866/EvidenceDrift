# How firmly can we put people at an Arabian lake 55,000 years ago?

> **Working reanalysis · open for review.** AI-assisted comparison of luminescence bounds and stone tools. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=KAM%204%20lakes). A direct age for the South Lake sediments or refits connecting flakes to individual cores would be particularly useful.

[How well is the Yemeni foothill occupation dated?](SURDUD.md)

**I would include seasonal opportunities in the northern Arabian interior in a reconstruction of the 70–45 ka population hub. I would give little weight to KAM 4 as an independent date for a dispersal at 55 ka.** The site preserves a real contrast in stoneworking. The proposed age depends partly on interpreting that contrast.

At Khall Amayshan 4 in the Nefud Desert, dunes helped preserve evidence of separate lakes and repeated visits. [Groucutt and colleagues](https://www.nature.com/articles/s41586-021-03863-y) explicitly flag uncertainty over the final phase. An inland lake could draw people and animals together when water was scarce elsewhere. Families who knew the water sources could connect other groups without the lake supporting a permanent settlement. The evidence here cannot establish the season of visits, who controlled access, or whether the visitors also used the coast.

## Which lake was dated?

The [supplement](https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-021-03863-y/MediaObjects/41586_2021_3863_MOESM1_ESM.pdf) links assemblage D to Southeast Lake and E to South Lake in Table 9 and the detailed stone tool account. I follow those labels. The article's dating discussion reverses the proposed climate stages relative to its artefact discussion. Tables 6 and 7 also disagree about two sand samples.

| Sample | Table 6 | Table 7 | Sand age in thousands of years |
|---|---|---|---:|
| PD7 | South | Southeast | 168 ± 12 |
| PD8 | South | Southeast | 142 ± 13 |

The detailed dating account assigns both to South Lake. **Both label versions put the sand underneath the lake deposit.** A much older sand layer supplies an upper bound on the age of the lake. The direct 143 ± 10 ka wetland measurement PD10 belongs to a third deposit, Southwest Lake.

Even accepting the South attribution, the bounds discriminate poorly between plausible later periods. Treat each sand age as an independent normal draw with the printed uncertainty as one standard deviation. Both are older than a proposed lake at 55 ka in effectively all draws, at 90 ka in 99.997%, and at 125 ka in 90.4%. This measures compatibility with stratigraphic order. It supplies no probability distribution for lake formation. The sediment character and regional humidity history add evidence beyond this calculation.

## How different are the tools?

A knapper removes flakes from a prepared stone core. The marks left by earlier removals on a flake can record how the knapper directed a blow. Scars converging from one direction can indicate production of pointed flakes. Centripetal scars run inward from several sides. A discarded core records the end of a sequence and may have changed shape during use.

| Assemblage | Convergent scars from one direction on complete Levallois flakes | Centripetal scars on those flakes | Centripetal Levallois cores among all cores |
|---|---:|---:|---:|
| KAM 4 D | 3/39 | 29/39 | 31/44 |
| KAM 4 E | 7/14 | 5/14 | 12/19 |
| Jebel Umm Sanman 1 | 2/36 | 30/36 | 38/65 |

I combined preferential and recurrent centripetal core rows in Tables 19 and 23. Table 24 counts complete Levallois flakes, a subset of the 464 flakes in D and 173 in E. The narrative describes 15 complete pieces and 47% convergent in E. Seven of 15 fits that description. Using 15 instead of 14 lowers the E versus D odds ratio from 12 to 10.5.

**Dependence matters more than that one piece.** Treating each flake as independent, the two-sided Fisher comparison gives .0017 for 7/14 versus 3/39. If the seven convergent pieces in E instead represent three independent episodes, and every other piece is independent, the illustrative comparison gives .090. This deliberately asymmetric stress test is not a reconstruction of actual knapping episodes. The study reports some refits but lacks a comprehensive sequence reconstruction.

A different sensitivity test asks how much selective removal would erase the observed contrast. If we can add only other flakes to E and convergent flakes to D, the minimum is 22 additions. Seven more in E and 15 in D give 7/21 and 18/54, both one third. This is a sharp bound for that particular rule. It cannot show that people transported these pieces. Different tasks, raw material, recycling, recovery and teaching could each contribute.

## Implications for the hub

[Wadi Surdud in Yemen](https://pubmed.ncbi.nlm.nih.gov/22766480/) supplies separate evidence of activity around 55 ka in foothills connecting highlands and coastal plain. [Buhais in southeastern Arabia](BUHAIS.md) offers another comparison with its own dating uncertainty. At KAM 4, using tool resemblance to propose a date and then counting the date as independent confirmation of simultaneous movements would overstate the case. Similar tools also cannot identify the makers as Neanderthals or modern humans.

The wider [Southwest Asian network](OOAHUB.md) could have included inland refuges, short-lived meeting places and persistent maritime access. A genetic expansion, a wet interval and the spread of a learned technique could follow different routes and schedules. The key missing link here is a securely dated association between the water and the particular technology.

## Reproduce

Run `sh replay_kamwater.sh` with curl, sha256sum, uv and Lean via elan. The script verifies the publisher PDF and checks the table entries. [Code](kamwater.py) · [Results](kamwater.txt) · [Tests](test_kamwater.py) · [Lean](KamWater.lean). Lean verifies the minimum under the specified addition rule and an equality example. It makes no claim about ancient behaviour.
