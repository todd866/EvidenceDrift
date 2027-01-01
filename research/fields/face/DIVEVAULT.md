# Do the diving markers also predict forehead shape or heel density?

> **Working reanalysis · open for review.** AI-assisted comparison of public association summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Diving%20and%20skeletal%20markers). A direct study of brow bone geometry, buoyancy and exposure to diving would answer different questions.

A family could introduce a physiological adaptation into a wider population through marriage. For that change to carry a lighter skeleton or smaller brow along with it, the traits would need some connection. I looked for one at seven previously discussed markers in two regions of the genome.

**None of 28 forehead comparisons reached even an unadjusted p of 0.05.** The Jeju marker itself gave little indication of an association with estimated heel density. Three linked markers in the Bajau comparison gave modest positive estimates for heel density in one analysis. Those signals weaken under multiple testing and in a different analysis of overlapping participants.

## What was measured?

I used [the Jeju blood-pressure marker and its two neighbours](JEJUTAGS.md) and [four linked markers from the Bajau spleen study](BAJAU.md). The neighbours were selected for their contrasting correlations in reference panels. The seven markers do not represent seven independent adaptations. The comparison cannot capture all genetic routes to skeletal change.

[Goovaerts and colleagues](https://doi.org/10.1038/s41467-023-43237-8) studied MRI-derived cranial vault shape in 6,772 children. I matched marker, GRCh38 position and both alleles in every [regional scan](https://www.ebi.ac.uk/gwas/studies/GCST90270327) from GCST90270327 through GCST90270341. The [four frontal regions](VAULTMATCH.md) are 5, 10, 11 and 12. The tests give no direction of projection. They cannot measure the thickness of a supraorbital ridge or its response to impact.

[UK Biobank field 3148](https://biobank.ndph.ox.ac.uk/ukb/field.cgi?id=3148) estimates heel bone mineral density by ultrasound. The [Pan-UK Biobank summary](https://pan.ukbb.broadinstitute.org/docs/per-phenotype-files/) uses an inverse rank normal transformation here. Effects below are per copy of the listed allele on that transformed scale. They cannot be converted directly to grams of bone. Intervals use beta ± 1.96 standard errors and are pointwise.

| Marker | Lowest frontal p | Lowest p anywhere in vault (segment) | Heel effect, high-quality meta-analysis (95% interval) | Heel p |
|---|---:|---:|---:|---:|
| rs66930627 C | .229 | .229 (11) | −.0029 (−.0095 to .0038) | .397 |
| rs10917724 A | .651 | .0179 (7) | +.0007 (−.0220 to .0234) | .950 |
| rs67618914 G | .241 | .241 (11) | −.0032 (−.0100 to .0036) | .357 |
| rs3008052 T | .770 | .113 (15) | +.0062 (−.0005 to .0128) | .0697 |
| rs2983527 A | .652 | .292 (4) | +.0077 (.0013 to .0140) | .0184 |
| rs3008050 T | .347 | .0360 (14) | +.0075 (.0013 to .0138) | .0187 |
| rs3008049 G | .648 | .0576 (14) | +.0079 (.0013 to .0146) | .0195 |

Only two of 105 vault tests fell below .05. Neither passed .05/105. The smallest heel p was .0184 against .05/7. These conservative comparisons allow dependence. They do not account for every exploratory choice in the wider research programme.

## What the apparent precision conceals

The standard error for rs66930627 C was .003396 in the high-quality meta-analysis and .003417 in its European stratum. In the East Asian stratum it was .06499, over 19 times the combined standard error. The latter stratum's estimate was +.0141 with an interval from −.1133 to +.1415. A precise combined estimate leaves much wider uncertainty about an effect specific to one background or to people repeatedly immersed in cold water. The strata here are broad UK Biobank categories. None isolates Jeju or Bajau participants.

For a second check I used the [Morris et al. release](https://doi.org/10.1038/s41588-018-0302-x) and its [recommended P.NI column](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST006001-GCST007000/GCST006979/readme.txt). All four Bajau-region markers were available. In table order their probabilities were .89, .73, .55 and .29. The two analyses share UK Biobank participants, with different phenotype processing and models. This is a sensitivity comparison. The older file returned rs10917724 (.79) but lacked exact ID matches for the other two Jeju-region markers. I did not substitute a neighbour for either.

The [earlier vault-to-heel comparison](VAULTHEEL.md) found overlap at some established cranial leads. The same kind of overlap remains unestablished for these diving candidates. In reconstructing coastal life I would allow physiological specialisation among divers, mechanical loading from hauling and farming, and changes in facial injury exposure to vary separately. The current scans give little reason to infer that a single inherited change carried all three. They leave open other loci, development, training and selection specific to a particular environment.

## Replay

For a local replay, DIVE_CACHE may point to an absolute directory of previously downloaded ranges, heel.gz and reverse.gz. Run `sh replay_divevault.sh` here with curl, uv and Lean 4.36.0. [Replay](replay_divevault.sh) downloads the older heel table (about 456 MiB) or accepts an absolute HEEL_GZ path. It checks that table and the coordinate chain by SHA-256. [Code](divevault.py) uses the [range reader](vaultlookup.py) to retrieve indexed summaries, maps coordinates to GRCh37 for both heel sources and checks allele pairs. Pan-UK Biobank rows use position and alleles without an ID field. [Output](divevault.txt) includes each stratum, low-confidence flags and all segment probabilities. [Tests](test_divevault.py) check coverage, minima, intervals and missing markers. [Lean](DiveVault.lean) checks only the numerical thresholds and precision ratio, conditional on the extracted numbers.
