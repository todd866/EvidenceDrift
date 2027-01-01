# How much of a food network can disappear from view?

> **Working analysis · open for review.** AI-assisted comparison of two lists in a 2018 report. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Bowhead%20destinations). The lists differ in time span, sources and geographic coverage.

If we knew only the places named by whaling crews, **we would see 19 of 61 non-whaling communities with reported bowhead use. Those 19 places account for 87% of the estimated households using bowhead across the 61.** A reconstruction could capture much of the activity by one measure while missing most of its geographic spread.

Imagine a settlement that receives a small share at a feast and sends part of it farther inland. A visitor might describe where the feast took place. A survey might record use at the distant end. The links between them could remain undocumented. In a much older coastal record a large processing site might survive while evidence of small transfers disappears. The reverse is possible too if the landing is now underwater.

## Reading the two lists

[Stephen R. Braund & Associates, report to the Alaska Eskimo Whaling Commission (2018), pp. 50–54](https://www.north-slope.org/wp-content/uploads/2022/03/Braund_AEWC16_Bowhead_Sharing_Report_5-23-18.pdf#page=56) assembled two different accounts of bowhead whale distribution.

* Table 15 combines household use surveys from the 1980s through the 2010s with 2010 census counts. It extrapolates average use rates over time. Its 61 communities have positive estimated household use. Each row represents a place, even when the estimate is less than one household.
* Table 16 lists 63 Alaska destinations reported by captains and crew members from seven communities for their most recent active whaling year. The report describes a nonrepresentative sample and limited information about subsequent transfers. I removed ten destinations belonging to the eleven whaling communities identified in the report, treating Diomede as Little Diomede. This leaves 53 names.
* Matching names after joining wrapped lines gives 19 shared places, 42 found only in the use list and 34 only in the destination list. Some large destinations, including Anchorage and Fairbanks, had no household-use estimate available. **The union of 95 names spans many years.** We cannot count active routes in a single year from it.

I left Kalskag unmatched because the other list distinguishes Upper and Lower Kalskag. Assigning it to either increases the overlap to 20 and changes the household share by less than 0.2 percentage points. The printed household estimates sum to 1,259.8 against a total of 1,256. Rounding could account for this. I used the row sum throughout. Allowing every row to move by half a household in the direction least favourable to the matches still gives 85.5% coverage.

## How much depends on one place?

I used [Table 14, printed p. 43](https://www.north-slope.org/wp-content/uploads/2022/03/Braund_AEWC16_Bowhead_Sharing_Report_5-23-18.pdf#page=49) for regions. The report groups the North Slope, Northwest Arctic and Seward Peninsula together in its discussion of whaling regions. In assigning regions only, I associated Kodiak City with Kodiak and Mentasta Pass with Mentasta Lake. The latter is a provisional regional assignment. Neither changes the direct name match between Tables 15 and 16.

| Use-list places | Shared places | Estimated using households in shared places / all listed | Share |
|---|---:|---:|---:|
| All | 19 of 61 | 1,097 / 1,259.8 | 87.1% |
| Three northern regions | 13 of 13 | 897 / 897 | 100% |
| Remaining regions | 6 of 48 | 200 / 362.8 | 55.1% |
| Remaining regions without Bethel | 5 of 47 | 48 / 210.8 | 22.8% |

Bethel has an estimated use rate of only 8%, but 1,896 households. Its estimated 152 using households alone supply 76% of the matched total outside the three northern regions. With other estimates fixed, the majority there depends on Bethel contributing at least 114.8. Across all regions removing the five largest matches still leaves 60.8% coverage. Removing ten leaves 36.4%.

## Are the matches concentrated even within regions?

Hold fixed how many Table 15 places in each region appear in Table 16. Give each possible placement of those matches equal weight. Only four regions permit any rearrangement. Bristol Bay has one match among three places, Kodiak two among three, Western Interior two among fourteen and Yukon-Kuskokwim Delta one among eleven. I enumerated all 3 × 3 × 91 × 11 = 9,009 placements by combining regional totals.

| Quantity summed over matched places | Observed | Mean across placements | Placements reaching observed |
|---|---:|---:|---:|
| All households | 6,323 | 4,033 | 251 |
| Use percentages, each place weighted equally | 512 points | 495 points | 349 |
| Estimated households using bowhead | 1,097 | 940 | 13 |

After removing Bethel, 13 of 819 placements still reach the observed estimated household total. Combining Western Interior and Yukon-Kuskokwim Delta instead gives 22 of 20,700 with Bethel included. This benchmark describes concentration. Interviewees had reasons to name particular destinations. Travel connections, family ties and survey coverage all affect inclusion, so these fractions cannot be read as probabilities of deliberate targeting.

## What this adds to the coastal history

The [Wainwright household analysis](WHALESHARES.md) shows that households outside the hunt could participate in distribution. This comparison shows how a record centred on crews could preserve many of the largest destinations while overlooking smaller ones. Neither establishes that the same households received whale products from the people interviewed. A reported place of use does not measure portions eaten, residence at a landing, kinship or responsibility for the hunt.

For a reconstruction around 100,000 years ago, I would allow a few places to concentrate harvests and teaching while occasional visitors connected them to a wider set of camps. Modern Alaska has aircraft, cargo services, storage and institutions with their own histories. Transferring its percentages or distances into the Pleistocene would require assumptions these data cannot support.

## Reproduce

Run `sh replay_whalereach.sh` here with curl, uv and Lean 4.36.0 via elan. The [calculation](whalereach.py) checks the PDF hash, extracts the tables and counts placements using integer tenths. [Output](whalereach.txt) · [Extraction and enumeration tests](test_whalereach.py) · [Lean checks of the rounding bound and Bethel threshold](WhaleReach.lean). The proof assumes the aggregate inputs.
