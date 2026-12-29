# A treatment comparison loses its control group

The third point in [Figure 4](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/04bc/10805537/cd06a83d4df3/IWJ-21-e14638-g002.jpg) sits at about 40.5 on an axis labelled **OR**. It is the percentage of patients who responded in the experimental arm. The odds ratio comparing the arms is **2.45**.

This [colorectal cancer review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10805537/) was already [retracted for compromised peer review](https://pubmed.ncbi.nlm.nih.gov/40257458/). We encountered it among the three retracted reviews that cited a trial in our [registry cohort](trial_reach.md). The retraction notice gives a different reason from the numerical issue documented here.

## Read the four points

[Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10805537/#iwj14638-tbl-0004) gives the objective response rate (ORR) in each arm. The methods describe comparative effect measures. In the 630-pixel-wide original, the ticks at 0 and 160 are about 149 and 618 pixels from the left. The plotted value is approximately 160 × (x − 149) / 469.

| Row | Centre x | Read from plot | Experimental % | Control % | Odds ratio from rates |
|---|---:|---:|---:|---:|---:|
| 1 | 328 | 61.1 | 61.00 | 52.20 | 1.43 |
| 2 | 332 | 62.4 | 62.30 | 60.40 | 1.08 |
| 3 | 268 | 40.6 | 40.48 | 21.74 | 2.45 |
| 4 | 345 | 66.9 | 66.67 | 60.53 | 1.30 |

The plotted centres agree with all four experimental rates to within one pixel. **The lowest point has the largest between-arm odds ratio.** A reader ranking treatments by the experimental response rate would put this comparison last. Ranking these crude contrasts would put it first. Neither ranking establishes which treatment is best across different trials.

The [original trial, PDF page 5](https://www.bigmoleculewatch.com/wp-content/uploads/sites/2/2020/05/PIIS0149291820301739-2.pdf#page=5) reports 17 responses (40.48%) and 5 (21.74%), implying response denominators of 42 and 23. That yields (17 × 18)/(25 × 5) = 2.448. The trial reports a response difference of 0.19 with a 95% interval of −0.04 to 0.41. These are response denominators, not the total randomised population.

The initials OR could stand for objective response. Even under that reading, the markers cannot tell us the comparative effect. The label and caption leave the unit unclear. We did not identify a definition of the whiskers that reproduces them or establish that the review's overall conclusion reverses.

[Arithmetic check](response_plot.py) · [Trial record](https://pubmed.ncbi.nlm.nih.gov/32334845/)

Two AI systems independently calculated the quantities from the same transcribed coordinates and source values. One inspected the original image. A separate pixel count recovered the four centres exactly from the source JPEG. No human review is claimed.
