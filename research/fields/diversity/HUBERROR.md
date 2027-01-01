# Does a 75% ancestry cutoff give comparable accuracy across groups?

> **Working reanalysis · open for review.** AI-assisted check of published validation tables and manual transcription of selected simulation results. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Hub%20validation). Joint estimates of uncertainty across populations and reference genomes would help most.

[What did the archived simulation scripts implement?](HUBSIM.md)

**In one simulation, the authors recovered the correct order of two ancestral sources 389 times in 500 attempts. Swapping the mixtures assigned to those sources gave 494 correct rankings.** Both mixtures passed the mapping cutoff. That difference matters when a historical argument depends on the order of small genetic differences among [four Bronze Age groups](HUBOASIS.md).

[Vallini and colleagues](https://doi.org/10.1038/s41467-024-46161-7) use allele sharing with the ancient genomes Kostenki14 and Tianyuan to help infer where people lived after the main dispersal from Africa. Their method estimates the affinity of a western source after allowing for eastern and basal ancestry. The authors explain that small differences between sources and mixtures lacking basal ancestry can be particularly difficult. We checked how much variation remains at their mapping threshold.

## Which differences did the simulations resolve?

[Supplementary Data 9](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx) gives ten mixtures. Four have at least 75% western ancestry. Their western, basal and eastern percentages are (90,10,0), (80,20,0), (75,0,25) and (81,9,10). Each can occur on either branch. We transcribed all 16 ordered combinations in each panel of [Supplementary Figure 5, p. 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM1_ESM.pdf#page=7). Rows are WEC2, the source sharing less history with Kostenki14, and columns WEC.

| Panel | Difference in shared history | Lowest correct ranking | 75 vs 81 | 81 vs 75 | Lowest excluding 75 on both axes |
|---|---:|---:|---:|---:|---:|
| A | 3,000 years | 98.6% | 98.8% | 100% | 100% |
| B | 2,000 | 92.8% | 93.4% | 99.8% | 99.6% |
| C | 1,000 | 75.4% | 77.8% | 98.8% | 95.4% |
| D, alternative tree | 3,000 | 95.0% | 95.0% | 100% | 99.8% |
| E, alternative tree | 2,000 | 89.8% | 89.8% | 99.8% | 98.6% |
| F, alternative tree | 1,000 | 79.0% | 79.0% | 98.4% | 93.2% |
| G, C with common variants | 1,000 | 75.4% | 78.2% | 98.8% | 95.4% |

The stronger results at larger separations support the method's ability to recover broad order under the simulated histories. Removing the 75% recipe also removes the only eligible mixture without basal ancestry. We cannot assign the improvement to the threshold alone. The 500 replicates per scenario measure ranking performance. These percentages do not give probabilities for particular geographical origins.

## How closely do the four sites match?

The actual mapping rule concerns **estimated** shares. The recipes specify **input** shares. Comparing the two is an approximate check of coverage. None of the four estimates equals a recipe. DashtiKozy and SappaliTepe even lie outside the region spanned by blends of the four eligible recipes. Each recipe obeys 2 × (western percentage − 75) ≤ 3 × basal percentage. DashtiKozy gives 9.54 versus 4.18 and SappaliTepe 12.80 versus 9.66. Dzharkutan and Kashkarchi lie inside. The wider simulation also includes lower western fractions. Being outside this subset says little about accuracy on its own.

## A separate check with real chromosomes

Tables 7–8 report six artificial mixtures assembled from chromosomes. I reproduced the close forward agreement. The largest reported departure of observed divided by expected sharing from one is 0.0076. Inverting that calculation poses a different problem.

For mixture C the Sunghir contribution is 30.73% by marker count. Using the source values in Table 8 gives (0.5503 − 0.5422) / (0.5503 − 0.5177) = **24.85%** from Tianyuan sharing. Allowing half a last digit of rounding throughout gives 24.54–25.15%. Small differences in sharing matter because the sources are only 0.0326 apart. The recovered Kostenki14 score is .56641 against Sunghir's .55910. This diagnostic gives the inversion the known basal fraction and actual reference sources. All six mixtures fall below 75%. Mixture E has no western source, so its inferred western score is uninterpretable.

## What changes the Gulf comparison?

We used each of the six observed-minus-expected pairs as an illustrative shift in the two raw sharing scores, holding basal estimates, references and proxy choices fixed. Reversing the shifts checks the other direction. They are **stress tests**, with no evidence that these exact errors apply to ancient Central Asia.

* With the original 50 training groups unchanged, adding mixture D's pair (−.0024, −.0037) to the four test groups reverses the upland advantage under both distance measures. All four still pass. The other five pairs individually preserve the advantage with membership fixed.
* Applying that same D shift to training and test groups together and refitting on the same panel preserves the inland advantage. If we also recompute eligibility, ten groups change route under direct distances and the two-gateway model wins. This last result answers a different question about a changed sample.
* The [full calculations](huberror.txt) enumerate all 1,296 assignments of six shifts to four groups in each direction. These assignments carry no probability weights. The workbook supplies point estimates for the sharing scores. A realistic uncertainty calculation needs their joint variation, including dependence through common reference genomes and changes in who qualifies for the map.

Run `sh replay_huberror.sh` here with curl, uv and elan. The [replay](replay_huberror.sh) verifies input hashes and regenerates the report. [Python](huberror.py) includes the manually read cells. [Tests](test_huberror.py) check their summaries and an exact mixture round trip. [Lean](HubError.lean) checks a rounding bound, the ranking count difference and preservation of the recipe inequality under weighted addition. The checks cannot independently validate manual transcription or reproduce the original genome simulations.
