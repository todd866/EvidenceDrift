# Who could refuse the owner of the landing?

[The harbour recovered. Who came back?](HARBOUR.md)

> **Working reconstruction · open for review.** AI-assisted historical comparison and mathematical experiment. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Who%20could%20refuse). The opening histories are imagined. The numerical results describe what survives when we summarise ethnographic records.

Imagine two families arriving at the same estuary a generation apart. The first can refuse the local owner's terms. They have cousins at the next inlet, a pilot willing to take them there and enough food to wait for good weather. The second family knows the same route. A marriage has joined the leading households at the two inlets. The pilot owes both households a favour. There is nowhere useful to go.

A survey could record the same boats, fish, settlements, specialists, hereditary offices and ownership in both generations. Yet the cost of saying no has changed completely.

**My best guess for a coast around 100,000 years ago is a shifting network of places where people had very unequal options to leave and come back.** A productive inlet could sustain [many skilled people](DENSITY.md). Its political significance would depend partly on the alternatives within reach. Inland kin could give coastal families bargaining power. A shore might be a refuge one season and somewhere people fled the next. If a predator made the inland route dangerous or a drought closed a water stop, the owner of a boat might gain authority without acquiring any new property. These are possibilities for [the returning family](RETURN.md), with no direct evidence for an owner or a boat at that date in this example.

This changes how I read [resource control](https://doi.org/10.1073/pnas.2016134118) and [deliberate political choice](https://davidgraeber.org/articles/many-seasons-ago-slavery-and-its-rejection-amongforagers-on-the-pacific-coast-of-north-america/). People may deliberately keep several destinations open because they have seen what happens when one household monopolises a landing. A successful political strategy could erase the association between valuable resources and coercion that motivated it. Equally, a neighbouring refuge can make a refusal look like a difference in values when the two families faced very different costs. Even [similar recorded fish and storage conditions](FISHSTORE.md) leave this question open.

## How much could two careful accounts miss?

I tried losing information on purpose. Start with **336 historical records**. Pick the 35 that combine proximity to the coast, dependence on aquatic food, a durable base and specialised work. Now count three political features in these 35. They are elite ownership of resources, hereditary class division and leaders regularly relieved of some or all subsistence work.

**Seven have none of the three codes, eight have all three and twenty have a mixture.** In five records hereditary class division appears alone. In three only leaders' relief appears. Feeding someone who performs public duties and letting a family inherit control of a landing could have very different consequences. Absence of the three codes still allows wealth differences, exclusive claims and other privileges.

Now discard the individual records. Keep all seven frequencies, every pairwise table across the full sample and even the exact size of the focal group. What could someone reconstruct from those summaries?

| Information retained in addition to those totals | None of the three, out of 35 | All three, out of 35 |
|---|---:|---:|
| Nothing further | 0–23 | 0–14 |
| Complete table of the four living conditions and separate complete table of the three political features | 0–22 | 0–11 |
| Every triple connecting living conditions with politics | 5–11 | 4–10 |
| Every triple of any kind | 7 | 8 |
| Separate pairwise tables and focal group sizes by region | 6–12 | 7–11 |

Even **two internally complete accounts**, one of how people lived and one of political institutions, can leave room for either a majority with none of the three features or nobody with none. Every pair across the accounts still agrees. The mixed triples include comparisons such as how often elite ownership and hereditary rank occur together among aquatic foragers. There are 30 mixed triples and only five within the two accounts. This comparison gives them unequal amounts of information.

There is also a limit to the argument from complexity. In this sample all triples together settle both counts exactly. They still leave either 16 or 17 cases of elite ownership among the 35. And even complete records on all seven questions would miss the alliance between the inlets.

The ranges are integer possibilities under the stated constraints. They give no probabilities. Some combinations might be historically implausible or excluded by richer coding rules. The two columns are optimised separately. This is a demonstration of information loss in a known table. A drowned site can remove entire communities from the sample, a different problem that keeping triples cannot solve.

## How far does this travel?

The 35 include 11 records in Western Canada, 10 in the Northwestern US, seven in the Southwestern US, five in Subarctic America and one each in Eastern Asia and the Southeastern US. Shared history matters. Keeping regional information recovers much of what pooling lost. The records are neither independent trials nor a representative sample of ancient shores. Shifting the modern distance threshold to 10 km gives 3 with none among 21, compatible with 0–15 from pairs. At 50 km it gives 9 among 43, compatible with 1–25.

I would carry the question about alternatives into the [history of facial protection](../face/ADVANCE.md). Two societies could use lethal weapons in raids and differ sharply in how often a young person had to accept a public fight to keep a place in a crew. A powerful sponsor might stop fights or demand them. The political history we need includes who could walk away, what they stood to lose and who would take them in. These records cannot tell us how often faces were struck, much less whether those exposures changed inherited anatomy.

## Reproduce the comparison

Run `sh replay_worlds.sh` here with curl, uv and Lean via elan. The [replay](replay_worlds.sh) downloads public inputs to temporary storage, [checks hashes and computes shore distances](locations.py), compares [output](worlds.txt), runs [tests](test_worlds.py) and checks [two Lean lemmas](Worlds.lean).

Source for noncommercial research is L. Binford (2001), *Constructing Frames of Reference*, University of California Press, via [D-PLACE, exact checkout 62827a7](https://github.com/D-PLACE/dplace-dataset-binford/tree/62827a777dd87af4ee13b67447384ccf3ae73eef), CC BY-NC 4.0. Three of 339 records lack ownership or leaders' relief codes. Each remaining record counts once. [Code definitions](https://github.com/D-PLACE/dplace-dataset-binford/blob/62827a777dd87af4ee13b67447384ccf3ae73eef/cldf/codes.csv) and [Natural Earth 5.1.2](https://github.com/nvkelso/natural-earth-vector/tree/v5.1.2/geojson) give the following reductions.

* C marks a point within 25 km of a modern coastline. A marks majority aquatic nutrition (B004-3), which can include freshwater food.
* S marks settlement including a maintained central base (B009-2). P marks economic specialisation beyond age and gender (B034-2 through 4).
* E marks elite ownership (B037-4), H hereditary aristocracy and a lower class (B031-3), L regular subsistence relief (B032-4 or 5).

[Python](worlds.py) assigns a nonnegative integer count to each of 128 binary combinations. Fixing intersections up to a given order fixes every cell of those smaller tables by subtraction. CASP is always fixed. With four living conditions this last count plus their lower intersections completes their table. The solver checks feasible witnesses against the integer totals. For the main pooled bounds on none and all, signed sums of intersections also certify the limits by checking all 128 combinations. The other ranges use solver optimality.

For example, set x = C + S + P − E − H − L. Every integer gives x(x−1) ≥ 0. Each focal record with none contributes six. Expanding the sum gives twice the sum of E, H, L, CS, CP, SP, EH, EL and HL counts less twice the sum of the nine cross pairs between CSP and EHL. That gives 138, hence at most 23. Lean checks the per-record inequality and the numerical ceiling conditional on the summed inequality and supplied counts. Python checks the expansion as a bound and finds a table attaining 23. A parity example in the tests shows why triples need not settle the answer in another sample.
