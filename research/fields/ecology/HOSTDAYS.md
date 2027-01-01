# Who can afford to wait for the wind to turn?

> **Working analysis · open for review.** AI-assisted historical research only. Unsuitable for navigation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Waiting%20for%20a%20return).

A crew that spends three months away could be stranded, working a second seasonal harvest, or becoming members of another household. Those possibilities change what the crew learns, who benefits from the trip and whether anyone wants to go home. They could leave much the same trace at the point of departure.

There is a historical example of several of these processes operating together. The [Australian National Maritime Museum](https://www.sea.museum/en/learn/resource/navigators/macassans/where-did-they-go) describes Macassan trepang crews living in seasonal settlements in northern Australia for months before sailing back with changed winds. Some Yolngu travellers subsequently stayed and formed families around Makassar. That history illustrates how work, kinship and a seasonal crossing can change one another. It supplies no dates, routes or institutions for Pleistocene voyagers.

## A local observation has a different value in a different season

I used one modern weather record to ask what a remembered season and a daily observation could achieve together. The score counts dates with winds pointing along both hypothetical legs. **The same simple observation that performed poorly on its own worked well when people could wait for a particular week.** That conclusion is sensitive to the duration and strength required.

For two-day legs, 82 of 91 starting dates had a positive average outward wind component. The table counts how often the return component was positive among those 82. Waiting starts after the outward leg.

| Maximum days away after first leg | Learned delay | Fixed delay | First local cue | Any opportunity in hindsight |
|---:|---:|---:|---:|---:|
|7|3|5|7|10|
|30|27|13|5|40|
|90|87|74|19|82|
|180|125|77|19|82|

An immediate reversal scored zero. Under the 90-day limit the first cue came after 25.38 days on average, counting compulsory departures at the deadline. The fixed delay did better in ten years and tied in three. **Combining them** by looking for the cue only during days 84–90 scored 79 of 82, with a mean delay of 84.59 days. It gained eight dates and lost three against the fixed delay. With four-day legs it gained one and lost two, scoring 85 of 87 against 86. There is little reason here to insist on a unique best rule.

| Minimum component on each two-day leg, m/s | Eligible outward | Fixed day 87 | Combined | Years with at least one fixed pair / years eligible |
|---:|---:|---:|---:|---:|
|>0|82|74|79|13/13|
|>1|66|36|35|11/12|
|>2|47|7|9|5/11|

These are illustrative cutoffs. The denominator changes with each one. The seven starts per year overlap. Dropping one year at a time gives 89.33–93.33% for the fixed positive-sign score, a sensitivity range with no claim of independent trials. Delays of 60, 75 and 90 days scored 47, 63 and 73 of 82. Moving the return point half a degree east gave 72 of 82 at 87 days. Moving west produced identical northward wind data, so it adds no replication.

## What was the time away worth?

Give one paired sign a value of one and charge each of the 82 eligible cases the same net daily cost. Waiting 87 instead of 27 days adds 61 pairs for 4,920 extra days. The longer wait wins below 61/4,920 units per day. [Lean](HostDays.lean) checks the strict comparison in integer millionths and the minimum number of years implied by 74 pairs at seven starts per year. Both proofs assume their inputs. Neither estimates historical costs.

This calculation makes the missing history consequential. Local work could cover provisions. A household at home might still lose a carer at a critical time. Repeated stays could create obligations that make the next visit cheaper, while a productive stay might encourage settlement and interrupt news to the original community. The people who return with information, those who have children locally and those who move [objects](OBSIDIAN.md) need only partly overlap. A specialist crew could thus extend the range of an entire community without everyone acquiring the same skills. An inland seasonal aggregation could support the same division of labour. To reconstruct [return networks](RETURN.md), look for seasonal work and repeated residence alongside material transfers wherever preservation permits.

## How to reproduce it

From this directory run `sh replay_hostdays.sh`. The [script](replay_hostdays.sh) fetches public inputs, compares [results including the vector digest](hostdays.txt), runs [tests](test_hostdays.py) and checks Lean. See [analysis](hostdays.py) and [input validation](windweek.py). Requires curl, uv and Lean 4.36.0.

* [Bird et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6579762/) [Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6579762.1/41598_2019_42946_MOESM2_ESM.pdf) gives Site 8 at 2.75° S, 129.65° E, heading north, September 1–7. I selected this case after seeing [its distinctive calendar result and duration ambiguity](WINDWEEK.md). I use both two and four days per leg. This is exploratory.
* I placed a hypothetical return point 0.81° north, about 90 km, without assuming land there. Average daily [NASA POWER MERRA-2](https://power.larc.nasa.gov/docs/methodology/data/sources_meteorology/) 10 m wind along each heading at its own starting point over the full leg, reversing direction to south for the return. The outward filter uses hindsight. It defines a common comparison set.
* For each duration and budget separately, score each delay from zero through the limit by the fraction of all 91 starts in 1994–2006 with positive return component. Take the middle delay of the highest scoring seven consecutive delays, earliest tie. Freeze it for 2009–2021. The stricter cutoffs retain the same week.
* The cue uses the preceding day's component at the return point above the cutoff, taking the first qualifying day or the last allowed day by default. At zero delay this assumes access to local experience from before arrival. The combined rule uses the same procedure inside the learned week. The hindsight column checks the whole allowed interval for any positive return average.

No winds along the route, currents, waves, vessels, landfalls or ancient climates are simulated. The signs are neither necessary nor sufficient for passage. This exercise cannot establish a voyage, a genetic exchange or a coastal origin for human complexity.
