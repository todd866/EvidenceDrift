# What does one facial maturity score miss?

> **Working reanalysis · open for review.** AI-assisted arithmetic on published group summaries. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new).

**The eye and nose tell different stories in the same male age band.** Between the averages at ages 7–12 and 16–18, the eye region had covered 77% of that difference by ages 13–15 and the nose 59%. Yet a common score predicted each held-out region to within 1.58 percentage points of adult size across both sexes. The first comparison highlights differences in timing. The second keeps their magnitude in perspective.

![Regional progression and rounding bounds](facetempo.svg)

## A straight path through five measurements

[Kesterke et al. (2016), Tables 1, 2 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4841054/#Tab4) compared age bands at four US sites among participants of self-identified European ancestry. Each regional composite uses the corresponding sex's 22–25 mean as 100. The authors already describe regional variation. Here we quantify how well one linear score reconstructs the middle band.

For each region take the three band means A, B and C in age order. The fraction (B − A)/(C − A) rescales each region by the change between its two outer bands. For the male nose that is (93.0 − 83.1)/(99.8 − 83.1). An overshoot such as 109% for the female cranium means the middle mean slightly exceeded the later mean. Different people contributed to each band.

| Comparison at 13–15 | Male | Female |
|---|---:|---:|
| Common fraction fitted across five regions | 62.3% | 80.8% |
| Eye fraction | 77.3% | 86.8% |
| Nose fraction | 59.3% | 87.6% |
| Mouth fraction | 60.8% | 64.5% |
| Largest absolute error predicting one omitted region | 1.05 points (eye) | 1.58 points (mouth) |

Fit the fraction by minimising the sum of squared errors in B across regions, giving Σ[(B − A)(C − A)] / Σ[(C − A)²]. This gives more influence to regions with larger changes. Refit five times, omitting one region each time and predicting its B from its own endpoints and the other four regions. This checks reconstruction within the table. It cannot predict maturity in a new person.

Allow each printed value to vary by ±0.05. The male eye and nose fractions stay separated, as do the female nose and mouth. The code evaluates the eight corners per region because the denominator stays positive and each coordinate separately enters as a linear fraction. Switching C to the 22–25 reference preserves both orderings. The female mouth estimate then drops from 64.5% to 50%. Choice of endpoint matters.

## What this tells us about neoteny

A common **straight** path misses structure. Even a single underlying developmental process could generate these means if each region responds nonlinearly. For example, assign the bands times 0, 1 and 2, and interpolate each region separately between its three values. This fits every cell exactly. The summaries cannot count independent biological processes. Sampling uncertainty, age distributions within bands and covariance between traits remain unresolved. Table 1 male counts sum to 644 against a printed 646. No counts enter the calculation.

A [historical study using 1,252 films of 138 adolescents](https://pubmed.ncbi.nlm.nih.gov/25090996/) reported five measurements associated with birth year. Three were SNA, SNB and ANB. Under the [usual angular convention](https://www.ncbi.nlm.nih.gov/sites/books/NBK594272/) ANB equals SNA minus SNB. Five significant tests therefore cannot be counted as five independent changes. The historical films and these 3D summaries have different samples and measurements.

For generational change, compare repeated measurements at matched ages across birth cohorts. Estimate each region's earlier growth curve and ask where later cohorts differ along that curve and where they depart from it. Keep absolute size, shape, soft tissue and perceived age separate. Slower development, earlier cessation and a different adult shape can all produce a youthful appearance. In a reconstruction of past societies, even a genuine change in [brow development](GROWTH.md) leaves its relationship to conflict, nutrition and social organisation open.

## Reproduce

Run `sh replay_facetempo.sh` here with Python 3, curl, sha256sum and elan. [Replay](replay_facetempo.sh) checks a pinned XML hash, [report](facetempo.txt), chart, [tests](test_facetempo.py) and [Lean](FaceTempo.lean). [Python](facetempo.py) uses exact fractions before rendering. Lean checks the two incompatibilities for rational scores under conservative rounding bounds and an angular identity. No causal or statistical inference is formalised.

[Did later generations have younger facial proportions?](FACEWAVES.md) compares matched ages in four surveys of one city.

[Do later adults resemble younger adults in the same service?](ADULTSHAPE.md) compares ten dimensions in two US Army surveys.
