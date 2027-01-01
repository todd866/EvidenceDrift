# How many coastal visits do three scallop fragments imply?

> **Working source audit · open for review.** AI-assisted reanalysis of reported radiocarbon measurements from Tor Fawaz, southern Jordan. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Tor%20Fawaz). Refits between fragments and measurements on separate growth bands would help.

[Could one coastal trip have supplied both Tor Fawaz and Wadi Aghar?](WADIAGHAR.md)

**Scallop shell reached an inland rockshelter. A single collection remains plausible.** The three fragments have ages compatible with the broad interval assigned to early occupation. One repeat measurement changes whether their dates allow simultaneous shell formation. Even a difference of centuries between shell ages could arise if someone collected older material on a beach.

That distinction matters for reconstructing exchange during the expansion into Eurasia. Repeated deliveries could sustain obligations between distant communities. A single object carried inland and broken into pieces could leave a similar count. [Genetic gradients](HUBNETWORK.md) also struggle to resolve a coastal connection. Here the evidence concerns actual material movement along a different part of the route.

## Which fragments carry the argument?

[Kadowaki and colleagues](https://doi.org/10.1007/s41982-021-00107-3) report five marine shell fragments. Their Table 16 and discussion on pp. 44–46 place the most reliable sediment chronology for the Initial Upper Paleolithic in layer C2, roughly 45,000–36,000 years ago. **None of these five fragments came from C2.** Four came from B1, where the authors document reworking and mixing. C23 came from the surface.

![The three scallop fragments have four measurements within the broad C2 interval. The repeat on C20 falls outside the overlap of the other three measurements.](torfawaz.png)

Bars show the published 95.4% calendar ranges. Curves on the right show our independent calibrations scaled to equal peak height. The darker band marks the intersection of the three Beta ranges for scallop. The broad green background shows the C2 comparison window.

* **Scallop fragments C17, C19 and C20.** All four measurements put shell formation within the broad window, including under illustrative local marine offsets of −500 and +500 radiocarbon years.
* **C18, a gastropod from B1.** Both measurements are much younger, around 26,400 and 21,000 calendar years ago. The authors also associate this fragment with a later occupation.
* **C23, a surface cowrie.** The earlier assay centres near 36,200 calendar years ago. Its reconstructed probability inside the window varies from 6.5% to nearly 100% across the same offset scenarios. The repeat centres near 31,000 and stays outside. Surface context adds a separate reason for caution.

## Could one person have collected all three scallop pieces?

With the first C20 measurement, the three printed ranges overlap from **41,800 to 42,200** calendar years before present. With the second, C20 is at most 41,100 years old while C19 is at least 41,400. Under these ranges, a common collection requires **at least 300 years** between formation of the older material and collection. This time could pass on a beach, in a deposit or in human possession. The ranges are rounded marginal estimates. The calculation treats their endpoints as constraints for a scenario and gives no joint confidence level.

Adding the much younger C18 to that hypothetical collection raises the minimum delay to 14,600–20,450 years depending on which measurements we use. The documented mixing of B1 offers a straightforward alternative to collecting objects of such different ages together.

The identification in Table 4 is *Pecten* sp. The [earlier conference report](https://opac.geologie.ac.at/ais312/dokumente/INQUA-2019-Abstract-book.pdf#page=56) entertains Mediterranean transport under a more specific tentative identification. The [nearby Wadi Aghar study](https://pubmed.ncbi.nlm.nih.gov/31450172/) attributes other shells to the Red Sea. That attribution cannot locate the source of the Tor Fawaz scallop. Neither the number of animals nor the number of trips follows from the fragment count.

## Why keep both measurements?

The authors explicitly flag the disagreement on p. 18 and use the determinations as bounds. We checked whether a single correction could reconcile them before calibration. Positive differences mean the first assay gives an older conventional radiocarbon age.

| Fragment | First minus repeat, years | Combined reported error | Equivalent modern carbon fraction |
|---|---:|---:|---:|
| C18 | 4,859 | 94 | 5.01% |
| C20 | 2,358 | 418 | 0.26% |
| C23 | 4,806 | 206 | 1.45% |

Assuming independent Gaussian errors, the best common additive offset is 4,749 years, with residual chi-square 34.16 on two degrees of freedom. A single calendar reservoir correction shared by both assays on a fragment cannot explain discrepancies already present in the raw measurements. For the last column we treat the older assay as correct and ask what fraction of carbon with modern activity would yield the younger value, using activity exp(−age/8033). This sensitivity calculation identifies no cause. Pretreatment differs for C18 and the shell mineralogy varies.

As a second check, fitting one conventional radiocarbon age to all three scallop pieces gives chi-square 2.92 using the first C20 assay and 29.12 using the repeat, each on two degrees of freedom. The second comparison mixes laboratories. Neither calculation establishes that the shells formed together or resolves which assay is closer to the true age.

## Reproduce

Run `sh replay_torfawaz.sh` here with curl, uv and Lean via elan. The [analysis](torfawaz.py) checks both hashes and extracts eight measurements directly from [Table 4, p. 19](https://d-nb.info/1255645202/34#page=19). Plot and reporting adapt Kadowaki et al. (2022), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

We interpolate [Marine20](https://doi.org/10.1017/RDC.2020.68) annually over 0–55,000 years, use a uniform calendar prior, add laboratory and curve variances and normalise each Gaussian likelihood over calendar time. Local offsets are fixed stress tests. The printed intervals contain 96.2–98.2% of this reconstruction at zero local offset. The calculation approximates the published calibration and does not replicate OxCal settings exactly.

[Full results](torfawaz.txt) · [tests](test_torfawaz.py) · [Lean checks](TorFawaz.lean). Lean verifies the 300-year conditional bound and one possible shared date under the other measurement.
