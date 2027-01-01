# Could a Southwest Asian hub have shaped the Out of Africa signal?

> **Working reanalysis · open for review.** AI-assisted comparison of published population summaries and environmental estimates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Southwest%20Asian%20hub). The most useful additions would be alternative ancient West Eurasian ancestry estimates and independent palaeodrainage routes through the Gulf basin.

[How close to the sea were the people who wore shells at Qafzeh?](QAFCLOCK.md)

[Where does ancient coastal coverage disappear?](HUBCOAST.md)

[How precisely can we date early gene flow into Neanderthals?](NEANDRETURN.md)

[How can Hormuz lead when both ancient and modern groups favour the uplands?](HUBWEIGHT.md)

[Which early Eurasian affinities changed at Bacho Kiro?](BACHO.md)

[How strongly do masked haplotypes favour a northern exit?](NILEMASK.md)

[A shoreline check](GULFMARGIN.md) compares a fixed candidate near Hormuz with upland locations as sea level changes.

**I would put a changing Southwest Asian population network near the centre of the later expansion across Eurasia.** The genetic gradient below favours the Gulf–Zagros region over the Levant in several comparisons. It struggles to separate a Gulf basin from an upland source. A population could receive people from several directions, persist through a contraction, then supply migrants when other habitats opened. The source of a later expansion can differ from the place where most of its ancestors previously lived.

## Three different histories in the same genomes

