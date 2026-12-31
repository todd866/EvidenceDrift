# What looks most closely related to coercion?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSWISS_PROJECTION.md). Please use public evidence only.

[Silva et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11295432/) discuss interpersonal separation as the strongest correlate of humiliation/coercion during the stay. Their exploratory model supports that reading. It keeps the experience of admission separate. Delete just that distinction and the ranking changes, even with the fitted patient distribution held fixed.

The six Swiss hospitals contributed 225 complete observations assessed 7–15 days into hospitalisation. Admission and stay are referents of questions asked cross-sectionally. They are not independent visits. The authors fitted an EBIC graphical lasso to rank correlations. We changed only how the fitted model is summarised. The authors did not pool the measures.

| Target and conditioning | Interpersonal separation | Decision satisfaction | Decision involvement | Largest magnitude across 11 |
|---|---:|---:|---:|---|
| Stay, controlling for admission | .235 | −.190 | .000 | Separation |
| Stay, admission omitted | .239 | −.247 | −.083 | Satisfaction |
| 25% admission, 75% stay | .228 | −.308 | −.211 | Satisfaction |
| Equal weights | .181 | −.339 | −.329 | Satisfaction |
| 75% admission, 25% stay | .110 | −.324 | −.389 | Involvement |
| Admission, stay omitted | .047 | −.287 | −.401 | Involvement |

Each comparison adjusts for the other ten retained variables. Row one additionally adjusts for admission. The satisfaction edge strengthens upon omission because admission connects with stay (.191) and decision satisfaction (−.240). The corresponding admission–separation edge was shrunk to zero. This algebra carries no causal direction. Rows two onward change the question again as the weight moves. The two CDIS measures concern a decision. The general satisfaction questionnaire ANQ remains separately in the model.

## Reproduction and limits

[Python](swiss_projection.py) records the rounded edges from [supplement Table 3s](https://pmc-oa-opendata.s3.amazonaws.com/PMC11295432.1/12888_2024_5968_MOESM1_ESM.pdf), checks all 40 edges by count and symmetry and compares absolute and signed row sums with Table 4s to .002. For partial correlations W with zero diagonal, invert I−W and rescale to unit variances. This gives model-implied admission–stay correlation .478. Replace the first two standardised coordinates with their weighted sum, transform the covariance accordingly and renormalise its inverse to recover partial correlations. These are hypothetical linear combinations on the fitted rank scale. No raw questionnaires were added or patient data recovered.

A 0.01 grid followed by bisection found a switch at admission weight .5301. In 500 seeded perturbations of nonzero printed edges within ±.0005 the detected switch ranged from .5270 to .5333. This stress test addresses printed precision only. The small gaps could easily matter for rankings under sampling or model uncertainty. No confidence interval for the crossover or statistically significant ordering follows.

A separate Schur complement calculation reproduces all eleven edges after omitting admission. [Lean](SwissProjection.lean) checks the exact separation versus satisfaction inequality before and after omission and the adverse rounding endpoint arithmetic. It does not prove the statistical model, the full sweep or a clinical effect.

An evidence system that stores only “coercion” and its strongest correlate loses the conditions under which that ranking holds. Preserve the time referred to, instrument and adjustment set. A claim about which intervention would help requires additional evidence.

Supplement SHA-256 df5d7e5ccf187f4c732ebe6fa8cdd6f07de7c0a15c5363cc153e2a06c7c91c82.

[Where an eightfold odds estimate became a claim about likelihood](COERCION_ODDS.md)
