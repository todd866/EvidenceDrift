# Who got wet when the whole settlement ate fish?

> **Working reconstruction · open for review.** AI-assisted comparison of published site summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Babitonga%20ears%20and%20diet). A catalogue linking burial phases, ear observations and dietary samples would change this comparison most.

At Enseada I in southern Brazil, archaeologists recorded 28 whole bone hooks and 36 fragmented examples. At nearby Forte Marechal Luz the corresponding counts are 16 and seven. Some pieces may have broken during manufacture. These are counts from different excavations, with no common measure of effort. Still, the [regional fishing gear review, pp. 145–146](https://periodicos.ufpel.edu.br/index.php/lepaarq/article/download/16505/10747/) puts fishing equipment at two places where researchers found very few bony growths in adult ear canals.

**Eating from the sea, working on the water and regularly immersing the head can have different social distributions.** A household can receive fish through sharing or exchange. A crew can fish with lines or nets from shore or a boat. Even people who enter the water together can experience different levels of cooling. This matters when trying to infer a history of swimming from a coastal skeleton.

## Five places around Babitonga Bay

I matched site names in [Okumura, Boyadjian and Eggers, Table 1, pp. 187–188](https://revistas.usp.br/revmae/article/download/89718/92534), their [621-skull study, Table 1](https://pubmed.ncbi.nlm.nih.gov/17915669/) and the [dietary model summaries](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-021-02888-7/MediaObjects/41598_2021_2888_MOESM3_ESM.xlsx) from [Toso et al.](https://doi.org/10.1038/s41598-021-02888-7). The first ear study counts the right canal only. The second counts skulls with at least one recorded growth. The collections may overlap substantially. I keep their counts separate.

| Candidate site match | Affected right canals | Affected skulls | Diet samples | Estimated marine and brackish share of protein |
|---|---:|---:|---:|---:|
| Enseada I | 0/20 | 0/22 | 5 | 77%, 68% |
| Forte Marechal Luz | 1/12 | 1/14 | 26 | 69%, 64% |
| Espinheiros II | 5/9 | 5/9 | 2 | 72% |
| Morro do Ouro | 5/31 | 7/37 | 22 | 54% |
| Rio Comprido | 14/24 | 17/31 | 17 | 63% |

The paired protein means are for non-ceramic then ceramic contexts. The ear tables lack that split. I provisionally matched Enseada to Enseada I, Ilha de Espinheiros II to Espinheiros II and grouped the three Rio Comprido labels as in the dietary model. I kept southern Cabeçuda separate from northern Cabeçudas. These are place-level comparisons. No individual or generation is known to match across the samples.

At Enseada even the lower protein mean exceeds Rio Comprido's by five points. No mixture of the two published means reverses that ordering. Yet the ear contrast goes the other way by about 55–58 percentage points. The contrast is exploratory and selected after looking at the data. The protein estimates have overlapping model ranges. For instance, the middle halves of the ceramic Enseada and Rio distributions span 62–75% and 56–73%. The sample of five at Enseada alone rules out any confident estimate for the wider population.

## Does the pattern extend along the coast?

I compared the ranks of affected fractions with site means of measured collagen carbon and nitrogen isotope ratios. I used [the two human sheets in Supplementary Information 2](https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-021-02888-7/MediaObjects/41598_2021_2888_MOESM2_ESM.xlsx), giving each site one rank and pooling periods within sites. Of 268 isotope rows, 260 from 13 candidate places match ear tables. Casa de Pedra and Galheta IV lack matches. Raw isotope ratios reflect food webs and local baselines. They are imperfect substitutes for marine consumption and cannot estimate swimming time.

| Sites | Carbon, right / skull | Nitrogen, right / skull |
|---|---:|---:|
| All 13 | +0.30 / +0.23 | −0.04 / −0.15 |
| 10 with at least five observations in each series | +0.27 / +0.15 | +0.13 / −0.06 |
| 11 excluding Enseada and Rio Comprido | +0.43 / +0.33 | +0.22 / +0.06 |
| Five bay sites | −0.20 / +0.10 | −0.70 / −0.60 |

There is some positive association with carbon across the wider coast. Removing the striking pair strengthens it. The negative nitrogen pattern in the bay travels poorly. Five sites are too few to separate local economic differences from age, sex, wind, water temperature, preservation or when the samples accumulated. The [within-site diet comparison](../diversity/BAYDIET.md) shows why pooling centuries can also obscure changes at a single settlement.

## Three histories worth keeping

* **Specialised crews.** Give two hypothetical villages 100 equal protein rations each. Ten people supplying 68 marine rations produce 6.8 each. Thirty supplying 63 produce 2.1 each. A few productive households could feed more people and gain bargaining power while exposing fewer workers. That requires more than three times the output per worker in this illustration. There is no evidence here for those crew sizes or a monopoly.
* **Different work or weather.** Similar numbers might fish but use different gear or work in different seasons. Water entering the ear, wind and cold can affect development of these growths. [The ear study](https://pubmed.ncbi.nlm.nih.gov/17915669/) itself stresses environmental variation. A food-sharing explanation has to compete with this one.
* **Different people preserved.** Burials might favour a family that held rights to a landing or visitors from elsewhere. The [dated-site inventory](../diversity/MOUNDCOUNTS.md) shows how a few excavations dominate the regional sample. Even an accurate diagnosis would describe the people who were recovered.

For the much older coastal question, I would allow marine food and technical knowledge to reach a larger population than the one routinely immersed. That weakens the inference from a marine diet to widespread selection for swimming. It also weakens the inference from a skull without ear growths to an inland life. [The few fossils with both brow and ear observations](BROW_EAR.md) need evidence of what tasks exposed particular people before they can distinguish inherited anatomy from differences in work.

## Reproduce

Run `sh replay_wetears.sh` here with curl, uv and Lean via elan. The [script](replay_wetears.sh) retrieves the two dietary workbooks. [Code](wetears.py) checks hashes, uses manually transcribed aggregate ear counts and computes Spearman correlations, leave-one-site checks and illustrative two-sided Fisher comparisons for the selected pair. Those tests assume independent people and do not adjust for choosing that pair. [Output](wetears.txt) · [tests](test_wetears.py) · [Lean](WetEars.lean) checks the mean ordering, output ratio and the ordering of expected marker counts under common baseline and excess risk with equal population size. No historical probabilities are fitted.

Dietary data credit to Toso et al. under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). New aggregate analysis. No individual records or site coordinates are distributed.
