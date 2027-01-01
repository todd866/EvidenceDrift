# How much contact disappears below a DNA length cutoff?

> **Working reanalysis · open for review.** AI-assisted audit of a public estimator and aggregate results. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Tract%20length%20audit). Especially useful would be the exact production version and an end-to-end calibration by tract length.

A person in Africa can share a stretch of DNA with a Neanderthal for two quite different historical reasons. Early members of our lineage could have contributed DNA to the Neanderthal population. Or people whose ancestors had received Neanderthal DNA could have carried it back into Africa. Both journeys could have happened. Counting matches alone collapses the distinction.

[Harris and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC10841429/) tried to separate those directions. Their strongest evidence for multiple return paths comes from the DNA **around** the inferred Neanderthal segments. In their East African samples with substantial inferred return ancestry, the surrounding DNA showed the greatest enrichment for matches to Levantine references. In their Fulani sample the strongest matches were to North African Berber and European references. These panels approximate ancestry. They cannot identify the departure ports, intervening populations or dates.

The authors also report that the inferred Neanderthal fraction tracked modelled ancestry from outside sub-Saharan Africa across individuals (R² = 0.8947). Both estimates use the same genomes. The association cannot tell us what fraction of the entire Out of Africa signal comes from return migration.

## What survives the filter

DNA exchange leaves segments that recombination breaks up over generations. Harris et al. imposed a minimum of 50,000 base pairs (50 kb). Their two categories are AMHIR for modern human ancestry in Neanderthals and NIR for the reverse direction. In the [archived XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC10841429.319/PMC10841429.319.xml) we could reproduce 11 Table 1 rows. The discussion also covers Amhara, absent from that table extract.

* Eight rows without a fitted NIR length give mean NIR totals between 0 and 4.03 million base pairs per individual. Missing fits cannot be read as zero ancestry.
* The three rows with fitted NIR lengths give 15.85–21.90 million. This is a descriptive split by availability of a fit, which itself depends on how much sequence was detected. It supplies no independent test of population differences.

We checked the [released estimator](https://github.com/TishkoffLab/Neanderthal_NHR_Manuscript/blob/6c4183d9195dae6615c51453864919fcdec5ee91/SupplementalFile2_mle_estimator.py#L59-L94) and its [second calculation](https://github.com/TishkoffLab/Neanderthal_NHR_Manuscript/blob/6c4183d9195dae6615c51453864919fcdec5ee91/SupplementalFile2_mle_estimator.py#L202-L237). **Both discount the length of missed segments twice under the ideal exponential model.** The count calculation is sound. The issue is the mean assigned to a missed segment.

Let L be the original exponential mean, c the cutoff, q = exp(−c/L) the retained count fraction, p = 1−q and n the detected count. For perfect detection above c and none below it, the expected missed count inferred from n is np/q. The script's Calc2 equals the integral of length times the original density from zero to c.

    M = E[X · 1(X < c)] = L − q(L+c)
    average length among missed segments = M/p
    missing length in script = (np/q) M
    model estimate           = (np/q) M/p = nM/q

Averaging over the original population assigns zero to every detected segment. Multiplying that average by the number missed introduces an extra factor p. Per detection the expected observed length is L+c and total length is L/q. The resulting fractional shortfall in **total** sequence is q[1−q(1+c/L)].

At the paper's 33,287 bp example the expected detected sequence per call is 83,287 bp. The script gives 134,752 bp after adjustment. The model gives 149,494 bp. In 500,000 synthetic draws, 111,243 cleared the threshold. Dividing the actual total by the number detected gave 149,738 bp, compared with 134,969 from the script formula and 149,711 from the conditional mean, holding L fixed.

Across the eleven published AMHIR scales the expected shortfall runs from 9.06% to 10.16%. Across the three NIR scales it runs from 9.46% to 10.02%. These are **model checks at published scales**. The full script rescales probability-weighted sequence using selected calls with different confidence cutoffs in the two directions. Actual detection varies with length, and the authors also investigate errors by simulation. We have neither confirmed the production revision nor rerun classification, masks, fitting or pooling. No adjustment to the published pooled 5.56–6.83% estimate for the Altai Neanderthal or to its inferred contact date follows directly. The authors' warning about age bias from missed short calls concerns a separate step.

## A history with twice as much contact DNA

Suppose two episodes produced exponential length scales of 15 and 60 kb. Give the shorter component 59.362% of **detected** calls. Their mean excess above 50 kb then equals 33.287 kb, exactly the single-exponential target before rounding. With the same detected count, the fitted single-exponential likelihood has the same sufficient statistics in both cases. Yet the expected total per detection rises to 305,707 bp. Many short segments never enter the sample.

| Original scales (kb) | Total bp per detection | Share of detections reaching 100 kb |
|---|---:|---:|
| 33.287 | 149,494 | 22.27% |
| 25 and 45 | 164,826 | 21.57% |
| 15 and 60 | 305,707 | 19.78% |
| 10 and 60 | 857,212 | 20.60% |

This direction is general within exponential mixtures. For detected weights wᵢ the total per detection is the weighted mean of f(Lᵢ) = Lᵢ exp(c/Lᵢ). Since f″(L) = exp(c/L)c²/L³ is positive, a single scale at the same mean excess gives the **minimum**. Very short components can require implausible amounts of hidden sequence. Genome size, overlap and plausible ancestry budgets constrain real histories.

The full distributions differ. Compare survival at several thresholds, calibrate detection and recombination by genomic region, and resample chromosome blocks before attributing curvature to repeated contact. [Li and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC12885488/) independently infer two waves into Neanderthals and estimate 2.5–3.7% human ancestry in the Neanderthals studied. Their lower estimate illustrates how much else changes between analyses. Our examples were constructed without fitting either study.

## What this says about a Southwest Asian hub

Repeated contact and return migration make a [Southwest Asian staging region](OOAHUB.md) historically consequential even if most earlier ancestry developed in Africa. Shared Neanderthal ancestry in [early Eurasian genomes](https://www.nature.com/articles/s41586-024-08420-x) helps place contact relative to dispersal. The [cobraa 80/20 fit](https://www.nature.com/articles/s41588-025-02117-1) concerns much deeper population structure shared across living humans. Neither fraction measures where technologies accumulated. A shore network could transmit skills across groups with little intermarriage. A large movement of people could also spread ancestry while losing local skills. Locating such a network requires independent evidence for repeated connections at the relevant ages.

## Replay

Run `sh replay_tractmass.sh` here with curl, uv and elan. The [script](tractmass.py) verifies both source hashes and isolates the two arithmetic functions. The [report](tractmass.txt) uses seed 971. [Tests](test_tractmass.py) check numerical integration, the zero cutoff, forward mixture weights and simulated totals. [Lean](TractMass.lean) checks only the sign of the fixed-unit arithmetic gap and the twofold comparison given rounded bounds. The exponential model, data extraction and historical interpretation remain outside the proof.
