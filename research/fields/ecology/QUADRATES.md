# Did the people of a shellfish coast also hunt at a distance?

[Who kept the fire going at Klasies River?](HEARTHS.md)

[What disappears with the wooden shaft?](REFERENCE.md)

> **Working reconstruction · open for review.** AI-assisted analysis of published aggregates and an approximate figure reading. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Klasies%20stone%20points). Individual point measurements linked to fracture observations would be especially useful.

At Klasies River in South Africa, people left shellfish, animal bones and stoneworking debris in a shelter overlooking a changing coastal landscape. A household could have relied on the shore while some members followed game across the plain. Hunters passing through a place used by different shellfish collectors could leave much the same mixture. Both histories make room for skilled hunters on a productive coast.

The [2020 excavation sample, reported in a March 2024 dissertation](https://wiredspace.wits.ac.za/server/api/core/bitstreams/6520d0b8-65be-43a7-99ad-382071b5f6aa/content) strengthens the case for varied tool work in the Silty Black Soils layer (SBLS). **It leaves open how often hunters used distance weapons.** Half of the size classifications fall into proposed ranged categories. At most 16 of the 35 measured points can do so. Even a perfect count of suitable shapes would leave actual use uncertain.

## How many different points?

[Table 20 and Figures 4.11–12, printed pp. 74–75](https://wiredspace.wits.ac.za/server/api/core/bitstreams/6520d0b8-65be-43a7-99ad-382071b5f6aa/content#page=85) compare stone point cross-sectional areas with reference ranges. The study explicitly acknowledges overlap. Its later discussion considers a 50/50 division. I reconstructed what follows if each point is counted once.

* Nine arrow, seven dart and seven javelin matches give 23 entries. A single point can match all three. Every dart match also matches an arrow or a javelin range.
* Fourteen stabbing, eight intermediate and one thrusting match give another 23 entries. These three ranges are disjoint. Treating the intermediate band as evidence of actual hand delivery would go beyond its definition.
* If all 35 measurements have a label, 12 fall exclusively in the ranged set. Between zero and four more can also match stabbing. The 20 possible allocations of counts to overlapping bands give **12–16 distinct ranged-compatible points**. Allowing unlabelled values in gaps widens this to 9–16. The allocations need not be equally plausible.

One way to see the upper limit is to count the 11 excess entries when all points are covered. Seven are already required because the entire dart interval overlaps other ranged bands. At most four remain for overlap with stabbing. The [Lean check](Quadrates.lean) handles gaps too.

**Independent check of the counting, using the same sample.** Figure 4.12 orders the 35 values. In the embedded 759 × 1027 chart I read zero at pixel row 998 and 360 at row 147. The plotted series begins above 17. Ranks 12–16 have centres near rows 857, 804, 802, 783 and 776. Allowing four pixels of combined reading and calibration error leaves 12 below 80 and 14–15 at or below 90, the upper limit of the ranged bands. This tolerance is a sensitivity choice. The plot cannot replace raw measurements.

## Can the fractures settle it?

[Table 21, p. 78](https://wiredspace.wits.ac.za/server/api/core/bitstreams/6520d0b8-65be-43a7-99ad-382071b5f6aa/content#page=89) includes incomplete specimens and describes 45 points. Two have two fractures each. With 18 unfractured, there are 27 fractured points (60%) and 29 fracture entries among 47 rows. Thirteen entries are snaps. Restricting attention illustratively to steps, spin-offs and impact burination leaves 11 entries on 9–11 points. This subset has no assumed diagnostic accuracy. Trampling and other damage remain possible.

The tables do not link those observations to the 35 measurements. Even if the measured points are all in the larger sample, the 18 unfractured positions could accommodate every ranged-compatible point. They could also all fit among the 27 fractured positions. We cannot use the two totals as evidence that the smaller points specifically took impacts. A [comparison using wooden spears](https://doi.org/10.1007/s41982-024-00206-x) gives a separate reason to question how well geometry identifies delivery. It supplies no calibration for these stones.

## What changes when the excavation expands?

The earlier [C1 comparison](ESTUARY.md) covered a small part of SBLS. The later sample covers nine squares. Section 4.5.1 reports 72 pieces with retouch alone and 27 with both retouch and edge damage. That gives 99 with retouch against 891 reported pieces over 20 mm. I would retire any layer-wide inference of absent formal tools from the earlier sample. Different analysts and classification rules could contribute to this change too.

[Tables 2–3, pp. 52–53](https://wiredspace.wits.ac.za/server/api/core/bitstreams/6520d0b8-65be-43a7-99ad-382071b5f6aa/content#page=63) give another check on how much material accumulated.

| Calculation | Pieces per litre |
|---|---:|
| Nine assigned squares, 6,527 pieces over 32.6 L | 200.2 |
| Include nine items without their own volume | 200.5 |
| Omit any one assigned square and its volume | 183.8–224.3 |
| Only the 891 larger pieces over 32.6 L | 27.3 |

The nine rounded rates sum to the displayed 2,403.8. Summing rates gives a different quantity from dividing total count by total litres. The accompanying prose gives 2,453.4 for all sizes and 415.3 for larger pieces. I cannot reproduce either as pooled density. I use Table 3's 6,536 total. Table 2 prints 6,537, while its two size subtotals sum to 6,536. Individual square rates range from 123.4 to 742.5. The highest comes from only 0.8 L. The earlier excavation of C1 gave 291.2 across all sizes and 23.4 for larger pieces. These are separate excavation samples of a named deposit, with no demonstrated equivalence in the time represented.

## What this adds to the history

The [dating study](https://doi.org/10.3389/feart.2022.1001370) puts SBLS at least about 110,000 years back. I would give a coastal camp with a wider range of tasks more weight than I did on the first C1 evidence. I would keep the [large prey and seal evidence](GIANTPREY.md) at its own sampling scale. No point here is linked to a particular carcass.

For the political history, the crucial missing observation is who participated in each activity. A skilled hunter might have defended access to water, shared food at the shore and taken part in [public contests](../face/CONTESTS.md). Those activities could also have fallen to different people. Neither weapon size nor shell abundance establishes the frequency of face-to-face violence. Seafaring, authority over a landing and selection on facial form remain separate questions.

## Replay

Run `sh replay_quadrates.sh` with Python 3.11+ and Lean 4.36.0 via elan. The [script](quadrates.py) uses hand-checked counts and approximate figure coordinates. Source PDF SHA-256 `a79d88aa2adc28cc9476901ba27fdf58bdb041e33bd51afc5674f5b99a66f4a0`. The [runner](replay_quadrates.sh) checks [output](quadrates.txt), [five tests](test_quadrates.py) and the bounds. These verify the calculations given the transcription.
