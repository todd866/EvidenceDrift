# Did the chiefs bring more ships to Tonga?

> **Working reconstruction · open for review.** AI-assisted reanalysis of reported stone sources and production areas. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Lapaha%20sourcing). Refits across tombs and comparable household assemblages would be especially useful.

A crew could arrive with fine stone tools as gifts for a funeral. Builders could bring their own adzes, leave chips in a foundation trench and sail home with the tools. Or a chief could have ordered supplies from overseas. In each case a royal tomb could accumulate distant stone. What distinguishes these histories?

**The clearest change on Tongatapu is a turn towards Samoa.** Imported pieces roughly double as a share of the worked stone in the comparison. Set aside the Samoan pieces in both periods and the remaining import share goes from 30% to 25%. A relationship with one supplier region could transform the material record without a general increase in shipping.

## What reached the centres?

I used the source assignments in [Clark and colleagues, pp. 10492–10494](https://openresearch-repository.anu.edu.au/bitstream/1885/74195/2/01_Clark_Stone_tools_from_the_ancient_2014.pdf#page=3). The unit is an adze or flake. I excluded unworked stones throughout, including 22 local grave pebbles at the centres. I kept tentative overseas assignments in the authors' import category.

| Context | Samoa | Other overseas | Within Tonga | Imported share |
|---|---:|---:|---:|---:|
| Ceramic sites, about 800 BC to AD 200 | 2 | 12 | 28 | 14/42 |
| Lapaha and Heketa, chiefly centres | 24 | 5 | 15 | 29/44 |

The early imports mostly point towards Fiji. The later assemblage includes stone from both Fiji and Samoa at the enormous J20 tomb. Several tombs contain Samoan stone. The oldest centre, Heketa, contributes just two worked pieces. Removing both leaves 27 imports among 42 pieces at Lapaha. The long gap before monumental construction around AD 1200–1300 leaves the timing of the change unresolved. The earlier deposits and later building projects also sampled different activities.

Here is a simple way to gauge the change. Multiply only the Samoan count in the early row by 24 and rescale to 44 pieces. That gives **24, 6, 14**. Moving one piece from other overseas to local gives the observed row. I fitted that multiplier to the Samoan share. The remaining check is how well the other two sources retain their relative proportions.

The factor of 24 describes the odds of finding Samoan stone relative to all other stone. It could combine four times the relative availability at the source with six times the relative likelihood of selection, breakage or deposition at the destination. Those numbers are illustrative. The counts cannot divide the change between workshops, transport and use.

## Could a few broken tools do it?

* **Uncertain dates.** The study set aside seven surface finds. Restoring all seven as early worked pieces gives 36 possible allocations among the three columns. Even putting them all in the Samoan column leaves its early share of imports at 9/21, well below 24/29. The fitted multiplier falls to 5.33 in that case.
* **Breakage.** Allow two recovered pieces per original implement. The early sample could represent 14 imported and 14 local tools, the later one 15 imported and 15 local. The apparent doubling can disappear. This requires different patterns of breakage or recovery in the two samples.
* **Different places.** Suppose one original implement cannot contribute fragments to separate contexts. Heketa plus J17, J03, J21 and J20 at Lapaha imply at least five Samoan tools. At most five other imported tools accompany them. For the early sample, Fiji-linked material occurs at four sites, and the study lists only one possible imported unworked stone. Even allowing one site to contribute only that stone leaves at least three other imported tools against at most two Samoan ones. Under these assumptions the Samoan share among imported tools rises from at most 40% to at least 50%. Reuse across sites could defeat this bound. This check uses the retained sample, separately from the surface exercise.

## Who controlled the supply?

[Winterhoff's survey of Tutuila, Table 6.4 and discussion, pp. 197–205](https://scholarsbank.uoregon.edu/bitstreams/cc5c5512-c9ad-4b08-8ff5-8d06d0e6dbcd/download#page=215) helps assess the other end of the route. Five of nine high-production areas received a high rating for spatial association with features or locations that might restrict access. None of five low-production areas did. The temporal ratings agree with the spatial ratings in all 14 rows. Counting them twice would add no new contrast.

Three missed associations among the five low-production areas would reverse the difference. The author describes uneven survey coverage and notes that excavations at two defensive sites above Malaeloa provided no datable material. Removing Malaeloa alone leaves four of eight versus zero of five. Terrain can constrain access without deliberate exclusion. Fortifications could also protect workers or villages. The survey supports taking control of supplies seriously but cannot establish who decided where tools went.

Only eight of the 24 later Samoan pieces are specifically attributed to Tutuila in the Tongan paper. Remove those eight and 21 of 36 pieces remain imports, including 16 assigned to Samoa. An explanation confined to that island's identified output misses most of the Samoan material.

## What kind of power would leave this record?

I favour a history in which specialist producers and politically important gatherings helped concentrate particular tools at a few destinations. The [historical account discussed on p. 10494](https://openresearch-repository.anu.edu.au/bitstream/1885/74195/2/01_Clark_Stone_tools_from_the_ancient_2014.pdf#page=4) documents tribute arriving for a first-fruits ceremony. Its list includes food, mats and fishing materials. Adzes are a conjectured addition. A builder's equipment and a chief's gifts remain viable explanations for the same chips.

For [earlier maritime networks](OBSIDIAN.md), I would distinguish the authority to summon labour, the ability to keep a quarry productive and the right to decide who receives its output. They can belong to different communities. A useful comparison would pair household debris with foundation trenches of the same age and ask whether the Samoan concentration follows particular work or proximity to a ruler. These Tongan counts cannot establish a monopoly, a voyage rate or a Pleistocene institution.

Run `sh research/fields/ecology/replay_lapaha.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_lapaha.sh) checks both PDFs. [Code](lapaha.py) verifies the main-text counts, reads the survey columns and calculates [sensitivity results](lapaha.txt). [Tests](test_lapaha.py) check the reweighting, allocations and survey rows. [Lean](Lapaha.lean) checks conditional inequalities. I could not retrieve the Tongan specimen workbook, so I have not independently reassigned stone sources or linked fragments.
