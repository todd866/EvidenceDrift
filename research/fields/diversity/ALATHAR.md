# Do the Alathar tracks independently show a lightly built population?

> **Working reanalysis · open for review.** AI-assisted check of the published supplement. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Alathar%20footprints). The original plotting data and the length used for each prediction would help resolve the differences.

[How do these dimensions compare with coastal Neanderthal tracks?](ROZEL.md)

**The tracks support a visit to a lake in northern Arabia. Their estimated body proportions tell us much less about the visitors than the two axes of the scatterplot suggest.** Both coordinates come from one footprint length. This matters when asking whether people moving through the Arabian interior belonged to a gracile population with [connections to the coast](CONTACTREACH.md).

[Stewart et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7500939/) favour Homo sapiens. Their argument includes regional occupation history and a comparison with skeletal estimates. [Supplementary Text 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC7500939.1/aba8940_SM.pdf#page=36) discusses the uncertain timing of the [Tabun Neanderthal](CARMEL.md). If we use the tracks to reconstruct the geographical overlap between populations, we need to remember that assumptions about that overlap already inform the attribution.

## Six estimates, one input apiece

The [supplement, pp. 37 and 40–41](https://pmc-oa-opendata.s3.amazonaws.com/PMC7500939.1/aba8940_SM.pdf#page=37) gives two equations. For length L in cm, predicted stature is 73.29 + 3.78 L in cm and mass is 3.94 + 1.87 L in kg. Heel to big toe in S11 reproduces all six S13 stature predictions to rounding. Four masses agree within 0.005 kg.

| Track | Length in cm | S13 mass in kg | Calculated kg | S13 minus calculation |
|---|---:|---:|---:|---:|
| HPR005 | 24.8 | 52.82 | 50.316 | +2.504 |
| PR347 | 23.9 | 53.40 | 48.633 | +4.767 |

The six S13 masses span 49.94–57.80 kg and average 54.15 kg. The text reports 53–67 kg and a mean of 58 kg. An alternative calculation may be involved. The available tables do not establish which numbers fed Figure S10. HPR001 and HPR003 form the one identified stride. Dropping HPR003 as a simple check moves the table mean to 53.49 kg. Six measurements need not represent six people.

![Recalculated masses and independently constructed skeletal comparison regions](alathar.png)

The equations force every predicted pair onto the same line. A broad or narrow track of the same length receives identical predictions. Neither lightness at a given height nor swimming adaptation can be read independently from the two estimates.

## Does the published comparison survive?

We read 116 stature rows and 91 mass rows from S14–15. We join only unique labels within the same printed taxon after removing trailing asterisks. This yields 46 sapiens and 16 Neanderthal pairs. Mladeč 30 and Mladec 30 appear under different taxa with identical estimates of 173.3 cm and 91.3 kg. We show results with both retained and with both removed, without resolving the identity. Labels can refer to skeletal elements or different estimates of one person. These counts describe table matches.

We draw the smallest convex polygon containing each set of paired estimates. We pool Skhul and Qafzeh with the other sapiens labels. This is our comparison, with different grouping from Figure S10C.

* **Four of six** printed points fall within the sapiens polygon and **zero** within the Neanderthal polygon. Recalculating both coordinates from the big toe or second toe gives the same counts, as does removing both ambiguous rows. The two outside the sapiens polygon are the two prints assigned to the stride.
* Allow each printed point to move up to 5.4 cm and 3.70 kg independently, using the scales printed beside the equations. All six can then reach the sapiens polygon. None reaches the Neanderthal polygon. The closest requires 1.70 times those scales. This rectangle tests sensitivity and has no assigned probability.
* Compare the prediction line with fossils at the same estimated stature, restricting to the 163.632–182.154 cm span of the big-toe predictions and dropping both ambiguous rows. **23 of 24 sapiens and all five Neanderthal estimates lie above the line.** Median mass differences are +16.05 and +22.75 kg. Even the closer comparison group looks heavy against this equation.

This last check compares two systems of estimation. We have no matched fossil footprints and skeletons to measure prediction error. The skeletal estimates mix methods, the footprint relationship comes from a [modern reference study](https://pubmed.ncbi.nlm.nih.gov/23522822/), and substrate and gait can affect track length. Regional evidence still supports a sapiens interpretation. The apparent body proportions supply weak independent evidence about ancestry or coastal life.

## Reproduce

Run `sh replay_contactreach.sh` here with curl, uv and elan. [Code](alathar.py) extracts the printed measurements and solves a linear program for the smallest error rectangle touching each polygon. [Output](alathar.txt) gives the underlying checks. [Tests](test_contactreach.py) cover arithmetic and a known distance. [Lean](ContactReach.lean) verifies the line identity for the scaled equations. [Replay](replay_contactreach.sh) downloads and checks the published files and compares both charts and reports.
