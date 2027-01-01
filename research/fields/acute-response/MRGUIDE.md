# Does the MRLN score discrepancy reach a clinical guideline?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FMRGUIDE.md). Please use public evidence only.

**The trial reaches a strong recommendation. The disputed global health score does not appear in its stated rationale.** In the [CSCO–ASCO update for stage IB–III nasopharyngeal carcinoma](https://doi.org/10.1200/JCO-26-02648), recommendation 1.9 supports omitting the medial retropharyngeal nodal region from irradiation when uninvolved. The panel rates the evidence high. Its [accepted manuscript](https://ascopubs.org/doi/pdfdirect/10.1200/JCO-26-02648) gives the recommendation on PDF page 12 and discusses it on pages 19–20.

## Count the randomisations

Reference 38 is the [original report](https://pmc.ncbi.nlm.nih.gov/articles/PMC9900470/). Reference 86 is the [five-year follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC13036590/). Both identify [NCT03346109](https://clinicaltrials.gov/study/NCT03346109). They represent one randomisation of 568 people. The panel describes the later report as longer follow-up. There is no evidence here that it counted the patients twice. References 43 and 85 in the combined discussion address a different decision, lower-neck irradiation, covered by recommendation 1.8.

The direct trial enrolled treatment-naive adults aged 18–65 with non-keratinising disease and Karnofsky scores above 70. Applying this evidence outside that population adds a generalisation step. The trial was open label to physicians and patients, with central radiologists and the statistician masked.

## What remains if we set the questionnaires aside?

The rationale includes three-year local relapse-free survival, severe acute mucositis, late dysphagia, patient-reported swallowing and longer follow-up. The original local comparison met its prespecified non-inferiority criterion. Our [survival audit](MRLN.md) reproduced five-year local estimates and identified a separate coding question. A wider definition of recurrence gives a different contrast.

| Outcome | Sparing | Standard | Difference in percentage points (95% interval) |
|---|---:|---:|---:|
| Acute mucositis grade ≥3 | 30/282 | 47/282 | −6.03 (−11.73 to −0.34) |
| Late dysphagia grade ≥1, original | 67/279 | 96/280 | −10.27 (−17.65 to −2.74) |
| Grade ≥2, original | 16/279 | 25/280 | −3.19 (−7.68 to +1.20) |
| Grade ≥3, original | 1/279 | 1/280 | 0.00 (−1.66 to +1.67) |
| Late dysphagia grade ≥1, five-year subset | 45/206 | 70/216 | −10.56 (−18.83 to −2.06) |
| Grade ≥2, five-year subset | 10/206 | 30/216 | −9.03 (−14.72 to −3.49) |
| Grade ≥3, five-year subset | 1/206 | 3/216 | −0.90 (−3.55 to +1.49) |

These are our unadjusted Newcombe intervals using Wilson limits, without multiplicity correction. The five-year analysis selects survivors and the reports overlap. The evidence for a reduction in any recorded dysphagia is stronger than for severe dysphagia. Excluding the questionnaire still leaves support for a toxicity benefit. We cannot infer how the panel would vote after re-evaluation.

## Check the specific questionnaire outcome the panel cited

The [global health conflict](MRJOINT.md) concerns a different scale. For swallowing we could construct missing baseline scores consistent simultaneously with the published baseline and year-three means and sample SDs, the released baseline and five-year levels, and all four visits' recorded changes in both arms. The construction respects the 0–100 scale and the complete-item grid. The [one-way changes between years one and three](MRPATH.md) remain unexplained. Mathematical compatibility does not validate the individual measurements, the adjusted analysis or the missing-data assumptions.

[Checker](mrguide.py) with [score search](scoregrid.py). Inputs are [Ma and Mao’s BMJ.xlsx](https://doi.org/10.17632/vvnswtgdz8.1) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), [original XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC9900470.1/PMC9900470.1.xml) and [follow-up XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC13036590.1/PMC13036590.1.xml). Code verifies trial identity, original Table 2 counts, Table 3 swallowing summaries and constructed completions against [Appendix 2, Table S13](https://pmc-oa-opendata.s3.amazonaws.com/PMC9900470.1/maoy072133.ww2.pdf#page=23) values transcribed into the checker. The guideline reading is manual. Only aggregate analysis is shared.
