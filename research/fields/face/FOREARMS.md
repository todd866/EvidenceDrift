# Whose violence survives in a lagoon cemetery?

[Public contests in Tonga](BOUTS.md) · [Who could organise maritime labour?](../ecology/LAPAHA.md)

> **Working reanalysis · open for review.** AI-assisted comparison of published aggregates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Atele%20chronology%20and%20coverage). No individual records. Table checks are conditional on the readings below.

**The same broken arms have been asked to tell two very different histories.** Did war accompany the rise of a chiefdom? How did people live with danger once a maritime political order was established? At ‘Atele, beside the Fanga‘uta lagoon on Tongatapu, the second question now has the stronger chronological basis.

## Move the cemetery through time

The [2014 trauma study](https://doi.org/10.1086/676477) investigates violence during political consolidation. Its Table 8 gives 850–700 BP for Tonga. A [2015 diet and mobility study, Table 1](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0123156#pone-0123156-t001) reports five accelerator dates across the same two mounds. The oldest ends of their 95.4% calibrated ranges are 279 and 460 cal BP in one mound and 281, 280 and 284 in the other. Even the earliest reach of the oldest range falls 240 nominal years short of 700. Remove that one determination and the gap grows to 416.

That subtraction illustrates the scale of the revision. The old period label and new calibrated intervals are different kinds of evidence. The [dating discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC4378966/) describes a lagoon reservoir correction and reasons to doubt occupation at the recent extreme of the ranges. Five determinations cannot exclude earlier use, date every injury, or show who lived to see a European ship. A later assemblage leaves the level of violence during political formation open in both directions.

The same study found dietary differences between mounds. Rank, kinship and access to particular foods could all sort people into different burial groups. Assigning everyone in the larger mound chiefly status would settle that question by assumption. Neither the pooled injury counts nor the food differences tell us whether people provisioning a gathering also took the blows.

## Which people could enter the comparison?

I read the [2014 report, pp. 339–343, Tables 3–6 and 8](https://www.academia.edu/16857499/Exploring_Prehistoric_Violence_in_Tonga_Understanding_Skeletal_Trauma_from_a_Biocultural_Perspective_Author_s_Stable) with three separate denominators.

* **People.** Seven of 58 adults had a recorded forearm fracture. All 20 adults of unassigned sex contributed zero counted radii and ulnae. Dropping those 20 alone changes 12.1% to 18.4%. This is about what was available for counting. An uncounted bone could be missing or too incomplete.
* **People with some forearm coverage.** Four affected men and three affected women appear in Table 4. At least 14 of 17 men contributed a left radius and at least 15 of 21 women a left ulna. Thus 29–38 adults contributed at least one counted forearm element. The seven cases represent **18.4–24.1%** of that group. The study could count a damaged fragment on evidence of injury while requiring more of an unaffected bone. Restricting to observable people can therefore enrich the sample for injury.
* **Heads.** Three of 24 adults with enough cranial vault had recorded cranial trauma, including one nasal fracture. Only 15 of the 24 had the reported facial coverage. Nasal preservation was particularly poor. We cannot infer equal chances of finding a nasal injury and a vault depression, or treat the 24 as the same people as the forearm denominator.

The crude ordering actually switches. Seven of 58 falls just below three of 24. Seven of any allowed covered denominator exceeds three of 24. Neither ordering tells us how often a raised arm saved a face. A person may have suffered both injuries years apart.

**A check on the defensive interpretation.** Table 5 gives three fractured right ulnae and one fractured right radius among women. If these are distinct elements per side and Table 4 counts the same three affected women, one woman necessarily contributes both kinds on the right. All three affected women already contribute a right ulna. The male margins also force at least one person with both ulnae affected, consistent with Figure 4. Same-side involvement over a lifetime can still mean separate events. The observation matters because the interpretation of an isolated defensive break depends on the state of the adjacent bone at the time. Confirm the side columns against the typeset table and the event histories before treating all breaks as isolated.

## Is the pattern distinctive?

Table 8 permits a comparison with Hawaiʻi. The series differ in chronology and possibly recovery and scoring. Each entry below counts fractured elements over counted elements.

| Series | Ulna | Radius | Both types pooled | Ulna versus radius fracture odds ratio |
|---|---:|---:|---:|---:|
| ‘Atele | 8/53 | 2/51 | 10/104 | 4.36 |
| Hawaiʻi | 22/406 | 10/476 | 32/882 | 2.67 |

‘Atele has **2.65 times** the observed fraction of fractured forearm elements. Both series show more fractures proportionally in the ulna. How much does that preference differ between series?

1. Within ‘Atele the reported P of .05 is compatible with rounding an upper-tail Fisher probability of .052702. The probability-ordered two-sided value is .092987. The separate cranial comparison of 2/9 versus 1/14 likewise gives the published .332 in the upper tail. This supports a possible reading of the test convention. It cannot establish the original analysis settings.
2. Across series, hold fixed each site's number of fractures and the total of 30 fractured ulnae. Under equal ulna versus radius odds ratios, the common odds factor cancels. For x fractured Tongan ulnae, weight each possible allocation by C(53,x) C(51,10−x) C(406,30−x) C(476,2+x), where C counts combinations. Summing weights no greater than the observed weight and normalising gives **.697**. These counts give little resolution on whether the anatomical preference differs.
3. Both calculations assume independent element outcomes before conditioning. Multiple bones from one person violate the spirit of that assumption. These are reference calculations for the published margins. They supply neither a calibrated person-level test nor evidence of equivalence.

## A history that accommodates the awkward observations

People could have earned applause boxing, guarded against clubs on other occasions, been hurt at work and faced armed conflict during their lifetimes. The 2014 discussion itself distinguishes parrying in club contests from its reported rarity in boxing and keeps warfare possible. Its account of male club participation sits uneasily with using that sport alone to explain three affected women. A general appeal to accidents also has to explain the concentration of distal ulnar injuries. The anatomical descriptions carry information beyond the counts.

My preferred reconstruction allows several kinds of danger within an established maritime society. A gathering could redistribute risk among hosts, visiting competitors and their households. A cemetery might then record those who stayed, survived and were buried nearby more completely than people who left or died elsewhere. That last possibility is unmeasured here. A comparison across burial contexts with dated, jointly observable faces and forearms would change how much weight I give to it.

For a much earlier coast the lesson is chronological as well as anatomical. We might recover a settlement where people had already found ways to contain rivalry, miss the generations that secured access to the shore and project that later arrangement back onto its founders. The same mistake could turn a violent late contest over a landing into a story about how seafaring began. These graves do not establish selection for a projecting brow.

## Reproduce

Run `sh research/fields/face/replay_forearms.sh` from the repository root with Python 3.10+ and Lean 4.36.0 via elan. [Inputs and calculations](forearms.py) · [output](forearms.txt) · [tests](test_forearms.py) · [Lean](Forearms.lean) · [runner](replay_forearms.sh). The tests include a second way to enumerate the conditional distribution. Lean proves the overlap implication and denominator ordering given the stated margins. The transcription, dating model and historical interpretation remain outside those checks.