| Time before present | Evidence | What it can tell us |
|---|---|---|
| About 1.5 million to 300,000 years | [Cousins, Scally and Durbin](https://www.nature.com/articles/s41588-025-02117-1) fit an ancestral split and reunion with roughly 80% and 20% contributions. | Their inferred majority lineage A shares more recent ancestry with Neanderthals and Denisovans. Neither fraction specifies a continent. This is different from later Neanderthal ancestry in living people. |
| Roughly 70,000–45,000 years | [Vallini and colleagues](https://www.nature.com/articles/s41467-024-46161-7) propose a population hub after a major expansion from Africa. | Geography depends on how much ancestry persisted locally through later movements. The candidate region includes Mesopotamia, the Gulf basin, Zagros and southern Caspian. |
| Roughly 49,000–45,000 years | [Ranis and Zlatý kůň genomes](https://www.nature.com/articles/s41586-024-08420-x) link early European people to a shared episode of Neanderthal admixture. | Evidence of shared ancestry close to a later radiation. The segments alone cannot put that contact on the Persian Plateau. Earlier people outside Africa could have left few descendants in later samples. |

The deep model challenges an isolated, homogeneous origin story. Other [structured African histories](https://www.nature.com/articles/s41586-023-06055-y) fit aspects of genomic variation with enduring exchange. Which populations correspond to fossil groups remains open. The [Thomas Quarry fossils](https://www.nature.com/articles/s41586-025-09914-y) help constrain morphology in North Africa near the much earlier divergence of the modern and archaic branches. Assigning a fossil to a numbered fraction of a statistical model would require an additional argument.

A late hub can help explain **shared drift among descendants**. Suppose two lineages have a given probability of remaining distinct after a founder movement and another conditional probability of remaining distinct during a later contraction. Their combined survival is the product. Survival of 0.9 then 0.8 gives the same 0.72 as 0.8 then 0.9. A single total cannot allocate the loss. Dated genomes, segment lengths and comparisons with other branches can distinguish histories that this summary cannot.

That ambiguity has limits. [Worldwide genomes](https://pmc.ncbi.nlm.nih.gov/articles/PMC7115999/) show both deep variation within Africa and reduced diversity associated with a shared bottleneck outside it. [Ancient southern African genomes](https://www.nature.com/articles/s41586-025-09811-4) add evidence of long regional population histories. A contraction in Southwest Asia acting only on emigrants cannot generate earlier differences among lineages left in Africa. Large European and Asian populations can preserve distinct archaic contributions, attract migrants and later send people elsewhere. These roles neither require nor establish that a recent hub generated most of the evidence for African origins.

## How precisely does the genetic gradient point?

I joined Supplementary Data 2 and 11 in the [original workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx). The authors estimate a West Eurasian ancestry component accounting for mixing with other components. Its corrected allele sharing with Kostenki14, called KB, is expected to increase with distance from a putative source under their model. I use their estimated KB and West Eurasian fraction. I do not refit the underlying genomes.

Of 111 groups in the table, 81 clear the 75% threshold. Of those, 27 are present-day and 26 more have mean dates within the last 5,000 years. **The oldest group mean is 35,208 years ago**, at least 9,792 years younger than the interval of interest. This is a limitation of the location analysis. Older genomes also enter the original research in other roles. Local continuity over tens of millennia is doing substantial work here.

![Map showing a southwest Asian peak moving south with dated samples and north after dropping the oldest six groups.](oahub.png)

For each candidate I correlate travel distance with KB across groups. A higher positive value is a closer fit to the proposed gradient. This reverses the paper's sign convention of correlating distance with negative KB. Reference locations are illustrative points chosen to compare regions already discussed in the literature. They are neither settlements nor independent predictions.

| Groups | n | Levant | Zagros | Gulf basin | Southern Caspian | Arabia |
|---|---:|---:|---:|---:|---:|---:|
| All above 75% | 81 | .225 | .333 | .335 | .325 | .304 |
| Centre both variables within age bands | 81 | .303 | .402 | .408 | .389 | .387 |
| Older than 5,000 years | 28 | .621 | .810 | .826 | .783 | .797 |
| Present-day only | 27 | .583 | .600 | .604 | .576 | .607 |
| Remove six oldest groups | 75 | .228 | .345 | .334 | .342 | .303 |
| Relax threshold to 50% | 111 | .137 | .343 | .405 | .360 | .319 |

Within each row the same groups enter all locations. Across rows the geographic distribution, ages and ancestry mixtures change together. The stronger correlation in the older subset could reflect which parts of the continent are represented. Relaxing the threshold also raises the Indus reference to .439, above the Gulf, in a regime where component estimation is less secure.

**The Gulf and Zagros exchange places.** Drop each occupied 10° geographic block in turn. Across 23 deletions, Zagros minus Levant stays between +.073 and +.146, while Gulf minus Zagros ranges from −.006 to +.010. The ordering also flips for 5° and 20° deletions. The blocks share data and historical ancestry. These ranges measure sensitivity, with no confidence level. The score is a correlation, never a fraction of ancestry explained.

### What changes with the route?

I used [GMT Earth relief](https://www.generic-mapping-tools.org/remote-datasets/earth-relief.html) at ten arc minutes averaged to half-degree cells. The main scenario uses elevations above −80 m as potential land and charges five times as much per kilometre across lower terrain. This arbitrary penalty allows crossings. The graph links eight neighbours and averages costs at the ends. I scan 15–45°N and 25–75°E, restricting candidates to within 2,000 km by air of a retained group. Travel paths can extend beyond the search window. The paper used overland distances. This is an independent sensitivity study.

* Moving the elevation cutoff to −50 or −100 m leaves the full-sample maximum in the same cell near 29°N, 53°E. With unrestricted straight-line distance it moves south to about 19°N, 54°E.
* With land routes alone, snapping to connected mainland within 100 km retains 78 groups. The peak is near 29°N, 53°E again. Charging 50 times as much for water while keeping isolated samples lowers the peak correlation to .110. Extreme costs can make a few crossings dominate distance.
* The white contour marks a descriptive difference of .02 from each panel's peak. In the main case the cells inside that tolerance span 20.5° of latitude and 17.5° of longitude. The exact best cell has little geographical precision.

The raster omits ancient rivers, local sea-level change, sedimentation, ice, slope costs, changes in the Caspian and the technology of crossing. A shelf exposed at low sea level can be a river corridor far from the open sea. A [Gulf refugium](https://doi.org/10.1086/657397) and a maritime innovation centre make different claims. A genetic fit over the modern Gulf cannot distinguish them.

## A hub can move as habitats change

I also ranked the **modelled total carrying capacities** in Supplementary Data 14 at 13 two-thousand-year steps from 70 to 46 thousand years ago. Among the Plateau, Anatolia, Arabia, Caucasus and Levant, the Plateau leads at all five steps from 70 to 62 and all three from 50 to 46. **Anatolia leads at every step from 60 to 52.** The Plateau estimate falls from 7,529 at 70 to 2,146 at 56 and recovers to 4,939 at 46 thousand years.

North India exceeds the Plateau at every step in the seven-region table. North Africa exceeds it at eight. These are averages from a productivity model applied over unequal areas. The dates are correlated, the uncertainty ranges overlap, and there is no count of occupied camps or direct measure of marine production. The authors report only one local Iranian validation point for the palaeoclimate data. A large potential population need not be central to movement.

My working history has groups moving among uplands, rivers and shifting estuaries as conditions change. A boat route or seasonal meeting ground could spread knowledge far beyond the number of people who migrated. Conversely a productive inland refuge could send many descendants outward while borrowing technology from smaller coastal communities. [Marine objects found inland](../ecology/INLANDLIMPETS.md) illustrate that distinction in a separate African setting. The evidence here cannot date a civilisation, identify the birthplace of behavioural complexity or assign the later expansion to a single shore.

## Replay

Run `sh replay_oahub.sh` here with curl, uv and elan. It checks both input hashes, regenerates the [map](oahub.png) and [full output](oahub.txt), runs [tests](test_oahub.py) and checks [Lean](OoAHub.lean). A local input directory with `earth.grd` and `hub.xlsx` can be passed as an absolute path. The [analysis](oahub.py) includes the reference coordinates, thresholds, block deletions and age bins (present, 1–5,000, 5,001–10,000, 10,001–20,000 and older). Lean checks date subtraction, within-group centring and an additive allocation identity. It makes no claim about which historical geography is correct.
