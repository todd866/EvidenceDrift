# Did fishing change when pots appeared in Babitonga Bay?

> **Working reanalysis · open for review.** AI-assisted calculations from published isotope measurements and dietary model summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Babitonga%20diet). The original period assignments and an independent estimate of shellfish consumption would help most.

Imagine a family that once collected shellfish on foot and now joins other households to catch fish on a seasonal run. Its members could depend more heavily on crews, access to a landing and agreements about sharing the catch even if they got a smaller fraction of their yearly protein from the sea. That difference matters when reconstructing the political life of a coast.

**The strongest nitrogen change in the bay comes before the pottery comparison and mostly compares different places.** At the two sites spanning the pottery transition, carbon shifts in the same direction but nitrogen does not. I would reconstruct sustained reliance on aquatic foods with changing ways of obtaining and preparing them. The case for a common increase in fishing effort at the appearance of pots is weaker.

## Which people carry the change?

[Toso et al. (2021)](https://doi.org/10.1038/s41598-021-02888-7) propose greater reliance on animals higher in the food web from about 2,000 years ago. They distinguish this shift from the later spread of pottery. Their interpretation draws on fishing technology and fauna alongside isotope evidence. A change in the species caught can occur even if the total catch stays constant.

I read the period labels in [Supplementary Information 2](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-021-02888-7/MediaObjects/41598_2021_2888_MOESM2_ESM.xlsx). The 73 Babitonga entries divide into 39 early non-ceramic, 19 late non-ceramic and 15 ceramic. The methods give 73 overall but 56 non-ceramic plus 15 ceramic. I retained all 58 non-ceramic rows. Rio Comprido II has one late row alongside six early ones despite the prose grouping Rio Comprido with early sites.

| Comparison, later minus earlier | Change in mean δ¹³C, ‰ | Change in mean δ¹⁵N, ‰ |
|---|---:|---:|
| All non-ceramic to ceramic | −0.16 | +1.85 |
| Early to late non-ceramic | +1.65 | +1.92 |
| Late non-ceramic to ceramic | −1.27 | +0.56 |
| Late non-ceramic to ceramic, balanced by site and tissue | −1.63 | +0.15 |

A pooled comparison hides two carbon changes in opposite directions. The original paper also finds a late carbon contrast and no clear late nitrogen contrast. My two-group Kruskal–Wallis calculations for the late comparison give p = 0.00284 for carbon and 0.211 for nitrogen, against 0.003 and 0.643 reported. For early versus late non-ceramic nitrogen I obtain 0.000012 against 0.0003. The exact test inputs and adjustment rules remain unresolved. The broad distinctions survive these differences.

## Hold the site and tissue fixed

| Site and collagen source | Late non-ceramic / ceramic samples | Carbon change, ‰ | Nitrogen change, ‰ |
|---|---:|---:|---:|
| Enseada I, bone | 2 / 3 | −1.98 | −0.38 |
| Forte Marechal Luz, bone | 7 / 7 | −1.14 | +1.00 |
| Forte Marechal Luz, dentine | 7 / 5 | −1.40 | +0.37 |

I gave each site half the weight, dividing the second site's half equally between its two tissues. This gives five observations at Enseada as much collective weight as 26 at Forte. Pooling instead is informative about the sampled people. Neither weighting estimates how many people lived at each settlement.

There are 27,181,440 assignments of period labels that preserve each row's group sizes. I counted all by summing the multiplicities of possible subsets. Under exchangeable labels, 25,984 assignments yield an absolute carbon contrast at least as large as observed (0.096%). For nitrogen the fraction is 83.46%. This is a sensitivity test. Archaeological periods were not randomised. Related people, shared meals and common burial episodes could reduce the effective sample. Bone and dentine can reflect different parts of a life. The two sites need not have contained the same families across periods.

## More fish with less marine protein?

[Supplementary Information 3](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-021-02888-7/MediaObjects/41598_2021_2888_MOESM3_ESM.xlsx) gives the following means from the dietary model. The paper also discusses medians. I use the means throughout this calculation.

| Site | Marine and brackish share of protein | Share of calories from those sources |
|---|---:|---:|
| Enseada I | 77% → 68% | 43% → 38% |
| Forte Marechal Luz | 69% → 64% | 38% → 35% |

The authors explain that they could not model molluscs separately. Consider a hypothetical allocation of those marine totals. Suppose 10% of later marine protein came from sources other than fish. Then at Enseada fish would supply 61.2% of total protein later. To fall below that initially, more than 20.52% of earlier marine protein would have to come from other sources. At Forte the corresponding threshold is about 16.52%. With 25% initially and 10% later, the fish share rises at both places. With 10% throughout, it falls at both.

This exercise holds rounded source means fixed. Adding a real mollusc baseline could change the inferred marine totals themselves. The exercise concerns the share of all protein supplied by marine and brackish fish. Neither the absolute weight landed nor hours at sea follows from these percentages. Carbon also reflects dietary energy sources, and the nitrogen baseline can differ between fishing grounds.

## What might have changed socially?

One possibility is that seasonal crews made a few landing places more important while households lived farther apart. A rival is that different households entered the burial sample as access to landings changed. [The dated-site record](MOUNDCOUNTS.md) gives a reason to consider both. A separate [residue study of Cerritos pottery](https://pubmed.ncbi.nlm.nih.gov/39908222/) suggests that vessels used for estuarine fish could coexist with others used for plants. Those were different communities farther south. At Babitonga, evidence connecting particular vessels to particular catches and gathering seasons would tell us more about collective work than a shift in the annual protein share alone.

## Reproduce

Run `sh replay_baydiet.sh` here with curl, uv and Lean via elan. The [script](replay_baydiet.sh) retrieves two workbooks, [the calculation](baydiet.py) verifies their hashes and reads the populated rows, and [tests](test_baydiet.py) check the enumeration against brute force. [Aggregate output](baydiet.txt) · [Lean](BayDiet.lean) checks the conditional thresholds for integer percentages. The isotope mixing model was not refitted. Credit to Toso et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New aggregate analysis. No individual records or site coordinates are distributed.
