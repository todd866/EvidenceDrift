# Who travelled with the obsidian?

> **Working reconstruction · open for review.** AI-assisted comparison of published archaeological summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Teouma%20sample%20overlap). I would particularly welcome corrections to the links between excavation contexts. This comparison uses published classifications and no individual genetic data.

[How many settlers do the skulls add?](TEOUMA.md)

About 3,000 years ago at Teouma on Efate, Vanuatu, people buried a man with three crania on his chest. [The tooth enamel study](https://www.cambridge.org/core/journals/american-antiquity/article/abs/lapita-migrants-in-the-pacifics-oldest-cemetery-isotopic-analysis-at-teouma-vanuatu/2C27F94211462E600EAA4785CA0B8A14) places him among four possible immigrants. The crania fell in the larger cluster consistent with childhood on Efate. Whoever arranged the burial made a connection between people whose childhood diets and environments may have differed. Kinship, rank and the terms on which newcomers joined the community remain open.

At the same site, most early obsidian came from West New Britain. The eight Teouma genomes in a [2020 synthesis, pp. 5–9](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/Vanuatu_2020_published_online.pdf#page=5) show broadly similar ancestry, overwhelmingly related to the first sampled settlers of Remote Oceania. **A community can receive distant goods and people from other islands while retaining a broadly similar ancestry profile.** The three records concern different movements. We can check how often they actually meet.

## Which childhoods are represented in the genetic series?

The [enamel breakdown](https://pmc.ncbi.nlm.nih.gov/articles/PMC11554418/) separates 13 incomplete burials from four crania. All four possible immigrants were in the first category. Nine other incomplete burials and all four crania formed the main cluster. Similar marine diets and island geology can make different birthplaces look alike. The outliers do not identify a particular home island.

I matched the four published cranium labels against the [2016 methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC5515717/) and the [2020 archaeological description, pp. 14–15](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/Vanuatu_2020_published_online.pdf#page=14). Two appear in each release. An [additional sample reported in 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5882562/) came from quarry disturbance. Higher coverage of that sample in 2020 adds no new burial.

**The four direct matches all come from the main enamel cluster.** I found no direct match to the four outliers in this comparison. The cemetery involved removal and reuse of crania. A label match can link analyses of the same element. Different labels cannot exclude the possibility that separated remains once belonged together. I would not assign the pooled genetic result to the possible immigrants.

How surprising would that gap be? Imagine drawing four records uniformly from the 17, treating them as distinct people as in the enamel study. The chance of missing all four outliers is 715/2,380, or **30%**. Drawing eight would give 5.3%, but eight genomes do not establish eight matched enamel records. If each outlier included halves the relative weight of a four-record set, the chance rises to 51%. Doubling that weight brings it to 13%. These are sampling illustrations. The actual choice of skeletal element matters and the study was not a random draw.

## Did ritual deposits alone create the distant connection?

I separated [Table 1 and the layer descriptions](https://scispace.com/pdf/provenance-and-technology-of-lithic-artifacts-from-the-3bvjhqoz27.pdf#page=8) in the [obsidian study](https://doi.org/10.1353/asi.2010.0004). I retained only Layer 3 to reduce problems with disturbed deposits. That leaves half the 56 pieces. The [thesis, p. 133](https://www.deschutesmeridian.com/IAOS/pdf/reepmeyer_2009.pdf#page=153) gives the same combined count. This is one assemblage.

| Early context | Kutau/Bao in West New Britain | Banks Islands in Vanuatu |
|---|---:|---:|
| Midden east of cemetery | 13 | 2 |
| Burial fill | 12 | 1 |

Even leaving out every burial fill, 13 of 15 pieces come from West New Britain. Fill can contain ordinary debris, so I would not call these grave offerings. The analysis establishes long-distance transport into the settlement. Travellers could have carried the stone on arrival, obtained it from intermediaries or returned to the source region.

Fragmentation limits the inference. If each transported piece produced at most eight recovered fragments, 25 Kutau/Bao fragments require at least four parent pieces, more than the maximum three from the Banks Islands. At nine fragments per piece, a division of 9, 8 and 8 permits a tie. These caps illustrate the threshold. Neither is an archaeological estimate. All the stone could fit into a single consignment.

## What this changes for the earlier crossings

I favour an early settlement with connections beyond Efate and a later substantial demographic shift. The 2020 synthesis reports much more Papuan-related ancestry in later Vanuatu samples and identifies New Britain as a likely regional source using present-day proxies. [The archaeological comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC11554418/) describes the fading of the West New Britain obsidian connection around the transition. A source region can feature prominently in the material record at one time and in the genetic record at another. The dates do not fix the order of the last shipment and first arrival.

For [Sahul](VOYAGES.md), tens of thousands of years earlier, I would allow a navigation route to outlast a trade good and a visiting crew to leave few descendants. I would also keep the simpler possibility that the first settlers carried their own supplies and later migrants established a new route. Teouma gives us a reason to consider both histories. It supplies no estimate of the frequency of Pleistocene crossings or the institutions that governed them.

Run `sh research/fields/diversity/replay_lapita.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_lapita.sh) verifies five source files. [Code](lapita.py) checks the published cranium overlap, combines manually entered context counts against the thesis and prints [aggregate results](lapita.txt). [Tests](test_lapita.py) enumerate subsets and fragment allocations. [Lean](Lapita.lean) checks conditional arithmetic. No specimen-level table is distributed.
