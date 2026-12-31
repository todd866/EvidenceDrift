# How much human history could a missing shoreline hide?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2FANTHROPOLOGY.md). Please use public evidence only.

[Does a robust jaw take a bigger load?](face/KLASIES.md)

[Shifting coasts and the severity of the last glaciation](ecology/GLACIAL.md)

[Whose childhood survives in the lagoon cemeteries?](ecology/LAGOON.md)

[Which forehead associations replicated?](face/REPLICATION.md)

[Start with the reconstruction](HISTORY.md) · [Facial mechanics and group dynamics](face/README.md) · Interactive scenarios

The strongest result here is that **where we recover evidence changes what we can infer about behaviour**. The coastal source hypothesis in manuscript 97, considered alongside the alternative histories in 82, needs several more links to establish that coastal technologies drove the evolution of modern humans. Each link has a different test.

| Question | Strongest evidence in this audit | What could change the conclusion? |
|---|---|---|
| Did foragers always live in small mobile groups? | The [linked review](https://www.sciencedirect.com/science/article/abs/pii/S1090513822000447) gives counterexamples. Its [selected cases](ecology/README.md) lack the denominator for prevalence. | Sample mobile and settled groups with known inclusion probabilities and palaeoshore locations. |
| Is the coastline itself decisive? | In [339 ethnographic records](ecology/SELECTION.md), the specialization gap narrows sharply within aquatic economies. At [PP13B](ecology/COAST.md), mixed exploitation and a distance band predict exactly the same dense layers. | Match productive estuaries to equally productive inland waters. Measure seasonal persistence, storage and division of labour separately. |
| How far back does water use go? | [Ear growths](ear-canal/README.md) occur in ancient remains, including inland contexts. The main Neandertal count survives two reporting errors. | Link mobility and water exposure to individuals. Check changing site dates and separate salt water from fresh water. |
| Could coordination improve passage? | The [Sahul simulation](ecology/COAST.md) gives a large timing advantage on one passage without paddling. | Predict departure windows in unseen years and test repeated crossings, group survival and settlement across the whole route. |
| Does genetic diversity identify an ancestral coast? | [Shared variation](diversity/README.md) has a quantitative lower bound. Recent admixture accounts for much of one measured diversity contrast under the study's masking procedure. | Fit competing spatial histories to ancient samples, with preservation and migration estimated separately. |

## A test that could favour either history

A productive shoreline can concentrate food, reward knowledge of tides and seasons, and make shared equipment worthwhile. People can also improve the habitat themselves, as the [clam garden evidence](ecology/README.md) illustrates. Predict the order of events before inspecting new sites. If the habitat drives persistent occupation, independent reconstructions of productivity should precede increases in occupation duration. If engineering drives productivity, construction should precede the local increase relative to untreated shores.

Separate preservation from scholarly attention. [Farasan](https://doi.org/10.1371/journal.pone.0217596) documents a period with surviving deposits farther from shore and proposes loss of shoreline processing sites. It motivates modelling differential survival. It supplies no universal correction factor for African Pleistocene sites. For each dated landscape, record mapped area, preservation, survey effort, excavated volume and recovery. Then compare eligible site reports with what reviews actually include. A deficit after discovery measures a different loss from submergence. These purposively chosen papers cannot estimate the prevalence of either bias across the discipline.

An inland control already matters. [Olorgesailie](https://doi.org/10.1126/science.aao2646) records distant stone transport and pigment use roughly 295–320 thousand years ago. A theory requiring coastal residence for every instance of complex behaviour must explain that evidence. A coastal contribution can coexist with inland innovation and exchange. Much later cities near rivers and coasts could reflect repeated advantages of transport and food supply. Demonstrating continuity would require a dated chain of transmission.

## Reproduce

Run from the repository root with Python 3.10+ and the field Lean toolchain.

```sh
python3 fields/check_anthropology.py
python3 fields/test_field.py
```

Source manifest lists local filenames, SHA-256 digests and URLs for the primary numerical checks. To repeat the XML checks and verify the source files, download into scratch and run the optional source pass.

```sh
scratch=$(mktemp -d)
while read -r name digest url
do
  curl -fsSL "$url" -o "$scratch/$name" || exit 1
done < fields/anthropology.tsv
python3 fields/check_anthropology.py "$scratch"
```

PDF transcription, site labels and interpretation require reading the papers. Hashes establish file identity only. The percentage format stores a tally, denominator and printed precision. Lean allows either direction at a rounding tie. A numerical pass leaves selection, independence and causal claims open. The discrepancy leads remain private pending separate-system checks.
