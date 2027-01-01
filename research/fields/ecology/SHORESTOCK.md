# When the party bringing water has none to spare

> **Working reconstruction · open for review.** AI-assisted simulation on the Témara coast. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Temara%20meeting%20plans). Water stocks and the timing of warnings are hypothetical.

A family promises water to two groups at different beaches. A spring fails before departure. Can everyone still meet if the other families change what they carry? Or does someone have to tell them to go to a different beach?

**With two rations per party for a sequence of shore meetings, 52 of 88 landscape variants allow a connected chain despite the loss of any one party's stock. Only 12 allow the meeting places and participants to remain fixed.** The extra flexibility comes from arranging where and with whom to meet. The calculation assumes that anyone who needs to change plans learns of the change in time.

## Stop replenishing after every trip

The [earlier calculation](SHORECARRY.md) allowed up to two rations on each trip and replenishment between trips. Here each of four parties has a single stock for the whole sequence. Each attending party consumes one ration at each meeting. Everyone can walk up to five kilometres one way from their own base. Carrying any of the meeting water limits the walk to three kilometres. Travel water is separate. A failed supplier still attends, carrying none. There is no caching or transfer of unused supplies to later meetings.

| What can change before departure? | Two rations per party | Four rations per party |
|---|---:|---:|
| No loss, each supplies itself | 12 | 12 |
| No loss, sharing allowed | 75 | 80 |
| Any single loss, change meetings and loads | 52 | 52 |
| Any single loss, change loads at fixed meetings | 12 | 12 |
| Any single loss, keep meetings and all unaffected loads fixed | 0 | 12 |

These are counts across eleven central sea levels from 105 to 95 thousand years ago, two terrain resolutions, two coordinate sets and two shoreline triangulations. They describe sensitivity to related map choices. All meetings here are within one kilometre of the reconstructed sea. Widen that band to two kilometres and all 88 variants withstand a single loss with replanning and two rations apiece. Even with fixed meetings, 74 then work if loads can change.

With replenishment, 80 narrow-band variants worked without a loss. Limiting stock to two therefore costs five connections across the 88 variants. The larger change comes when one source can fail. The vulnerable points differ. Losing only El Mnasra leaves 52 variants, losing only Contrebandiers leaves 66, losing El Harhoura 2 leaves 57 and losing Dar es-Soltan leaves 59.

## How many fallback plans?

A plan specifies the meetings, attendance and each party's whole-ration loads. If a stock fails, its owner brings zero. A plan can cover more than one failure if the remaining loads suffice in each case. With two rations each, 37 variants need two plans to cover all single losses and 15 need three. The other 36 have at least one failure that no plan can handle. With four rations each, 12 need just one plan and 40 need two. The extra water can simplify coordination even when it brings no additional places within reach.

Consider the 103-thousand-year central estimate on the fine grid, using excavation coordinates and the first shoreline triangulation. Write C for Contrebandiers, M for El Mnasra, H for El Harhoura 2 and D for the Dar es-Soltan locality. Here are three possible instructions with two rations each. An arrow means the first party brings both rations for a meeting with the second.

| Whose stock failed? | Meetings |
|---|---|
| C or M | C and M meet where either can carry, each bringing two if available. H → M and D → H. |
| H | C → H, M → C and D → H. |
| D | C → H, M → C and H → D. |

In this example the H–D meeting must move depending on who can carry. Independent enumeration gives only five nonempty sets of failures that one instruction can cover, the four individual cases and the combined C-or-M case. Thus two instructions cannot suffice. A shared observation, a familiar routine or a messenger could select a plan. The count assumes coordination is available without charging for arranging it. It cannot date language or show that these meetings occurred.

[A comparison with inland meeting strips](SHOREBANDS.md) asks whether the benefit of replanning is specific to the water’s edge.

## How the check works

Any connected chain can be reduced to at most three meetings. Start with one locality, repeatedly add a meeting that reaches at least one new locality and discard the rest. Dropping meetings saves stock. For each attendance group the code keeps the largest feasible sets of carriers at a single cell, allowing any eligible party to carry zero. It enumerates whole-ration allocations, adds loads across meetings and finds the smallest set of plans covering all four single failures. Dividing a ration into smaller portions could change the reserve calculation.

Run `sh replay_shorestock.sh` here with curl, uv and Lean 4.36.0. [Replay](replay_shorestock.sh) verifies [ETOPO](https://doi.org/10.25921/fd45-gt74), [sea-level data](https://doi.org/10.25921/rd66-5820) and the [site inventory](https://osf.io/download/g3x6w/). TEMARA_DATA can point to cached files as in the [provisioning study](SHORECARRY.md). [Code](shorestock.py) and [results](shorestock.txt) include alternative walking limits and sea levels. The example uses bits 1, 2, 4 and 8 for C, M, H and D. [Tests](test_shorestock.py) independently grow connected sequences and track remaining stock on small examples. [Lean](ShoreStock.lean) checks only the final counting implication given three mutually incompatible cases.
