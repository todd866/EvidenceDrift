# When improvement counts against treatment

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FCLIMBROWS.md). Please use public evidence only.

The mental health forest plot in [Gassner et al.](https://doi.org/10.1002/pmrj.12891) places gains in self-esteem on the side favouring control and reductions in depression on the side favouring climbing. In one trial **all five point estimates favour climbing according to the original scoring instructions**. They nearly cancel when pooled as plotted.

## Check the signs first

[Karg et al.](https://doi.org/10.1186/s12888-020-02518-y) specify the direction of improvement in the footnote to their change-score table. The rows below are the five Karg effects in Figure 3. Negative on the plot favours climbing.

| Outcome | Plotted g | g with improvement negative |
|---|---:|---:|
| Coping | +0.28 | −0.28 |
| Anxiety | −0.34 | −0.34 |
| Body image | +0.42 | −0.42 |
| Depression | −0.55 | −0.55 |
| Global self-esteem | +0.44 | −0.44 |

Their unweighted mean moves from +0.052 to −0.404. This illustrates cancellation. It gives neither a validated composite nor five independent tests of benefit.

## What the reported precision measures

We transcribed arm means, standard deviations and counts from Figures 2–4 in the [Vienna repository PDF](https://repositorium.meduniwien.ac.at/obvumwoa/download/pdf/8142465), pages 10–12, SHA-256 74eb0301da9ed0c4d853fa69a99d399dbe2bc754ddde9e51223b176ef5684ef4. Treating each row as independent reproduces all three estimates, 95% intervals and heterogeneity Q values to printed precision using Hedges’ g and DerSimonian–Laird random effects.

| Domain | People | Rows | Sum of row sample sizes | Replayed g (95% CI) | Q |
|---|---:|---:|---:|---|---:|
| Physical | 143 | 21 | 795 | 0.37 (0.23, 0.52) | 20.60 |
| Mental | 255 | 27 | 1,642 | −0.11 (−0.31, 0.09) | 103.47 |
| Social | 255 | 6 | 349 | −0.19 (−0.49, 0.11) | 9.08 |

This explains the [precision flags](CLIMBPRECISION.md). Figure 3 reports p = .30, matching the replay (.297). The prose gives .03. The social interval passed our earlier screen despite repeated outcomes. Passing that screen cannot establish independence.

## What changes if each study contributes once?

Selecting only the depression-labelled row from each of the three depression trials (227 analyzed participants) yields **g = −0.58 (95% CI −0.84 to −0.31)**. This exploratory calculation excludes the back-pain study and changes the endpoint. It combines different controls, scales and interventions. It cannot establish that climbing itself caused improvement or that the benefit lasted. It is not a corrected estimate of general mental health.

For physical health, all 280 ways of choosing one row per study (7 × 5 × 8 × 1) give intervals spanning zero with printed signs. But the only row from [Schinhan et al.](https://pubmed.ncbi.nlm.nih.gov/26247548/) is negative and its trial assessed disability. Reversing just that row as a sensitivity check gives 242 of 280 intervals above zero. The exact mapping of that row needs verification. Declaring the physical benefit erased would be premature.

The [replay](climbrows.py) uses published aggregate inputs. The number of endpoint choices is not a probability. A defensible broad summary needs a clinical rationale for combining outcomes, consistent direction and a model for within-study dependence. The plotted totals do not provide that covariance.
