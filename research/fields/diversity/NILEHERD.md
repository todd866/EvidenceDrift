# Can ancient East African herders tell us which side of Sinai?

> **Working source audit · open for review.** AI-assisted reanalysis of published summary statistics. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Nile%20herders). Replicate weights or covariance matrices would check the uncertainty calculation directly.

**In seven models that use both references, the standard error for their difference is 17–20 times that for their sum.** A genetic connection spanning northeast Africa and southwest Asia can be much easier to see than the geography of the population carrying it. These are Holocene examples. They illustrate a difficulty in reconstructing earlier population movements without dating or locating the main expansion out of Africa.

[The Old Kingdom Egyptian genome study](https://www.nature.com/articles/s41586-025-09195-5) reports that Nuwayrat can fit as well as Chalcolithic Levantine groups for one component of ancient East African pastoralist ancestry. We asked how often that works for the *same individual*, and what happens to the estimate when we change the reference.

## Holding other sources fixed

The [supplement, section 4, printed page 58](https://pmc-oa-opendata.s3.amazonaws.com/PMC12367555.1/41586_2025_9195_MOESM1_ESM.pdf#page=59) describes rotating references and a reporting threshold of p > 0.05. We counted each individual once in [Table 12](https://pmc-oa-opendata.s3.amazonaws.com/PMC12367555.1/41586_2025_9195_MOESM4_ESM.xlsx), sheet “qpAdm East Africa”. Our main set uses Kenya_EarlyPastoralN, Kenya_PastoralN, Kenya_PastoralN_Elmenteitan and Tanzania_PN. Four of 28 have no reported fit. Across the other 24, every one of 113 reported fits includes at least one of the two references.

| Among models using one of the two references at a time | Individuals |
|---|---:|
| Only Nuwayrat appears | 4 |
| Only the Levant appears | 5 |
| Either appears, but with different partners | 2 |
| Either appears with identical partners | 13 |

All 13 matched cases work with Mota and Dinka as the two other sources. Changing from the Levant to Nuwayrat raises the fitted share in **all 13**, by 3.44–5.24 percentage points (median 4.22). A reference that itself carries related ancestry in different proportions can require a different weight. Changing a rotating source can also change the comparison panel. The estimated shift describes the published fits, with no causal interpretation.

Seven individuals have a matched pair with Dinka alone as partner. Raising the threshold to 0.10 leaves 10 matched cases across any partners among 19 with fits, and 0.20 leaves 6 among 18. Splitting the original 28 by marker count gives 6 and 7 matched cases in the lower and upper halves. Adding Kenya_IA_Pastoral and Tanzania_PN_IA gives 16 matches among 29 with fits. Across the full sheet, including other periods and regions, 25 of 41 with fits match and nine admit a model with neither reference. The latter count is zero in the main set.

## When both references enter together

![Within seven fits the combined share has a standard error of 3.6 to 7.5 points and their difference 64.6 to 132.9 points.](nileherd.png)

These seven fits each include Nuwayrat, Levant and Dinka. They can overlap the counts above. An eighth joint fit is labelled Kenya_LIA and excluded here. Call the three weights E, L and D. If their reported standard errors use common replicates constrained to sum to one, then E + L = 1 − D in every replicate. Hence

    Var(E + L) = Var(D)
    Var(E − L) = 2 Var(E) + 2 Var(L) − Var(D)

The implied correlations between E and L range from −0.99955 to −0.99836. The median within-fit ratio of standard errors is 18.10. Large errors can exceed the physical range of a share in an unconstrained linear calculation. These are conditional precision estimates, excluding uncertainty about reference choice. We have no replicate file to verify the assumption.

The paper's broad interchangeability claim holds in many cases. It would be a mistake to treat the remaining single-reference cases as decisive assignments. A missing row does not give a rejection p-value, and passing a cutoff gives no probability that a migration occurred. Neither the two proxies nor their sum uniquely identifies a community. A population living between sampled sites, contact over generations and multiple migrations remain possible. To infer a durable hub we would need successive dated samples along the Nile, Red Sea and Levant together with independent evidence for movement of materials and knowledge. [Egyptian continuity poses a related problem](NILETIME.md).

## Reproduce

Run `sh replay_nileherd.sh` here with curl, uv and Lean via elan. The [script](replay_nileherd.sh) downloads the workbook into temporary storage. [Python](nileherd.py) checks its SHA-256, regenerates the [counts](nileherd.txt) and chart and runs [tests](test_nileherd.py). In the output, “alone” excludes the other focal reference, “both-alone” counts separate fits, and the background filter affects only these separate fits and matching. [Lean](NileHerd.lean) checks the conditional variance bound in integer units and the counting identity. It makes no claim about the demographic history.
