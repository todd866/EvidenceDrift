# Did burial customs travel with people?

> **Working reanalysis · open for review.** AI-assisted reconstruction of a published archaeological analysis. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Mortuary%20contexts). Additional genetically sampled burials and deposits from the same region and period would help separate local traditions from population history.

[Compare ornament choices across graves and occupation sites](BEADMAP.md)

**Some communities appear to have kept local ways of treating the dead as their ancestry changed.** At Goyet in Belgium, seven Gravettian records assigned mixed ancestry share the same broad classification as two earlier records. In southern Europe, both Věstonice and Villabruna groups include cave burials despite a change in ancestry. These observations fit a history in which newcomers adopted local obligations toward the dead. They also fit persistent differences in cave availability, preservation and excavation.

[Posth and colleagues](https://doi.org/10.1038/s41586-023-05726-0) discuss these possibilities explicitly. We asked how well their data distinguish them. The communities who arranged a funeral could include people from different families and places. A decorated body records decisions made by survivors. Its genome alone tells us little about who made those decisions, whether gifts reflected rank, or how the community settled disputes.

## What the sample can distinguish

We counted the three Gravettian genetic labels in [Supplementary Data 3, sheet H](https://pmc-oa-opendata.s3.amazonaws.com/PMC9977688.1/41586_2023_5726_MOESM5_ESM.xlsx). The authors distinguish burials from other deposits attributed to human activity. Both can reflect deliberate treatment.

| Label | Records | Localities | Burials | Goods or ornaments | Ochre | Regions |
|---|---:|---:|---:|---:|---:|---|
| Věstonice | 8 | 5 | 8 | 8 | 7 | Central-east, south |
| Fournol | 5 | 5 | 1 | 2 | 0 | West, southwest |
| Věstonice/Fournol | 7 | 1 | 0 | 0 | 0 | Central-west |

The contrast is striking. **None of these five regions contains two of the three labels in this subset.** A model with a separate effect for each region can absorb any proposed contribution of genetic cluster without changing a single prediction. More specimens from the same combinations would leave that problem intact. All seven mixed records represent one locality, [Goyet](GOYET.md).

The detail also matters. [Ostuni 1](OSTUNI.md) and [Paglicci 12](PAGLICCI.md) account for both southern Věstonice records. Both include goods or ornaments and ochre. The data reduce a complex assemblage to presence or absence. They cannot distinguish a few objects from hundreds of shells or tell us how far each object travelled.

![Burial counts by region and genetic cluster alongside a comparison of the first component with and without the four explicit context classifications.](mortuary.png)

Left, the full sample spans multiple periods. WE, SWE, CWE, CEE, EE and SE denote western, southwestern, central-western, central-eastern, eastern and southern Europe. Blank cells have no observations. Right, larger circles represent more records with the same coordinates.

## Reconstructing the published figure

[Supplementary section 13 and Table S4](https://pmc-oa-opendata.s3.amazonaws.com/PMC9977688.1/41586_2023_5726_MOESM1_ESM.pdf#page=108) describe 48 included specimens. We find **47** in the input sheet, the output sheet and the printed table. These 47 reproduce all 329 reported component scores and 56 variable loadings within rounding after aligning axis signs. The first and third components explain 40.08% and 16.62% of variation respectively. We cannot identify an additional specimen from these materials.

Four mutually exclusive columns encode burial or other deposit in a cave or in the open. The sign of the first component agrees with the burial distinction for all 47 records. That agreement partly reflects the choice of inputs. We removed all four columns and repeated the principal component analysis on goods or ornaments, ochre, human-made marks and the authors' coding of evidence for cannibalism. The first component still separates **43 of 47** by sign. Goods and ochre alone give 41 of 47. We oriented each axis toward the observed burial labels. These are descriptive fits on the same records. The remaining features may also have influenced the archaeological classifications.

## Predicting a locality left out of the analysis

We grouped the 47 rows into 27 locality bins. We kept each locality together across periods, including all ten Goyet records. For each held-out row we predicted a binary trait using the average among other localities with the same label. Each contributing locality has one vote, equal to its mean for the matching rows. We add half a positive and half a negative vote, giving a prediction of .5 when there is no match. We average squared probability errors first within each held-out locality and then across localities. Smaller scores are better.

| Information used | Rows with a match elsewhere | Burial | Goods or ornaments | Ochre |
|---|---:|---:|---:|---:|
| All other localities | 47 | .266 | .266 | .267 |
| Region | 47 | .098 | .263 | .212 |
| Genetic cluster | 37 | .070 | .241 | .175 |
| Same region and cluster | 34 | .096 | .209 | .205 |

The genetic labels predict burial better than regional labels under this rule. The difference shrinks from .028 to .008 when scoring only the 34 records with matches for every rule. On those records region alone predicts goods better than cluster alone. Both labels also encode history because the groups span different periods.

**One uncertain classification reverses the burial ranking.** The authors explain that context at Reclau Viver in Spain was too insecure to assign a cave burial. Keeping their deposit code gives the cluster advantage above. Treating it as a hypothetical burial gives geography an advantage of .034. Combining the nearby Mollet III and Reclau Viver caves in one locality still gives a reversal. With the original coding, omitting either Maszycka or Reclau Viver entirely also reverses the ranking. The cluster advantage for ochre survives all 27 single-locality omissions in the original grouping.

A useful next comparison would match archaeological contexts across ancestry groups in the same catchment and period, including the probability of recovering a genome. Otherwise shared practices, mortuary decisions and recovery conditions remain intertwined.

## Reproduce

Run `sh replay_mortuary.sh` here with curl, uv and Lean via elan. The [code](mortuary.py) checks both source hashes, reads numerical cells and compares the PDF scores. The workbook reader warns about an unsupported extension. Formatting is unused. The [report](mortuary.txt) includes alternative smoothing weights, cross-locality comparisons and sensitivity results. [Tests](test_mortuary.py) check locality exclusion, label overlap and the reversal. [Lean](Mortuary.lean) checks the conditional identity for additive scores. The [replay](replay_mortuary.sh) also checks the figure. No new genetic clusters were inferred.
