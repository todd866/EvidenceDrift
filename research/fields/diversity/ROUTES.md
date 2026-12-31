# How much ancestral habitat separation could recent gene flow hide?

> **Working note · open for review.** AI-assisted demographic reanalysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Ancestral%20habitat%20assignment). These are model ceilings for two sample branches. No person's habitat is inferred.

[What survives when all dates use the same habitat map?](PAIRED.md)

Imagine coastal households and inland households around 100,000 years ago. Could two present-day sample branches each trace at least 80% of their ancestry to opposite habitats then? I gave each ancestral branch whatever coastal share would make that separation easiest, provided the same share applies to both sets of descendants.

**None of twenty published fits with exchange between the early stems permits that contrast for this pair.** Start the calculation with hypothetical lineages on the same two branches just 5,000 years ago and nineteen fits permit it. This change reflects recent ancestry in the models. It is not evidence that an 80/20 divide ever existed.

## What the ceiling measures

I used the [released fits](https://github.com/apragsdale/african-structure-paper/tree/1abc7eebce673f26d9dd80c3a0c34399677fedf4/demes_models) from the [structured stem study](https://doi.org/10.1038/s41586-023-06055-y). Start one random genetic lineage in the branch labelled Nama and another in the branch labelled Gumuz. At the target date each has a probability distribution over the branches then present. The labels identify starting points in a model. The same names cannot establish where people lived in the distant past.

Give branch i coastal probability hᵢ between zero and one. For distributions a and b, the coastal shares are A = Σ aᵢ hᵢ and B = Σ bᵢ hᵢ. The ceiling is the largest possible value of min(A, 1 − B). Exchanging the habitat labels and the two starting points leaves this number unchanged. If every branch had the same coastal share, there could be no contrast even if almost everyone lived on the coast.

| Starting lineages | Continuous exchange fit | Merger fit | Range over 20 fits | Fits allowing 80/20 |
|---|---:|---:|---:|---:|
| Present | 66.1% | 66.9% | 64.2–71.8% | 0 |
| 5,000 years ago | 82.4% | 85.9% | 78.8–86.5% | 19 |
| 20,000 years ago | 85.0% | 88.6% | 81.7–89.1% | 20 |
| 40,000 years ago | 88.5% | 91.5% | 85.8–91.9% | 20 |

The target stays at 100,000 years ago. The first two numeric columns are the main fits. The range includes nine variations of each. They reuse data and assumptions. Counts across fits are sensitivity checks, with no interpretation as probabilities. Ancient starts assume we know the starting branch exactly. No ancient genomes were substituted.

Three checks explain the result.

* **Recent contributions.** Keeping the start at the present and deleting only instantaneous ancestry inputs younger than 5,000 years raises the main ceilings to 81.7% and 84.8%. Nineteen of twenty then permit 80/20. Other rates stay fixed. These edited histories have not been refitted.
* **Mixed habitats.** Requiring every ancestral branch to be entirely coastal or entirely inland lowers the present-start ceilings to 59.4% and 55.9% in the main fits. The unrestricted calculation even lets branches with very small probabilities take the most favourable assignment.
* **Timing.** In the main merger fit, the present-start ceiling falls from 66.9% at 119,000 years to 59.2% at 120,000. The model puts an instantaneous joining event near 119,513 years. Its sharp step need not correspond to sudden physical displacement.

## What could the real landscape have looked like?

One compatible history has a widely shared coastal population whose descendants moved inland at different times. Another has households linked by marriage across fishing and hunting territories. A third has long-lived separation hidden **within** the model branches. For example, families living near a landing might preferentially send descendants along a maritime route while inland families in the same genetic branch supplied another route. Then a shared hᵢ can fail. The ceiling applies to the resolution of the fitted model.

The calculation cannot identify which branch lived by the sea, how far anyone moved or where a technology emerged. A high coastal share in both groups is compatible with every ceiling here. To discriminate among histories, pair evidence for local residence and food acquisition with dated genomes from comparable periods. The [Agulhas Plain example](../ecology/GRAZERS.md) illustrates why the location of today's shoreline can be misleading.

## Checks and a simultaneous event

The [calculation](routes.py) propagates single lineages backwards using matrix exponentials for exchange, with instantaneous updates for pulses and branch origins. At a query exactly on an event, it records the younger side. It checks the resulting distributions against msprime to absolute tolerance 0.000001. Both implementations use the same parsed files.

In the two [relaxed divergence files](https://github.com/apragsdale/african-structure-paper/tree/1abc7eebce673f26d9dd80c3a0c34399677fedf4/demes_models/validation_models/relaxed_divergences), a 1.5% contribution from NI to GBR coincides with the start of GBR. Tracing backwards, msprime 1.4.5 imports the split before the contribution, leaving no GBR lineages for that transfer. I applied the contribution first, then moved the remainder to the parental branch. Both orders appear in the [output](routes.txt). The change raises the two present-start ceilings by 0.164 and 0.152 percentage points. Neither crosses 80%. This check concerns our use of the exported files. It does not establish how the original study fitted them.

At an optimum we can balance A and 1 − B by increasing or decreasing weights until A + B = 1. Allocate that unit of combined probability in decreasing order of aᵢ/(aᵢ + bᵢ), skipping empty branches. An independent linear program checks the answer. The largest possible A − B is the total variation distance, the sum of positive differences aᵢ − bᵢ. [Lean](Routes.lean) checks this upper bound in integer units and the necessary inequality twice the target ≤ one plus that distance.

## Reproduce

The [manifest](stem-inputs.tsv) pins 23 model files. Three comparison histories outside the two exchange families appear only in the detailed output. Rows labelled gap and balanced give percentages by target year. Each final family row gives the year, minimum gap, minimum ceiling, maximum gap, maximum ceiling and count reaching 80%. No participant data are needed.

```sh
OPENBLAS_NUM_THREADS=1 uv run --python 3.13 --with-requirements stem-requirements.txt python routes.py > routes.tmp
diff -u routes.txt routes.tmp
lean +leanprover/lean4:v4.36.0 Routes.lean
```
