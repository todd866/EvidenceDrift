# Did the NeoSphere mismatch reach the figures?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSPHEREPLOTS.md). Please use public evidence only.

Yes. The [arm audit](NEOSPHERE.md) found two different comparators in one row of the breast cancer meta-analysis. Here the isolated point at progression HR 2.05 is visible on two response scales. Only one row in supplementary Table S1 has this HR. Both scales identify the same comparator error.

| Published panel | Centre x,y in pixels | Response read from plot | HR read from plot |
|---|---|---:|---:|
| [Figure 1A](https://pmc-oa-opendata.s3.amazonaws.com/PMC8689398.1/conf066381.f1.jpg) | 309.5, 96.5 | RR 0.821 | 2.044 |
| [Figure S6A](https://pmc-oa-opendata.s3.amazonaws.com/PMC8689398.1/conf066381.ww1.pdf#page=17) | 334, 135.5 | −3.85 percentage points | 2.056 |
| [Figure S7C](https://pmc-oa-opendata.s3.amazonaws.com/PMC8689398.1/conf066381.ww1.pdf#page=18) | 356, 126 | RR 0.821 | 2.058 |

For D versus A the response rates are 17/96 versus 23/107, giving RR 0.824 and −3.79 points. For D versus B they are 17/96 versus 42/107, giving RR 0.451 and −21.54 points. The survival HR compares D with B. Switching controls changes the response difference by **17.76 percentage points** even though the direction stays the same.

[Measurement code](sphereplots.py) takes the supplement PDF and figure JPEG linked above in that order. It checks hashes, extracts embedded rasters and locates the bounding box of coloured pixels in a horizontal band covering both candidate x positions. The manually calibrated axes use pixel offsets from ratio 1 or difference zero, scaled by pixels per natural-log unit or absolute proportion. Moving each centre by two pixels either way still selects D versus A. This is a sensitivity check on image reading, without a statistical uncertainty interpretation.

The three plots show repeated use of one contrast. They do not independently replicate it. The error goes beyond a table label. Exact inputs to the fitted regression, including event weights, remain unverified. The earlier sensitivity analysis did not overturn the overall weak-surrogacy conclusion.

## Did later papers copy the pair?

On 2 January 2027 (Perth), [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=CITES%3A34933868_MED&format=json&pageSize=1000) returned 150 citing records. The [screen](spherecites.py) covered all 103 marked open access with PMC IDs, 86 via Europe PMC and 17 via the PMC open archive. Eighteen XML bodies mentioned NeoSphere. None also contained both literal numbers 0.82 and 2.05. Two bodies contained both numbers elsewhere ([one](https://pmc.ncbi.nlm.nih.gov/articles/PMC11808614/), [two](https://pmc.ncbi.nlm.nih.gov/articles/PMC13739544/)). Inspection found unrelated estimates or confidence limits. No screened paragraph, caption or table row contained the pair together.

This narrow search misses image-only plots, separate supplements, alternative rounding and reuse of pooled results. The citation index changes over time. The script caches the initial query and match flags in the working directory.
