# How much exchange could a sparse coastal record conceal?

> **Working sensitivity analysis · open for review.** AI-assisted terrain reconstruction and exact probability calculations for hypothetical archives. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Hidden%20exchange).

**Thousands of transactions can depend on the survival of a handful of places.** Imagine 20 fixed landing places with every pair exchanging 100 times. Those 19,000 exchanges have only 20 chances to leave a landing on ground that remains dry. Repeated use can make a surviving site conspicuous, yet the disappearance of a single site removes many possible connections.

We work backwards. Specify a sparse record, ask how large a network can still generate it at least 5% of the time, then change the preservation assumptions. The examples below use **zero or at most two identified links**. These are hypothetical observations. We lack a defined Gulf survey with a known recovery rate for this question. The cutoffs are conditional compatibility limits, with no assigned probability that the largest economy actually existed.

## Which parts of the shore can a land survey reach?

We reused the [Gulf ocean connectivity model](GULFSILL.md). At −65 m, near the global central estimate for 70 ka, 1,450 of the 15,560 km² of modelled dry land within 10 km of connected seawater stands above zero today. That is **9.3%**. This assumes modern terrain and excludes all underwater discovery. [Underwater finds in Western Australia](https://www.arc.gov.au/news-and-publications/media/first-underwater-indigenous-sites-found-australian-seabed) illustrate how the latter condition can fail.

![Terrain exposure and probabilities of missing a hypothetical exchange network](gulftrace.png)

For each scenario below, place sites independently in proportion to ancient land area. Recognise every site on surviving dry ground. Give each exchange a hypothetical 1% chance of leaving diagnostic evidence if both endpoints are recognised. A second calculation allows a single endpoint to identify the pair, as might happen with a distinctive import from a known source.

| Setting at −65 m | Dry today | Largest site count with zero links, both ends required | Largest with ≤2 links, both ends | Largest with zero links, one end sufficient |
|---|---:|---:|---:|---:|
| Within 2 km | 1.65% | 339 | 468 | 179 |
| Within 10 km | 9.32% | 58 | 81 | 30 |
| Within 10 km and over 10 m above ancient sea | 17.01% | 31 | 43 | 16 |
| Within 25 km | 21.80% | 23 | 33 | 12 |

These are complete networks with 100 exchanges per pair, no specified duration and no limits on local carrying capacity. A site count does not measure city size, trade volume per year or technological sophistication. The 2 km strip is particularly sensitive to grid resolution.

## Why counting transactions as independent observations fails

For the 10 km example and 20 sites, the chance of identifying zero links is 54.4%. Redrawing both locations independently on every transaction gives 19.2%. With permanent locations, even infinitely many exchanges cannot remove the 43.2% chance of retaining fewer than two endpoints. If one endpoint suffices, the zero-link probability at 100 exchanges per pair falls to 14.1%.

There is a limit to this argument. Suppose each transaction also independently leaves an identifiable inland trace with probability one in ten thousand. Then the 5% boundary falls at **123 exchanges per pair** for those same 20 sites. At one in a hundred thousand it becomes 1,134. Neither probability was measured. Repeated use of the same inland destination could also correlate losses.

An economy based on perishable cargo and shared timing could be highly organised with little diagnostic residue. Larger claims about durable goods dispersed to many independent inland sites are more exposed to scrutiny. Even [worked wood can leave indirect traces](../ecology/WOODLAND.md). At [Blombos](https://pubmed.ncbi.nlm.nih.gov/21998386/) evidence for coordinated processing survives in multiple materials. Neither establishes the frequency of Gulf exchange. The [four-calendar example](GULFPHASE.md) shows why even a full inventory of pairwise links can miss organisation.

## Calculation

If K of N sites survive independently with probability q, there are K(K−1)/2 eligible links. Allowing one end adds K(N−K). Conditional on K, each eligible pair has detection probability 1−(1−p)ʳ for r exchanges. We average the binomial tail over K. The independent inland channel multiplies the zero-link probability by its own probability of no detection. The 5% rule is a chosen screen. An observed sparse record can be compatible with both very small and much larger economies.

Run `sh replay_gulftrace.sh` here with curl, uv and elan. [Code](gulftrace.py) counts area-weighted cells between 23.5–29.5° N and 48.5–56.5° E, using approximately 463 × 415 m spacings for shore distance, excluding submerged and isolated low cells from ancient land. [Output](gulftrace.txt) also shows an eastern strip and lower recognition rates. [Tests](test_gulftrace.py) enumerate small archives independently and verify integer cutoffs. [Lean](GulfTrace.lean) checks the absence of paired endpoints when at most one survives.
