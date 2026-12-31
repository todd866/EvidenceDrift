# How many settlers do the skulls add?

> **Working reconstruction · open for review.** AI-assisted comparison of published sampling descriptions and reanalysis of an open reference collection. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Teouma%20reference%20series). The original balanced draw and validation code would help resolve the difference in five-group performance.

A family arriving in Vanuatu about 3,000 years ago might have had close relatives on several islands. Could different facial proportions among five people buried at Teouma tell us that two streams of settlers had come together?

**I would keep one connected founding population as a plausible explanation for all five.** The broad resemblance reported from skull shape holds up better in the reference data than the finer geographic labels. And all five skulls also enter the ancient DNA series. Shape and DNA offer two ways of studying some of the same people. Neither extends the other’s reach into unrepresented families.

## Who appears twice?

The [shape study, Fig. 1 and Table S4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4720332/) used five of seven reconstructed crania. Matching its archaeological labels to the [2016 genetic methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC5515717/) gives three matches and the [2020 description, PDF page 15](https://reich.hms.harvard.edu/sites/reich.hms.harvard.edu/files/inline-files/Vanuatu_2020_published_online.pdf#page=15) supplies the other two. Thus the five and eight together cover eight people. This is a manual cross-check of published labels.

Four of the five also appear among the four crania in the [enamel comparison](LAPITA.md). All four were in the main childhood isotope cluster. None of the four possible immigrants in that comparison has a direct label match here. The community's practice of removing and sometimes reusing crania helps determine which combinations of evidence survive.

The original shape study placed three of the five closest to its Polynesian reference group and two closest to its Chinese group. All five fell on the same side of a broader division. These are similarities to particular collections. Some reference series postdate the cemetery. The choices offered to the model omitted many actual or possible source communities.

## How well do the labels travel?

I used the [Howells archive](https://volweb.utk.edu/~auerbach/HOWL.htm) to reconstruct all nine reference series and their 707 records in Table S3. I repeated the balanced sampling 2,000 times, each time drawing 27 of each recorded sex per group without replacement. I used the 11 dimensions in Table S4, divided out geometric mean size by centring the logs, and fit linear discriminant analysis with equal priors. Dropping one redundant coordinate spans the same shape space as keeping all ten nonzero principal components. No archaeological measurements enter this rerun.

| Scoring rule | Published counts | Median repeat | Middle 90% of draws |
|---|---:|---:|---:|
| Five reference groups | 196/270 (72.6%) | 64.4% | 60.4–68.2% |
| Two broad blocks | 251/270 (93.0%) | 92.2% | 90.0–94.4% |

The second row credits 55 switches within the two blocks. The study puts the Australian and Tolai series together and the Chinese, Guam and Polynesian groups together. Its 92.3% matches the unweighted mean of the two block percentages. Here I count each skull equally.

The highest five-group result in my 2,000 draws was 195/270. The draws overlap, so this is a sensitivity comparison within one archive. I cannot reconstruct the original draw. Scoring the training rows without holding them out gives a median of 70.0%. That illustrates why the validation details matter. It does not establish how the original result arose.

Next I held out half of each recorded sex in one Polynesian series at a time, rounding down. For each of 200 repeats per series I tested those same rows twice. The first training pool could include other members of their series. The second excluded that series entirely. Both retained the same four other groups and the same overall balance. Each cell gives the mean proportion assigned to the published category.

| Test series | Polynesian label, series eligible | Polynesian label, series excluded | Broader block, series excluded |
|---|---:|---:|---:|
| Mokapu | 48% | 33% | 98% |
| Moriori | 64% | 51% | 93% |
| Māori | 59% | 58% | 89% |
| Rapa Nui | 39% | 24% | 59% |

Even the broad comparison travels unevenly. This checks how a method handles an absent collection whose archive label we know. It cannot measure accuracy for an ancient population with no such ground truth. The Māori series has only 20 records, all coded male.

## Would those same measurements tell us who had a projecting brow?

The 11 measurements include orbital height and width. They omit the projection of the arch above the eye and the midline between the eyes. I tried predicting both recorded projections by linear regression in the reference archive, withholding each entire series in turn. Compared with predicting from recorded sex alone, adding size and shape reduced total squared error by **19% for the arch and 32% for the midline**. Prediction errors remained about 1.10 and 1.08 mm respectively in root mean square terms.

Using only the five upper-face dimensions alongside sex reduced errors by just 6% and 7%. Using the other six skull dimensions alongside sex achieved 19% and 28%. Correlated growth or differences among collections could produce this pattern. Sex estimates themselves drew on skeletal appearance. These comparisons do not isolate inheritance or the effect of loading.

I would keep [impact protection](../face/APERTURE.md) separate from the migration interpretation. A population can carry forward a broad cranial resemblance while the geometry around the eye varies. The Teouma study supplies no direct measurement of brow protection or the prevalence of fighting. In a reconstruction of maritime life, the cemetery gives more direct evidence for how people treated the dead than for how they settled disputes.

Run `sh research/fields/diversity/replay_teouma.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_teouma.sh) checks the source hash. [Code](teouma.py) includes the aggregate Table 1 counts. [Output](teouma.txt) includes the alternative of holding out each whole geographic group for brow prediction. [Tests](test_teouma.py) compare the fast calculation with 270 individual refits and check held-out predictions. [Lean](Teouma.lean) checks conditional count arithmetic. Only aggregate outputs are distributed.
