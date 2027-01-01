# Could most Neanderthal contact have happened before a Gulf departure?

> **Working reanalysis · open for review.** AI-assisted comparison of published time distributions and geographic scenarios. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Ranis%20timing). Independent estimates of long-run displacement along this corridor would substantially improve the comparison.

[How do the Siberian genome and bone dates compare?](USTDATE.md)

A group living near the Gulf could have contributed technology and people to a much wider network long before some descendants reached central Europe. A stronger claim places almost all the shared Neanderthal contact there too, followed by departure for Europe. **The second claim has a time constraint that the first escapes.**

For a roughly 4,550 km route to the Ranis region, starting the journey at the average time of contact requires 56–58 km of net advance per generation. But under the two joint fits in the Ranis supplement, **57–59% of modelled gene flow still lies ahead** for a group departing 80 generations before the sample. Waiting until 90% has happened leaves just 25–29 generations and raises the required pace to 156–185 km per generation. No measured speed limit enters this comparison.

## What the dates mean

[Sümer and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC11839475/) link Ranis in Germany and Zlatý kůň in Czechia to an early branch of the population carrying widely shared Neanderthal ancestry. Under a single pulse the authors give 56–98 generations before these people lived. Combining those extremes with 43,400–46,580 calibrated years before present for Ranis13 and 29 years per generation reproduces 45,024–49,422 years before present. Combining endpoints this way carries no new confidence level.

The authors also report a better fit for extended contact. [Supplementary Table 13.4](https://pmc-oa-opendata.s3.amazonaws.com/PMC11839475.1/41586_2024_8420_MOESM1_ESM.pdf#page=115) gives six fits. We used the two that combine both genomes, treating them as effectively contemporaneous as in the paper. They use different recombination maps on the same genomes. Their mean times differ by only two generations. The stated spans of gene flow cover 5,568 and 5,336 years at 29 years per generation. A span of events and an uncertainty interval around their mean answer different questions.

We reconstructed the [gamma migration rate](https://pmc.ncbi.nlm.nih.gov/articles/PMC8557420/) with shape k and scale mean/k. Across all six rows the published endpoints enclose 94.7–95.2% using the rounded parameters, close to the table's 95.5% label. We use our own quantiles below. The age distribution of observed segments has a different weighting. Neither distribution describes economic exchange.

Let T be generations **before** the sample. If a group left g generations before the sample, then T < g means contact after departure. Requiring at most 10% after departure puts g at or below the tenth percentile, 24.63 generations on the AA map and 29.08 on deCODE. For a route of length D and r generations spent at the destination, the required net advance per travelling generation is at least D divided by (g − r). With no time remaining, the itinerary fails.

## Five places to start

We reused the [hub analysis](OOAHUB.md) and its [land grid](oahub.py). Each reference point moves to the nearest connected land cell. All shifts were under 40 km. The endpoint is a half-degree cell near Ranis (50.75° N, 11.75° E). These are shortest paths on an eight-neighbour grid at 70 m below current sea level. Ranges span the two joint fits. The last column assumes one illustrative pace of 100 km per generation and immediate sampling on arrival.

| Departure region | Grid km | km/gen leaving at mean | km/gen after 90% | Share of contact after departure at 100 km/gen |
|---|---:|---:|---:|---:|
| Anatolia | 2,388 | 29–30 | 82–97 | 6–9% |
| Levant | 3,053 | 38–39 | 105–124 | 11–15% |
| Zagros | 3,873 | 48–49 | 133–157 | 18–22% |
| Gulf basin | 4,548 | 56–58 | 156–185 | 24–29% |
| Hormuz | 4,926 | 61–62 | 169–200 | 28–32% |

For the Gulf point, requiring 95% before departure raises the pace to 212–262 km per generation. Keeping 90% but allowing ten generations near the destination raises it to 238–311. Changing the sea surface from −100 to −40 m shifts that route by less than 50 km, partly because the start cell moves. This small effect on a continental journey is compatible with a [large local benefit from a crossing](BUHAIS.md).

## Which history does that favour?

With a fixed pace and late-contact allowance, a nearer staging area buys time. That advantage follows from distance alone. A group could also have moved rapidly, kept exchanging mates along the way, or received ancestry through another group after leaving the Gulf. The last possibility breaks the assumption that one travelling population experienced the fitted contact history directly. Even contact before departure could have happened elsewhere. The calculation supplies a necessary timing condition for a confined history, never a location estimate.

My working reconstruction separates an earlier network supporting specialised skills from the narrower interval when much shared ancestry spread. A coastal source for skills and a later inland meeting zone can coexist. The genomes leave the role of coasts around 100,000 years ago open. A useful discriminator would be dated ancestry segments from intermediate regions alongside independently dated evidence of how people learned and maintained technologies there.

There are substantial limits. The longer contact model can absorb recombination map errors and biases in segment detection. A pulse makes the travel budget much larger than the late-departure examples. The grid omits local barriers, seasonal resources, changing terrain and watercraft. The speeds describe persistent net displacement across generations. Daily walking distances tell us little about them. Nothing here establishes a migration from any listed point or assigns all early Europeans the same history.

## Replay

Run `sh replay_ranisclock.sh` here with curl, uv and elan. It verifies the supplement, workbook and relief hashes, extracts six fits and reproduces the [report](ranisclock.txt). [Python](ranisclock.py) uses the existing hub grid. [Tests](test_ranisclock.py) check direction against a closed form, quantiles by numerical integration, residence time and route bounds. [Lean](RanisClock.lean) checks only the date endpoints and two integer speed bounds given rounded inputs. No ancient genomes were downloaded or refitted.
