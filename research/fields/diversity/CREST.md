# What part of the face does the ancient marker predict?

> **Working comparison · open for review.** AI-assisted reanalysis of published aggregate statistics. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=BMP4%20facial%20ratios). An independent reading of Table 3 would be useful.

A crew could bring together adults with very different faces. Even if we recovered DNA from everyone at a landing, we would still have to connect the variants they carried to the parts of the face that took a load. One promising lead reaches a measured facial feature. **The reported association concerns the proportions of the lips. The study leaves the depth of the brow unmeasured.**

## An exact match across two studies

The [southern African genome workbook, files 10 and 13](https://pmc-oa-opendata.s3.amazonaws.com/PMC12872451.1/41586_2025_9811_MOESM3_ESM.xlsx) links four variants in three genes to the [neural crest terms](KIDNEY.md). One is BMP4 rs17563. The workbook gives a derived G frequency of 1 in seven ancient southern Africans, 0.353365 in the 208-person 1000 Genomes comparison and 0.642857 in the seven-person Juǀ’hoansi comparison. The first panel was selected for analysis and these sites were selected for fixation in that panel. These numbers cannot estimate the prevalence of a facial trait on the Cape, past or present.

A [Brazilian study of facial proportions, Table 3](https://www.frontiersin.org/journals/dental-medicine/articles/10.3389/fdmed.2025.1546295/full#T3) tested the same variant. The investigators used frontal photographs taken before orthodontic treatment. Of 58 adolescents included, 51 appear in the BMP4 genotype columns. The ratio divides the distance between the mouth corners by the distance between landmarks on the upper and lower lips. A difference could arise through either measurement.

| Genotype | Number | Mean ratio | SD |
|---|---:|---:|---:|
| AA | 24 | 2.71 | 0.49 |
| AG | 18 | 2.47 | 0.36 |
| GG | 9 | 2.96 | 0.53 |

Using the rounded summaries and the usual equal-variance model, the three-group test gives p = 0.03355, which reproduces the printed 0.034. I get about 0.030 for GG against AG using Tukey's adjustment for the three pairwise comparisons. The article cites 0.034 when discussing that pair. The table gives one p-value per ratio. I can reproduce it as the overall test and cannot tell which unrounded pairwise result was used in the text.

## What disappears when we count alleles?

Both homozygote means exceed the heterozygote mean. Regressing the ratio on zero, one or two G copies gives a slope of 0.0574 per copy and p = 0.527. The fitted line captures **6.22% of the between-genotype sum of squares**. The remaining departure from a straight line gives p = 0.0119 against the within-group variance. This is a retrospective description of the sample. It cannot establish a biological disadvantage to carrying one copy. Across the 64 corners obtained by shifting each printed mean and SD by half its last decimal place, the linear share ranges from 4.93% to 7.66%. These corners are a rounding check, not a confidence interval.

Take the same 36 G copies in 51 people. They could occur in 36 heterozygotes or in 18 GG individuals with everyone else AA. Holding the three printed means fixed as a thought experiment gives average ratios of 2.541 and 2.798. The arithmetic explains why even a known allele frequency can lose information about a trait. Neither arrangement is offered as a reconstruction of an ancient population.

## How much weight should the signal carry?

The study compared five variants on ten ratios. Four of 50 printed p-values are below 0.05, with a minimum of 0.028. A conservative Bonferroni screen clears none, even using just the ten BMP4 comparisons (threshold 0.005). Several ratios share landmarks. Treating every test as independent would overstate the opportunities for distinct discoveries. Tukey's adjustment within one ratio addresses a different set of comparisons.

There are two further checks on the published summaries.

* For BMP4 the ordinary Pearson Hardy–Weinberg statistic is 2.634, consistent with the reported 2.63. For BMP2 rs235768 the counts 0, 34 and 19 give 11.819 by the same calculation, compared with 10.81 in the text. I could not resolve the difference. It does not determine the BMP4 association.
* For WNT11 rs1533767 the AA column says two people. The lip row gives endpoints 2.31 and 3.00 and mean 2.55 in both the [PDF, page 5](https://www.frontiersin.org/journals/dental-medicine/articles/10.3389/fdmed.2025.1546295/pdf#page=5) and web table. With two observations the smallest midpoint allowing rounding is 2.650. The largest compatible printed mean is 2.555. These entries cannot all describe the same two measurements. This is a separate, non-significant lip row. I have not inferred a correction or changed any counts.

A [larger three-dimensional study](https://elifesciences.org/articles/49898v2) provides a possible comparison. I could not retrieve its full [summary archive](https://doi.org/10.6084/m9.figshare.10298396) or the GWAS Catalog copy (GCST009464). Independent replication of this exact contrast remains open. A per-allele result alone would address the linear component.

## Returning to the landing

A family could move inland, change its food preparation, recruit different allies and keep the same inherited variants. Another family could arrive from elsewhere and take up the same work. A frequency difference could survive either history. Even a reproducible effect on the lip ratio would leave open [which part of the forehead projects](../face/REPLICATION.md), how much bone lies behind it and who experienced repeated impacts. A frontal photograph loses depth in an ideal orthographic model. The real photographs also depend on pose and perspective. Neither provides the anatomical measurements a protective interpretation needs.

I would keep three records distinct when reconstructing a person who lived by the sea. The ancestry record describes relationships. The shape record describes anatomy at a particular age. The history of work and contests describes exposure over a lifetime. This marker connects two studies at the first step and supplies a tentative lead on one feature at the second. It supplies no account of the third.

## Reproduce

Run `sh replay_crest.sh` here with curl, uv and Lean via elan. The [runner](replay_crest.sh) checks [output](crest.txt) from the [aggregate calculation](crest.py) against both hash-checked sources using the [workbook pin](kidney.py). [Tests](test_crest.py) compare the summary calculation with synthetic individual measurements and check the frequency arithmetic. [Lean](Crest.lean) checks the dosage identity, the two-observation rounding conflict and loss of depth under orthographic projection. It does not verify the statistical model or predict a face.
