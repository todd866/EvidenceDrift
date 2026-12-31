# How many people could a narrow coast support?

[How many teachers might people actually meet?](CAMPS.md)

> **Working reconstruction · open for review.** AI-assisted reanalysis of historical forager records. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=People%20or%20territories). The percentages below describe the weights in a sample collected across different times and places. They cannot estimate the population of a vanished coast.

**The strongest case for a coastal contribution to human complexity may be how many people had access to specialists.** In 339 historical records, communities near a modern shore account for about 19% of summed territory, 36% of summed population and 62% of the population weight in communities with specialised economic roles. We know the role existed in the community. We do not know who could learn it.

## What kind of world would that produce?

Imagine several families returning to an estuary between trips inland. A person who repairs equipment for many households has more opportunities to practise, compare failures and teach. Visitors could take a technique inland without settling at the estuary. After the shore floods, the place with the most surviving examples might be where visitors used the technique. Its busiest workshop could be gone.

The reverse is equally intelligible. A river junction could support a large community that taught seasonal visitors how to make a net. The shore might supply shells worn by its most respected members. Control of a landing, mastery of a technique and the authority to reward it need not reside together. I would reconstruct connections between a few busy places and many smaller settlements before assuming a single coastal origin for complex behaviour.

[Singh and Glowacki](https://doi.org/10.1016/j.evolhumbehav.2022.07.003) argue that productive habitats could account for many ancestral lives despite occupying little space. Their extreme example places one dense patch among 499 sparse patches. With equal areas, the dense patch needs at least 499/3 times the background density to hold a quarter of the people. This illustrates what an exceptional patch can do. The average contrast across a wide band of shoreline is a different quantity.

## Count the places, then count the people

I joined [D-PLACE Binford records](https://github.com/D-PLACE/dplace-dataset-binford/tree/62827a777dd87af4ee13b67447384ccf3ae73eef/cldf) to [Natural Earth 5.1.2 coastline](https://github.com/nvkelso/natural-earth-vector/blob/v5.1.2/geojson/ne_10m_coastline.geojson). Each point represents a group. At 25 km the near and far columns contain 93 and 246 records.

| Measure | Within 25 km | Farther away |
|---|---:|---:|
| Median persons per km² | 0.324 | 0.0648 |
| Sum of populations divided by sum of areas | 0.0860 | 0.0351 |
| Records with specialised roles | 43.0% | 16.3% |
| Population weight in records with specialised roles | 69.1% | 23.8% |

The median density ratio is **5.00**. Pooling areas gives **2.45** because large territories have more influence. Of the 27 survey regions, 13 contain both near and far records. The near side has greater pooled density in 12 of those 13. Only six show a positive difference in the population-weighted share living in groups with specialised roles. Seven tie. Removing Western Canada and the northwestern US together leaves a 1.67 density ratio and specialist-community shares of 49.8% versus 19.3%.

The narrowness of the band matters. At 10, 25, 50 and 100 km the near shares of population weight are 28.5%, 35.9%, 44.2% and 53.1%. A 100 km band includes extensive inland habitat. At a 2.45 density ratio a two-habitat landscape would need about 29% of its area in the denser habitat to put a majority of people there. At five times the density it would need about 17%. Neither number reconstructs the area available 100,000 years ago.

## What happens when both groups fish?

Among the 117 records with a primarily aquatic economy, the coastal median density is still 1.83 times the farther median. The pooled ratio falls to **0.88**. Omitting the single largest territory raises it to 1.09. Omitting one region at a time gives 0.66 to 3.15. I would give little weight to which side wins this particular comparison.

Within the aquatic subset, 50% versus 44% of records have specialised roles. Weighting each record by its population changes the contrast to **74% versus 48%**. The first comparison asks how often a sampled group had specialisation. The second asks how many people the descriptions of those groups cover. Bigger groups may support specialist work, specialist work may support bigger groups, and better documented groups may have more roles recorded. The [fishing rights comparison](FISHSTORE.md) shows how rarely the sampled groups match on other aspects of access and storage.

Aquatic reliance could itself be one way coastal geography mattered. Conditioning on it removes that pathway. Rivers and lakes also provide productive fisheries, and a point away from the modern coast does not preclude seasonal coastal use. Historical displacement, agriculture and the [selection of surviving groups](SELECTION.md) complicate both comparisons.

## From population to influence

Near-shore groups with specialisation carry 24.84% of all population weight in this sample. In a thought experiment, suppose every person contributes some expected number of practices that persist elsewhere. Those groups would supply half the total if their rate per person were about **3.03 times** everyone else's. This threshold follows from dividing the other 75.16% by their 24.84%. The study did not measure that rate.

A dense population could keep an apprenticeship going through a run of bad seasons. A family controlling instruction might also suppress diffusion to preserve its advantage. [Transmission after displacement](../diversity/SUNDA.md) explains how much teaching rules can matter. If people could earn standing by teaching or organising a crew, [personal fighting ability](../face/ESTEEM.md) could become less important for some of them. A coalition controlling admission could instead make fighting more rewarding. Density alone cannot choose between these histories.

## Reproduce

Run `sh replay_density.sh` here with curl, uv and Lean installed. The [replay script](replay_density.sh) downloads the three public files into temporary storage. The [location code](locations.py) verifies their digests and approximates distance on a sphere with shoreline samples about a kilometre apart or closer. The [analysis](density.py) checks B006 population divided by B007 area against B008 in all records to within 0.000051. B034 records specialisation beyond age and gender roles. B004 identifies primary aquatic subsistence. The strict sensitivity uses the 285 records coded Normal under B005.

These populations are estimates, including fractional values. Territories can overlap and the observations span different dates. Summing them creates weights for comparison, never a count of distinct people alive at one time. The method assigns the entire population and territory to the side of its recorded point. It gives no direct information about household access to skills, inherited differences or the location of first inventions.

[Output](density.txt) · [tests](test_density.py) · [Lean](Density.lean). Tests distinguish record and population weighting and check regional support. Lean checks the pooled density and specialist shares, the transmission threshold and the one-in-500 identity given the inputs.
