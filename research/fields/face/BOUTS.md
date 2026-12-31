# Who gets to fight again in a maritime polity?

[Whose violence survives in a lagoon cemetery?](FOREARMS.md)

[Contests and standing](CONTESTS.md) · [Labour and ocean exchange at Lapaha](../ecology/LAPAHA.md)

> **Working reconstruction · open for review.** AI-assisted reading of two historical accounts and an exact enumeration of imagined contest schedules. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Tongan%20contests).

**A ruler could make fighting more central to public life while leaving most people fewer occasions to fight.** Consider a gathering where a few champions represent whole districts. Thousands can learn who stood firm. Now imagine the same districts fielding everyone present. The political message could look similar from the royal seat. A lifetime spent in either world could feel very different to an ordinary household.

Tonga gives us an unusually useful view of the choice. People who could organise provisioning, elaborate performances and interisland travel also made room for public blows to the head. On one later occasion a ruler reportedly turned paired contests into collective combat and then entered the fray himself. Authority could create a fight, limit it and depend on a display of courage in it.

## What the audience saw

In [Cook's third voyage, volume V](https://www.gutenberg.org/files/62095/62095-h/62095-h.htm), I group eight lines mentioning boxing or boxers into five settings during the 1777 visit. Four further matches are headings or contents. The line numbers refer to the [plain text edition](https://www.gutenberg.org/cache/epub/62095/pg62095.txt). They locate mentions, with the surrounding paragraphs supplying context.

| Setting | Lines | What matters for standing and exposure |
|---|---|---|
| Hapaee, V | 8806, 8810 | During a presentation of provisions, a woman conceded within half a minute. The winner drew applause like the men. Two older women separated the next pair after visitors expressed disapproval. |
| Tongataboo, VII | 10251, 10292, 10304 | Cook describes punches mainly aimed at the head, sometimes the sides. Either agreement or concession could end a match. A victory song required a knockdown. He also describes children taking part. |
| After dances, VII | 10444 | Wrestling and boxing went ahead. A man offering a heavy club contest found no taker. |
| Prince's ceremony, IX | 11575 | Wrestling and boxing together took about half an hour before speeches to the prince. |
| Eooa, IX | 11858 | Both sexes boxed. A separate assault on a visiting crewman disrupted the evening. |

Applause after concession and a special song for a more decisive finish could coexist. A visitor might hear the song, miss the social value of a good showing and seriously misread what a young entrant had to gain. Cook inferred little visible shame in defeat. He suspected some opponents deferred to visitors. His own party helped shape the performances he saw. These are selected gatherings, with no count of ordinary days or unique fighters.

[Mariner's account through John Martin, XII, pp. 364–365](https://en.wikisource.org/wiki/An_Account_of_the_Natives_of_the_Tonga_Islands/Chapter_XII) describes a funeral where Finow ordered women into opposing territorial sides, then stopped them. The account treats this scale as extraordinary. When his own side began losing the subsequent men's engagement, he joined it. The reported injuries belong to the collective episode. They cannot supply a rate for ordinary boxing. Finow already held power. His intervention gives us a reason to consider how rank draws people into danger alongside the familiar theory that danger wins rank.

## Hold the number of bouts fixed

Cook describes priority to challenge again for a winning **wrestler**, including choice among challengers. He also saw simultaneous contests and inconclusive endings. We borrow just the priority idea for a thought experiment. Applying it to boxing would be conjecture.

Imagine eight decisive bouts in sequence, two sides with eight available people each. Either side wins independently with equal probability. Each vacant place goes to someone new. Enumerate all 256 sequences. The last row deliberately reverses who stays to isolate the effect of the rule. No historical claim attaches to it.

| Who stays | People appearing | Mean largest number of appearances by one person | Mean largest win count | Mean pairs of appearances by the same person | Mean pairs of losses by the same person |
|---|---:|---:|---:|---:|---:|
| Neither | 16 | 1 | 1 | 0 | 0 |
| Winner | 9 | 4.16 | 3.34 | 12.02 | 0 |
| Loser | 9 | 4.16 | 1 | 12.02 | 6.01 |

A person appearing four times contributes six pairs. With one returning contender, bouts one step apart always share somebody. Each intervening bout halves the probability that person persists. Summing (8 − d)/2^(d − 1) across gaps d from 1 to 7 gives 769/64 shared pairs. If losers stay, half those pairs in expectation are double losses. A departing loser can lose only once even if the contest is grossly uneven. When nobody returns, that holds for both sides.

**The two rules with nine entrants give identical average concentration of appearances and sharply different histories of defeat.** If the important damage comes from absorbing blows throughout an exchange, a champion may accumulate it. If almost all damage comes at a decisive loss, the same champion may escape it repeatedly. A loss need not involve a knockdown. There is no measured injury probability here. Neither schedule follows people across festivals.

## What to carry back to a coast 100,000 years ago

Picture several camps meeting when an exposed reef and a dependable spring make a large gathering affordable. Families who know the passage may host, settle disputes, arrange marriages and decide which quarrels can be fought out publicly. A successful crew could lend its name to a champion. A second history has the same camps, food and journeys, but every prospective crew member must prove himself. A third has families moving between these arrangements as allies arrive or leave. Shells and tools could accumulate in much the same places in all three.

My working preference is to allow seasonal changes in how people compete within a single connected population. The strongest reason is the historical flexibility of participation even within one political setting. The weakest step is carrying that flexibility across the immense gap in time and institutions. Tonga gives no estimate of which arrangement prevailed on an early shore. The [Lapaha material](../ecology/LAPAHA.md) concerns earlier exchange and cannot identify the fighters of 1777.

This changes what would make facial protection consequential. If entry repeatedly falls on particular families, the joint history of skill transmission, partner choice, mobility and injury matters. If nearly everyone enters but can concede early, even widespread boxing might produce little severe trauma. We still need the location and consequence of contact. The head includes many targets, and a brow that shields an eye in one geometry could do little in another. No account here links brow form, reproductive success and blows in the same people. A face alone cannot tell us who governed a gathering.

## Reproduce

Run `sh research/fields/face/replay_bouts.sh` from the repository root with curl, Python 3 and Lean 4.36.0 through elan. [Code and edition SHA-256](bouts.py) · [exact fractions](bouts.txt) · [tests](test_bouts.py) · [Lean](Bouts.lean) · [runner](replay_bouts.sh). The source check locates matching lines. Grouping and interpretation are human-readable editorial judgments. The tests check all eight-bout paths and an independent gap calculation at several lengths. Lean proves the pair increment identity and zero repeated losses conditional on at most one loss per entrant. It does not verify the ethnography or the Python implementation.
