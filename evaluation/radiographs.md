# Nine labels on six X-rays

Compare the first two columns of [Figure 5B](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d17b/4185215/3f963673625d/nihms621410f5.jpg) in the archived manuscript of a [mouse prostate cancer study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4185215/). Start with the bottom left. Follow the curve of the spine, the angles of the legs and the tail into the top middle panel. The same view appears under two treatments. The other two views move down one row.

| Metformin alone | Low-dose simvastatin plus metformin | Intensity correlation | Fine detail correlation |
|---|---|---:|---:|
| MET #0 | LD #1 | 0.995 | 0.923 |
| MET #1 | LD #2 | 0.995 | 0.934 |
| MET #2 | LD #0 | 0.995 | 0.937 |

The [comparison](radiographs.py) scores all 36 pairs, including the high-dose column. The strongest of the other 33 scores 0.279 on fine detail. We removed the labels and borders before subtracting a Gaussian blur with a four-pixel standard deviation. We used the same 258 by 82 pixel region throughout, with no shifts or rotations. These correlations describe image similarity. Nearby pixels are dependent.

A public post directed attention to Figure 5B. Two AI systems checked it. One inspected the figure and measured the pixels. Gemini received anonymous grids of local brightness changes and picked the same three pairs without treatment labels. Both checks use the same source. No person has verified this analysis for the project.

## What does zero mean here?

The [caption](https://pmc.ncbi.nlm.nih.gov/articles/PMC4185215/figure/F5/) calls the images representative. Six distinct views cannot establish how many mice were examined. A figure assembly error could leave the underlying observations intact. The original radiographs, animal identifiers and pathology records would settle which views belong to each group and how the animals were scored.

The Results describe two untreated mice with bone metastases and none under metformin or the low-dose combination. [Supplementary Figure S10](https://doi.org/10.1158/1535-7163.22502677.v1) lists ten, nine and nine mice respectively in the weight charts. Those charts do not establish complete assessment of bone metastases.

Assume complete assessment and independent animals. Either comparison then gives 2/10 versus 0/9, two-sided Fisher p = 0.474. With zero events in nine, the one-sided exact 95% upper bound on the event probability is 28.3%. A benefit remains possible. Even taking the reported counts at face value, these data give little precision about prevention. Both active groups have the same observed rate, so this endpoint alone supplies no observed advantage for adding simvastatin to metformin.

This calculation concerns bone metastasis alone. We did not reassess tumour growth, other endpoints or efficacy in humans.

## Where the claim travelled

A [second paper](https://www.nature.com/articles/cddis2014500) repeats the earlier mouse finding in its abstract. Its new cell experiments address how cells die. Counting those experiments as another demonstration of prevention in mice would count one observation twice. A [2025 review](https://pubmed.ncbi.nlm.nih.gov/39775614/) lists the original study as [reference 59](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/39775614/references?format=json&pageSize=1000). A citation alone cannot establish endorsement of this particular endpoint.
