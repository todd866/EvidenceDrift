# Who could put twenty boats to sea?

> **Working reconstruction · open for review.** AI-assisted reanalysis of published Lamalera counts and a hypothetical launch. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Lamalera%20crews)

A boat can belong to one descent group, carry a crew drawn from several and feed households that supplied nobody on board. That matters for the history of seafaring. A family could pass down a claim on a vessel and still depend on outsiders every time it wanted to use it.

**In a study of 189 regular hunters, the same lineage appeared together about eight times as often as random grouping predicts. Yet 595 of 832 pairs within the crew clusters crossed lineage boundaries.** Both statements describe the same people. The combination makes a strong case for taking recruitment across families seriously even in a maritime economy with inherited claims.

## The season and the sample

[The 1999 field study, pp. 135–145](https://bec.ucla.edu/wp-content/uploads/sites/108/archive/papers/AlvardPaper3.pdf#page=7) recorded 853 hunts on 80 hunting days at Lamalera, Indonesia. The number of boats out ranged from two to twenty. Of 290 participating men, 220 met the pedigree and lineage criteria and 189 of those hunted at least six days. The paper grouped these regulars by how often they went out together. A cluster describes an association over a season. Two members need never have shared a particular trip.

I counted unordered pairs in Table 2, pp. 140–141. A cell of five men contributes ten same-lineage pairs. Adding over cells gives 237. Adding over whole columns gives 832 pairs of all kinds. Among all 17,766 pairs in the sample, 633 share a lineage. Randomly assigning men to fixed cluster sizes would therefore give 832 × 633 / 17,766 = **29.64** same-lineage pairs on average. This is a scale comparison. It ignores boat access, skill, attendance and how the clusters were fitted. The pairs reuse people.

A different lineage can include a mother's or spouse's relatives. The study describes both routes into a crew. Its pedigree analysis in Table 4 gives a useful check. Shared lineage alone accounted for 10.3% of variation in joint participation by its measure. Adding pedigree relatedness brought that to 10.7%. Those percentages answer a different question from the pair counts. Neither establishes that kinship had little influence on recruitment.

## How many berths depend on wider recruitment?

Imagine all 189 regulars available at once, with interchangeable skills and one berth per person. Use eight men per boat, the low end of the reported range. Let any operator choose first from all regulars in its lineage. One lineage serves three boats and has ten men to divide among them. Seventeen others serve one boat each.

| Boats to launch | Fewest seats needed from outside the operating lineage |
|---:|---:|
| 9 | 0 |
| 10 | 1 |
| 15 | 14 |
| 18 | 25 or 27 |
| 20 | 39 or 41 |

The calculation chooses the easiest boats to staff at each fleet size. Even that generous model caps a launch restricted to each operator's own people at nine boats. With unrestricted recruitment all twenty can go. The last row is attainable in this exercise because 47 or 49 regulars belong to lineages without boats, enough to fill every gap. At nine per boat the requirement rises to 52 or 54 outside seats, drawing also on surplus men from other operating groups. At ten, the fleet needs eleven more people than the entire sample.

**This is a constraint on an imagined roster.** The 101 other participants could include people from exactly the lineages short of men. The reported twenty-boat day supplies no count of outsiders that day. Actual recruitment also had to provide specialists such as helmsmen and harpooners.

### Why two answers?

Table 1 names Jafa Langu as operator for boat 13. Table 2 marks Haga Langu. Each contributes two men to that cluster, but the respective totals across all clusters are two and four. The first reading reproduces the text's 140 regulars in operating lineages. I retained both. The 96 men in marked cells measure cluster affiliation. The text reports 92 who most often went with their own lineage's boat. I could not reconcile those counts from the summaries and did not substitute one for the other. The pair result uses neither operator assignment.

## Who ate, who learned and who could leave?

[Fieldwork on sharing](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014574/) distinguishes the initial allocation among crew, corporate members and craftspeople from household decisions about onward gifts. Adults ashore took part in those decisions. Families also traded fish for plant foods. A bad catch could affect both sources of food together. The detailed networks in the two studies cannot be joined here.

For a much earlier shore, I would give more weight to a history in which families could control equipment while competing to attract skilled people. A visitor with another crew willing to take them might stay after a disagreement on better terms. Someone with relatives at several landings could still be effectively tied to one vessel if only its owner would train them. Those histories imply different opportunities to refuse a challenge or enlist allies. The counts establish neither who fought nor who held authority.

This also changes what I would look for around 100,000 years ago. A recurring landing where unrelated households repaired equipment, exchanged food and taught children could sustain complex skills without a permanent town. Seasonal gatherings organised by kin alone could leave similar traces. Lamalera supplies a documented example of overlapping claims on labour and food. It supplies no date for seafaring in Africa, and its crew sizes cannot be projected onto early crossings.

See [inheriting access](HOSTS.md), [training a pilot](PILOTS.md) and [the weeks between tides](TIDES.md).

## Reproduce

Run `sh replay_crews.sh` here with Python 3 and Lean 4.36.0 via elan. The [calculation](crews.py) minimises shortages over allocations of boats to operators. [Tests](test_crews.py) check every fleet size against a second method that sorts the cost of each additional boat. [Output](crews.txt) includes larger crews. [Lean](Crews.lean) checks the full-launch lower bounds given the grouped shortages. The sample, grouping assumptions and historical interpretation remain outside the proof.
