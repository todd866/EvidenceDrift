# How did a rat-cell gel become evidence for simvastatin in human cancer cells?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSTATGEL.md). Please use public evidence only.

[Nicholas Carr flagged the pair on 25 December 2026](https://x.com/Trigoriat/status/2136462036628389927). We retrieved both archived figures independently. **The experimental lanes and even fine background features align across two incompatible accounts of the experiment.** The evidence strongly supports a shared source image. The 2012 figure cannot substantiate the claimed response to simvastatin without independently traceable source material.

## What the lanes are said to contain

| Lane | [Buommino et al., 1999, Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC96811/#F4) | [Spampanato et al., 2012, Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3584570/) |
|---|---|---|
| M | Size marker | Size marker |
| 1 | Untreated rat SVC1 | Untreated human MCF7 breast cancer cells |
| 2 | Rat cells after five days of porin exposure | MCF7 after one day of simvastatin |
| 3 | Rat cells after seven days of porin exposure | MCF7 after three days of simvastatin |
| 4 | Rat cells exposed to lipopolysaccharide | Human small airway epithelial cells after three days of simvastatin |

The marker alone could recur. Lane 4 is particularly consequential because the later study uses it to support a comparison with normal human cells. The [earlier article](https://doi.org/10.1128/iai.67.9.4794-4800.1999) assigns that position to a different treatment in the same rat cell system.

## Two alignment checks

The [checker](statgel.py) verifies hashes of the [1999 JPEG](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0b21/96811/9fb7af528d82/ii0990084004.jpg) and [2012 JPEG](https://pmc-oa-opendata.s3.amazonaws.com/PMC3584570.1/IJO-40-04-0935-g00.jpg). It excludes the lettering and compares grayscale intensities using one global mapping per check. No experimental lane is individually moved or fitted.

| Pearson correlation | Lane 1 | Lane 2 | Lane 3 | Lane 4 |
|---|---:|---:|---:|---:|
| Scale and translation estimated from marker alone | .991 | .975 | .938 | .932 |
| Scale and translation from visible gel edges | .995 | .995 | .994 | .994 |
| Edge alignment after removing smooth intensity variation | .964 | .945 | .951 | .925 |

The last comparison subtracts a Gaussian blur with a four-pixel standard deviation on the smaller grid. In four narrow strips between lanes the residual correlation was .408. The strongest of 20 deliberately displaced comparisons was .034. Marker-only alignment gave .309 versus .033. Coordinates were chosen after inspecting the figures. The displacement check tests spatial specificity and cannot estimate the frequency of matches across unrelated gels.

## What remains unresolved

The [2012 Results](https://doi.org/10.3892/ijo.2011.1273) use this gel to argue that fragmentation increases over time and that treated normal cells lack this response. Figure 2 reports a separate apoptosis assay. It does not authenticate the gel. This check does not adjudicate the remaining experiments or establish whether simvastatin benefits patients. A wrong-file submission and intentional reuse cannot be distinguished from the images alone.

Europe PMC returned no linked correction or retraction in the two DOI records checked on 2 January 2027 Perth time. That check cannot establish the status of an editorial investigation.
