# How could a fisherman value independence and take orders at sea?

> **Working reconstruction · open for review.** AI-assisted recount of published aggregate tables. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Galilee%20fishing%20families)

A young person could win a place aboard through relatives, obey a captain during a dangerous crossing and come ashore with enough allies to bargain with a buyer. Ask whether this person lived under a hierarchy and the answer depends on when you ask and whose orders you mean.

In the Rhode Island port of Galilee, **the appeal of independence was already visible among students who had chosen fishing training**. The account also describes extensive discretion for captains over weather decisions and crews, and collective bargaining power through a cooperative. Those arrangements could help sustain each other. The cooperative could give members independence from buyers even when individual crew members had little say offshore.

## Before the first paid job in the trade

In [Poggie and Gersuny, Tables 5.5–5.6](https://repository.library.noaa.gov/view/noaa/43713/noaa_43713_DS1.pdf#page=63), workers described what they got from their jobs and students what they expected. The researchers counted mentions of themes.

| Group | People | Mentions of independence | Sum of all theme counts |
|---|---:|---:|---:|
| Fishermen | 27 | 16 | 68 |
| Textile workers | 29 | 0 | 37 |
| Fishing students | 27 | 19 | 76 |
| Factory students | 34 | 0 | 73 |

I get 68 from the fishing rows where Table 5.5 and the text report 63. I leave the discrepancy unresolved. The independence count is read directly. Total mentions among the two student groups are similar, so a simple tendency for one group to talk more offers little explanation there.

The authors consider occupational selection. Students might have valued autonomy before choosing a course, learned how to describe fishing from relatives, or adopted the language of their instructors. The comparison starts after enrolment. The adult mill interviews took place with company officials present. We have no measure of actual freedom to quit a crew or of who expressed independence by rank. See [sampling](https://repository.library.noaa.gov/view/noaa/43713/noaa_43713_DS1.pdf#page=58), [authority at sea](https://repository.library.noaa.gov/view/noaa/43713/noaa_43713_DS1.pdf#page=17) and [the cooperative](https://repository.library.noaa.gov/view/noaa/43713/noaa_43713_DS1.pdf#page=111).

## Who taught whom?

[Table 6.1](https://repository.library.noaa.gov/view/noaa/43713/noaa_43713_DS1.pdf#page=78) gives 26 mentions. Twelve name a father and six more name other family connections. Five combine growing up around fishing with learning on the job. The remaining three credit self-teaching. The authors read the combined category as implicit paternal involvement. I leave it open. It could also include a first berth with another family.

In Table 6.2, 14 of 30 fishermen had fishing fathers. The sampling description gives 29 fishermen. I use the table's own denominator for that item. Even if the 12 father mentions came from different people among the 30, the overlap with the 14 could mathematically be anywhere from zero to 12. Fathers could teach skills outside their main occupation. There is no linked table.

The comparison depends on what counts as the same work. Only 5 of 27 mill workers had fathers specifically in textiles. Counting the seven fathers in other factories takes that to 12 of 27. The fishing advantage falls from 28.1 to 2.2 percentage points. The narrow question is about keeping a particular trade. The broad one concerns a family connection to factory work. Both leave out the opportunity to find work. [Local textile employment](https://repository.library.noaa.gov/view/noaa/43713/noaa_43713_DS1.pdf#page=31) fell from 953 in 1943 to 278 in 1970. Those job counts cover a different population from the parents and sons.

## A strong preference and an unknown outcome

In [Table 6.7](https://repository.library.noaa.gov/view/noaa/43713/noaa_43713_DS1.pdf#page=84), 12 of 23 fishermen explicitly favoured fishing for sons. One of 21 mill workers wanted sons in the same occupation. The one-sided Fisher tail is 0.000569 (printed 0.0005). It describes a fixed-margin comparison in a small, deliberately selected sample.

Nine fishermen and twelve mill workers left the decision to their sons. Consider a hypothetical assignment of these answers to the same occupation or another. Hold all explicit answers fixed. At any common rate of following the father among those free to decide, the fishing advantage remains at least 29.4 points. Allow different rates and honour two explicit factory exclusions in the footnote. Only one integer assignment erases the advantage. All ten remaining mill cases follow and no undecided fishing case does. This checks how much the coding matters. Actual sons could also disregard explicit parental wishes.

Now imagine 30 fishing sons, of whom 14 have fishing fathers, in a population with one adult son per father. With 15 fishing fathers in the whole population, 93% of their sons fish. With 60, only 23% do. Both fit the same observed origin mix. In general the forward rate equals the observed origin fraction times the ratio of sons in the trade to fathers in the trade. For the two narrow Table 6.2 fractions, equal forward rates require fishing's growth factor to be 25/63 of the mill's. The study lacks the relevant population denominators. These examples cannot calibrate [the recruitment simulation](APPRENTICES.md).

## Back to an older shore

A crew under orders during a crossing could disperse among relatives after landing. When the shore moved, a person who knew several pilots could leave a difficult captain. A family that controlled all replacement boats could make temporary authority last through the year. [Who could refuse a landing owner?](WORLDS.md) and [Who could watch a pilot?](PILOTS.md) explore these possibilities.

This changes what to ask about violence. A captain could suppress fights on board while competition for the next berth remained intense ashore. Concentrated command, valued independence and recurring contests can belong to the same political history. The survey measured neither violence nor ancient institutions. It gives a reason to reconstruct where command ended, who had alternatives and when a child could first participate.

## Reproduce

Run `sh replay_teachers.sh` with Python 3.11+ and Lean 4.36.0 via elan. The [code](teachers.py) uses hand-checked counts from the [NOAA scan](https://repository.library.noaa.gov/view/noaa/43713) (PDF SHA-256 `94d92734392046562b1941a572cb6ef52b8c16ca46491480d47106acfa44eb9f`). [Results](teachers.txt), [tests](test_teachers.py) and [runner](replay_teachers.sh) are included. [Lean](Teachers.lean) checks the conditional choice bounds and the forward-rate comparison. It cannot verify the transcription or the interpretation of answers.
