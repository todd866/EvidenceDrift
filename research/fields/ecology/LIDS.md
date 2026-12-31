# Who did the work after the tide turned?

[Who could afford to stay by the sea between good tides?](TIDES.md)

> **Working reconstruction · open for review.** AI-assisted comparison of experimental batches and archaeological summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Klasies%20processing). This analysis uses published totals. The household below is imagined.

At Klasies River around 100,000 years ago, imagine a party returning from the rocks. They have a short window to collect food and a much longer job getting it ready to eat. Some people know where to go in rough water. Others have fuel ready and can show a child how to release the meat. The next party to arrive can use the fire, but only if someone has tended it.

One household could do all of this. Several could also cooperate, making access to a skilled collector, a hearth or a share of the catch depend on obligations formed months before. The same pile of shells could be left by either arrangement. **The strongest reason to put coordination into this reconstruction is how much work can remain when the collecting is over.**

## Two clocks on a shellfish trip

[Holmes's Wits dissertation](https://wiredspace.wits.ac.za/items/60715d3e-f4d0-49b5-9a48-d7546ad06141/full) compares the hard lids of marine snails (*Turbo sarmaticus* opercula) from the Klasies Shell Midden One layer with a modern experiment at Jongensfontein. Two participants collected several species. The design assigned each participant 30 snails per day, 15 for extraction before cooking and 15 for extraction after cooking. They shared a fire. These are sums of the two participants' recorded minutes from [Appendix 1A, printed pp. 86–87](https://wiredspace.wits.ac.za/server/api/core/bitstreams/516f00c4-ee58-4f71-be9a-14ed4993e5b6/content#page=104).

| Day and tools | Collection, mixed catch | Extraction before cooking | Cooked processing including time on fire | Of which cooking |
|---|---:|---:|---:|---:|
| 1, stone | 185 | 184 | 184 | 71 |
| 2, wood | 71 | 75 | 179 | 92 |
| 3, bone | 85 | 89 | 184 | 29 |

On the second day the recorded collection times were 25 and 46 minutes. Processing just the uncooked half of the snails took 30 and 45 minutes. This makes a party returning to a waiting crew worth considering. The experiment included research measurements, the mixed catch had quotas and the processing protocol imposed an order. Shared fire time can overlap with other work. Adding the columns would not give the length of a trip, a labour budget for ancient people or a caloric return.

The first day had rougher water. Tool material changed with day, and the participants changed how they positioned the animal. The same people could therefore leave different damage patterns as they learnt a technique. There is no clean ranking of stone, wood and bone here.

## What survives when we lose the details of six batches?

In [Tables 5.6–5.7, printed pp. 59–60](https://wiredspace.wits.ac.za/server/api/core/bitstreams/516f00c4-ee58-4f71-be9a-14ed4993e5b6/content#page=77), 68 lids from raw extraction and 13 from cooked extraction have percussion marks. With six batches of 15 per condition, the difference is 55. Each participant on any day could contribute at most 15 to that difference. **At least four of six participant-days must favour more marks before cooking.** All six could. The four could be concentrated on two days.

The denominator matters. Table 5.6 lists 13 marked and 47 unmarked cooked lids, accounting for 60. The methods imply 90, and Appendix 1B Table 8 gives 81 marked and 99 unmarked across both methods. Table 5.7 gives 74 notches across the two methods, while Appendix 1B Table 9 and Figure 5.8 give 72. I use the planned batches as a conditional reconstruction. Removing two notches in any split between methods still gives four to six paired differences in the same direction. If there were only 60 comparable cooked observations, the equal-batch argument needs the missing records.

## The ancient lids resist a simple recipe

| Processing | Pits | Notches | Pits among marked lids |
|---|---:|---:|---:|
| Before cooking | 5 | 63 | 7.4% |
| After cooking | 2 | 11 | 15.4% |
| Klasies SMONE | 14 | 20 | 41.2% |

Take the experimental rates literally for a moment. Using 90 lids per arm, the overall archaeological mark frequency of 34/189 fits a mixture with about 6% extracted before cooking. Using the printed cooked subtotal of 60 instead puts the ancient frequency below both experimental rates.

The types of marks give a stronger warning. Any mixture of the two experimental profiles must have a pit share among marks between the two source shares. Even allocating both disputed notches to the cooked arm and removing them raises its share only to 18.2%. **No mixture of those exact profiles reproduces 41.2%.** The implied 6% is unreliable.

That arithmetic leaves real uncertainty about the process. The cooked comparison includes only 13 marked lids. A one-sided Fisher comparison of pit shares with the ancient sample gives 0.090 against cooked and 0.000081 against raw, assuming independent lids. The work was clustered by person and day. These are descriptive checks. If only differential survival changed the pit-to-notch ratio, pits would need 3.85 times the relative retention of notches for an all-cooked source or 8.82 times for an all-raw source using Table 5.7. Neither ratio was measured. Different handling, later damage or recognition of marks could also change the mix. The dissertation discusses post-depositional alteration and reports similarities in where marks occur. Those observations still matter even if a processing percentage cannot be recovered.

## From collecting days to seasons

The separate [seasonal study](SEASONS.md) places six, twelve and twelve sampled lids in three Klasies contexts. All three cover four seasons. If a trip falls within one season and contributes at most three sampled lids, the seasonal counts require at least four, five and six trips respectively. Allow eight sampled lids per trip and four trips suffice in each context. The modern quota illustrates why several lids might travel together. It supplies no estimate of how many survive to be sampled. These seasonal samples have not been matched to the SMONE mark records.

I would reconstruct repeated knowledge of the shore and a substantial job after collection. A seasonal inland party could bring that knowledge back each year. A coastal household could also receive successive visitors and keep the fire going. The important political difference is who could count on being fed when rough water cut a trip short. Establishing that would require evidence about sharing, access and occupation duration beyond a seasonal tally or a processing mark. The [Neanderthal coastal record](BRAVA.md) deserves the same distinction between reliable use of a shore and a particular social arrangement.

## Reproduce

Run `sh replay_lids.sh` here with Python 3.10+ and Lean via elan. The [replay](replay_lids.sh) checks [output](lids.txt), [tests](test_lids.py) and [Lean arithmetic](Lids.lean). [Python](lids.py) uses hand-entered aggregates from the linked documents. It enumerates feasible paired batch totals, computes exact conditional tails and divides each seasonal count by the assumed cap, rounding up separately. Lean checks the necessary batch inequality and the limits of fixed mark profiles. It cannot certify the coding or identify ancient behaviour.
