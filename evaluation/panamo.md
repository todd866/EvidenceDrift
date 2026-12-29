# Which analysis counted as the result?

A registry search for [trials with primary analyses on both sides of .05](channels.md) led us to PANAMO. What makes this case useful is that the regulator explains why it preferred an analysis that differed from the final plan.

The outcome was death within 28 days among critically ill patients with COVID-19 receiving invasive mechanical ventilation. The [trial report](https://pubmed.ncbi.nlm.nih.gov/36087611/) gives 54 deaths among 177 participants assigned vilobelimab and 77 among 191 assigned placebo. These counts alone cannot reproduce a time-to-event analysis, which depends on when deaths and censoring occurred.

## Same endpoint, different statistical questions

[Appendix Table 5a, printed page 14](https://pmc-oa-opendata.s3.amazonaws.com/PMC9451499.1/mmc1.pdf#page=15) lists seven analyses. Six give nominal p values below .05. The exception is the final primary analysis.

| Method | Contributors reported in appendix | Estimate | Reported p |
|---|---:|---:|---:|
| Cox, stratified by site, final primary | 307 | HR 0.728 | .0941 |
| Cox, no site stratification, original protocol | 368 | HR 0.674 | .0266 |
| Cox, site random effect | 368 | HR 0.648 | .0181 |
| Cox, stratified by country | 368 | HR 0.613 | .0067 |
| Cox, stratified by ordinal scale | 368 | HR 0.668 | .0236 |
| Logistic regression with imputation, planned sensitivity | 369 | Risk difference −11 points | .0293 |
| Log-rank | 368 | — | .0407 |

These are dependent analyses of one experiment. Three appear in the [registry's phase III primary mortality analysis field](https://clinicaltrials.gov/study/NCT04333420?tab=results). The registry explains that 61 participants came from sites without deaths or single-patient sites with a death. They contributed no within-site comparison to the stratified Cox estimate. Their records were still in the analysis set.

## Can the change be explained by precision alone?

The site-stratified 95% interval was 0.502–1.056. The unstratified interval was 0.476–0.955. The second interval is narrower on the log scale, but its centre also shifts.

Under a symmetric log-Wald approximation, pair a centre *m* with an interval's multiplicative half-width √(U/L). Its new upper endpoint is below one exactly when *m²U < L*.

| Diagnostic recombination | Upper endpoint | Approximate two-sided p |
|---|---:|---:|
| Keep the stratified estimate and use the unstratified precision | 1.031 | .074 |
| Keep the stratified precision and use the unstratified estimate | 0.978 | .038 |

[The calculation](mortality_model.py) uses no individual records. Lean checks the threshold decisions over the rounding ranges of the printed numbers in [`swapPrecision`](../lean/MortalityModel.lean#L39) and [`swapEstimate`](../lean/MortalityModel.lean#L34). Every positive common integer refinement is allowed.

**Changing precision alone does not cross the threshold in this calculation. Changing the centre alone does.** The combinations are algebraic diagnostics. We have not refitted either model or isolated the effect of the 61 participants. Stratification changes the risk sets and may change the estimand.

## How the same evidence reached three institutions

1. The [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9451499/) calls the unstratified method predefined and reports both estimates. Appendix Table 5a ties that method to the original protocol. The [final analysis plan](https://pmc-oa-opendata.s3.amazonaws.com/PMC9451499.1/mmc1.pdf#page=336), section 7.8.1.1, specifies site stratification for confirmatory testing. The [change log](https://pmc-oa-opendata.s3.amazonaws.com/PMC9451499.1/mmc1.pdf#page=327) records FDA feedback. The registry labels the unstratified result post hoc.
2. The [FDA review, pages 28–29](https://www.fda.gov/media/167044/download#page=28), describes the regulatory advice, the sparse sites and the decision to rely primarily on the unstratified result. The agency considered that analysis more reliable under the observed enrolment pattern. This was an [emergency use authorisation decision](https://www.fda.gov/drugs/drug-alerts-and-statements/fda-authorizes-gohibic-vilobelimab-injection-treatment-covid-19).
3. The [European assessment, pages 113–114](https://www.ema.europa.eu/en/documents/assessment-report/gohibic-epar-public-assessment-report_en.pdf#page=113), explicitly records that the pivotal trial missed its primary endpoint. The [European authorisation](https://www.ema.europa.eu/en/medicines/human/EPAR/gohibic) was granted under exceptional circumstances with further evidence required.
4. The [IDSA guideline section reviewed in February 2025](https://www.idsociety.org/practice-guideline/covid-19-guideline-treatment-and-management/) summarised a mortality HR of 0.73 (0.50–1.05), rated the evidence low certainty and limited its recommendation to use in a clinical trial. The panel also considered other therapies and evidence beyond this one article.

An AI record that stores only “prespecified = yes” or “significant = yes” cannot reconstruct this sequence. A useful record needs the plan version, role in testing, contributing risk sets, model, time horizon, decision maker and decision standard. Regulatory permission, a positive confirmatory test and a guideline recommendation are separate claims.

We selected this example after seeing the registry results. It demonstrates a route from analysis choice to an institutional decision. It cannot show how often the route is used, that changing one p value would reverse policy, or what clinicians actually did. Codex inspected the appendix and public records. Gemini assessed transcribed passages and the table. No human verification has been recorded.
