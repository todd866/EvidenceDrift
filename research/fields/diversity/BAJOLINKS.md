# Which communities were connected by sea?

> **Working analysis · open for review.** AI-assisted audit of published aggregate genetic distances. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Bajo%20connections). Community names identify the samples in this study.

Imagine reconstructing a maritime network from genetic similarity alone. Among three Indonesian Bajo samples, you would draw the closest link between Derawan and Kendari. Look at long stretches of DNA shared by descent and that same link comes last. **The community at the centre of long-segment sharing, Kotabaru, also stands out as the most differentiated of the three against every one of 24 other samples.**

This makes room for a history in which families remain connected across distant settlements while each settlement undergoes its own demographic changes. The authors themselves describe local intermarriage alongside continuing maritime connections. The additional finding here is how consistently Kotabaru stands apart across the published comparison panel and how that affects the ordering.

## Two views of the same three communities

[Kusuma et al. (2017)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5567155/) analyse 18 Derawan and 23 Kotabaru participants from Borneo and 32 Kendari participants from Sulawesi. I reconstructed all 351 distinct pairs in [Table S2, page 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC5567155.1/ejhg201788x2.pdf#page=5). Smaller FST means less differentiation in allele frequencies. All distances below use thousandths.

| Sample | Closest outside the trio | Closest within the trio | Outside samples strictly closer than that inside match |
|---|---|---|---:|
| Derawan | Bugis 10 | Kendari 14 | 6 |
| Kotabaru | Malay 20 | Kendari 22 | 3 |
| Kendari | Bugis 7 | Derawan 14 | 9 |

The authors' nearest-match reading holds. Even demanding a gap greater than one printed step leaves 5, 1 and 8 outside samples respectively. The table establishes genetic proximity within this panel. It cannot say which people shared a harbour.

I also read the first two labelled boxes and their median bars in each panel of [Figure S8, page 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC5567155.1/ejhg201788x1.pdf#page=9). Both Derawan and Kendari rank Kotabaru first. Kotabaru ranks Kendari ahead of Derawan. This agrees with the authors' order for DNA sharing by descent. Longer inherited stretches can survive across recent family connections because recombination has had less time to break them up. Shared founding ancestry can also contribute. The graph cannot identify spouses, direction of travel or a last year of contact.

## How much does a community's general distinctiveness matter?

Kotabaru exceeds Derawan in FST to the same outside sample by 7–13 units, and Kendari by 9–39. The paper also reports more runs of homozygosity in Kotabaru and discusses founder effects. Even a settlement receiving visitors could retain a strong imprint from a small founding population if relatively few families contributed descendants.

Here is a sensitivity check. Suppose each pairwise distance contains an additive contribution from each endpoint. Subtract each endpoint's distance to the same reference R. In the score `d(X,Y) − d(X,R) − d(Y,R)`, those endpoint contributions cancel and R's own contribution is common to every pair. Lower scores rank first. This deliberately changes the question to relative similarity given R. FST need not be additive. A reference with its own ancestry ties can reshape the ranking, and negative scores have no interpretation as distances.

| Pair | Original FST × 1,000 | Score using Bugis | Score using Malay | Score using Temuan |
|---|---:|---:|---:|---:|
| Derawan–Kendari | 14 | −3 | −6 | −37 |
| Kotabaru–Kendari | 22 | −6 | −7 | −36 |
| Derawan–Kotabaru | 25 | −6 | −6 | −36 |

**Both Kotabaru pairs move ahead of Derawan–Kendari for 13 of 24 references.** Eight survive worst-case rounding to the nearest thousandth. Bugis yields a tie between the two leading pairs. Malay puts one ahead and one level. Temuan keeps Derawan–Kendari first. The comparison isolates sensitivity to the reference. It does not recover the whole segment ranking or establish the cause of the differences.

Each comparison cancels a shared term, leaving four printed numbers. Allowing half a unit of rounding per number requires a margin greater than two to guarantee direction. The 24 references share history and reuse the same data. The counts measure sensitivity across this panel. They give no sampling confidence level. Significance against zero for each FST would still leave uncertainty in differences between pairs.

One count remains unresolved. The methods describe 47 saliva samples for the two Borneo communities and give counts summing to 41. The [supplementary sample table](https://pmc-oa-opendata.s3.amazonaws.com/PMC5567155.1/ejhg201788x2.pdf#page=4) and results support the analysed total of 73 including Kendari. Differing collection and analysis counts could explain the six. I could not assign them to a particular exclusion.

## Implication for a history of specialist work

A [crew staying through a change in season](../ecology/HOSTDAYS.md) could teach skills in several ports while raising children in one. If founding families also brought relatives from distant ports, a settlement could be genetically distinctive and strongly linked to those ports at once. In [models of a small diving workforce](../face/ISLANDWORK.md), let the routes of teachers, mates and founders partly overlap. A single migration rate obscures precisely the distinction visible here. Compare inland seasonal networks on the same terms.

These are recent communities with their own histories. The data cannot tell us whether the people connecting them dived, whether a [particular diving-associated variant](../face/BAJAU.md) travelled with them, or how Pleistocene coastal societies were organised.

## Reproduction

Run `sh replay_bajolinks.sh` here with curl, uv and Lean 4.36.0. The [script](replay_bajolinks.sh) checks a pinned PDF digest, reruns the [matrix analysis](bajolinks.py), compares [every reference result](bajolinks.txt), runs [tests](test_bajolinks.py) and checks [Lean](BajoLinks.lean). Lean verifies the rank conditions, rounding implication and sample arithmetic. The segment ranks require separate visual inspection of Figure S8. No individual data were accessed or genotypes reanalysed.
