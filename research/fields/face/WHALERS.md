# Which sailors would survive a requirement for dates?

> **Working reconstruction · open for review.** AI-assisted reanalysis of an archaeological appendix. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Likneset%20collarbones). Particularly useful would be an inventory of observable ligament attachments on each side.

A future historian might reasonably insist on a direct date before connecting a sailor's skeleton to a change in the organisation of whaling. At Likneset, Svalbard, that rule would keep six of nineteen examined skeletons and lose **all five reported cases of a particular collarbone change**. The resulting history would miss the very observation that prompted a question about specialised work.

[Loktu and Brødholt (2026)](https://doi.org/10.1371/journal.pone.0347033) describe a seventeenth- and eighteenth-century maritime workforce. They report widespread skeletal changes associated with demanding work, two individuals with healed fractures and no clear fractures at death. They also report five cases of changes where a ligament joins the collarbone to the first rib. Repeated loading of the upper limb is one possible explanation. Neither paddling nor fighting can be diagnosed from this attachment. Fracture counts also miss soft-tissue injuries and people who died elsewhere.

## The pattern follows the recovery of the evidence

I counted explicit references to the costoclavicular ligament in the musculoskeletal descriptions in [Appendix B](https://pmc-oa-opendata.s3.amazonaws.com/PMC13189349.1/pone.0347033.s002.xlsx). Searching for the authors' alternative label for the feature and checking their separate summaries selected exactly the same five reports. The years below are **excavation years**. They cannot establish the order in which the sailors lived.

| Excavated | Examined | Marker described | Clavicle mentioned | Radiocarbon entry |
|---|---:|---:|---:|---:|
| 1985 | 6 | 3 | 6 | 0 |
| 1986 | 2 | 2 | 2 | 0 |
| 1989 | 4 | 0 | 3 | 0 |
| 1990 | 1 | 0 | 1 | 0 |
| 2016 | 3 | 0 | 0 | 3 |
| 2019 | 3 | 0 | 2 | 3 |

The first four campaigns sampled the erosion-exposed area, as did 2016. The 2019 graves came from the more stable central area. Restricting the sample to the dated graves thus changes both the recovery history and the mix of burial locations. The study reassessed the material under a common framework. An unmentioned attachment remains ambiguous even with common criteria.

Mean estimated stature was 173.26 cm, reproducing the published 173.3 after rounding. It was 172.42 cm among the five and 173.56 cm among the other fourteen. The five were hardly a conspicuously tall subset. With estimation error, only five observations and no comparison to applicants who stayed ashore, this tells us little about selection for strength at hiring.

## How unusual is the concentration?

I noticed the split after seeing the years. To allow for choosing a boundary, I examined every split between excavation years in either direction. At each split after i of n observations, count the x marker reports so far, out of m in total. The score is the largest absolute value of n × x − m × i. Enumerate every allocation of m labels to n reports, preserving the campaign sizes.

| Reports included | Allocations scoring at least as high | Fraction |
|---|---:|---:|
| All examined | 77 / 11,628 | 0.66% |
| Only descriptions mentioning the clavicle | 112 / 2,002 | 5.59% |
| First excavation phase, 1985–1990 | 107 / 1,287 | 8.31% |
| First phase and clavicle mentioned | 68 / 792 | 8.59% |

For the full set the observed score is 55. The only ways to reach it are to put all five labels in the first eight reports or all five in the last seven. Those give 56 and 21 allocations. Fixing the number of labels in each surface preservation grade gives 9 of 1,575 across all reports. Adding one hypothetical missed case in any later campaign gives 1,274 of 27,132 in the unrestricted scan.

These are reference frequencies under exchangeable labels. The scan allows for choosing a year boundary, leaving open the choice of anatomical feature and comparisons. A lesion itself could prompt a longer description, so conditioning on a clavicle mention can introduce selection too. The full and restricted analyses show how much depends on who is treated as examined for this feature. Neither establishes a recording error or a distinct crew.

## What this changes for a drowned coast

Consider two possible histories. Members of particular [crews](../ecology/CREWS.md) may have worked and been buried together. Alternatively the same work may have been widespread while recovery and documentation varied across graves. Even perfect dating of the latest finds cannot distinguish those histories if the observations of interest all sit outside the dated sample. That is a different loss from a shoreline disappearing under water. Here the bones survived, the site was excavated and the study was published.

I would keep evidence of substantial maritime labour in the reconstruction. I would give little weight to the apparent concentration of specialists until the attachment can be scored as present, absent or unobservable on each side and dated material overlaps the positive reports. This case also leaves the [childhood recruitment question](GRIP.md) open. It demonstrates how selecting evidence can remove a pattern. It supplies no estimate of the prevalence of violence, specialisation or gracility on a coast 100,000 years ago.

## Reproduction

The source workbook is by Loktu and Brødholt, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The counts and comparisons here are new aggregations. Run `sh research/fields/face/replay_whalers.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_whalers.sh) checks the source digest and uses temporary storage. [Code](whalers.py), [aggregate output](whalers.txt) and [tests](test_whalers.py) reproduce the scan. [Lean](Whalers.lean) checks the two extreme allocations given the campaign sizes. It cannot verify the anatomical interpretation.
