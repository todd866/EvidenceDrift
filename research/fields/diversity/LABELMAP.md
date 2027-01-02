# What would make an ancestry category travel across communities?

> **Working reanalysis · open for review.** Published aggregates only. AI-assisted, with a second denominator check by Gemini. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new).

**In Bambuí, all 36 participants who identified as Black were in the highest quarter of estimated African ancestry across the three cohorts. Of the 121 Bambuí participants in that quarter, 36 identified as Black.** Both statements are true. They answer different questions.

## Start with the possible histories

Migration and marriage link families over space and time. A barrier to marriage can leave a local genetic discontinuity. A convention for assigning identity can spread along a different network. If identity affects marriage, residence or treatment, it can alter later ancestry patterns and health. Descendants can carry inherited variants, family histories and social classifications together even when their boundaries differ.

[Lujan and DiCarlo](https://pmc.ncbi.nlm.nih.gov/articles/PMC11291859/) address the claim that familiar racial labels identify genetically discrete groups with inherent, fixed traits. Their rejection of that claim leaves a second question open. How much does a particular social classification track one aspect of ancestry, and where does the relationship change? [High agreement in a selected sample](CLINES.md) and [geographic gradients with barriers](GRADIENTS.md) are compatible with several answers.

## One set of cutoffs, three different populations

[Lima-Costa et al., EPIGEN Brazil, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5386196/#t2) used pooled quartiles of estimated African ancestry from a three-component genetic model. Q4 means the top quarter **by rank**, not at least 75% ancestry. These are Brazilian self-classifications. Pardo is the study's Portuguese term for the middle category.

| Cohort | Q4 total | White within Q4 | Pardo within Q4 | Black within Q4 |
|---|---:|---:|---:|---:|
| Pelotas | 578–580 | 3.1–3.4% | 11.6% | 85.0–85.3% |
| Bambuí | 121 | 5.8% | 64.5% | 29.8% |
| Salvador | 763 | 5.1% | 39.8% | 55.0% |

The published percentages run in the other direction. For example, 60% in the Salvador White row means 39 of 65 people identifying as White were in Q4. The reverse is 39 of 763. The wording in the Results can invite the reverse reading.

We use the table's 5,851 observations, also reported in the abstract. The title says 5,871. The Salvador counts imply 49.3% Black and 43.3% pardo, consistent with Table 1 but at odds with the opening Results prose. We keep Table 2 labels and counts throughout.

## What information survives?

We enumerated all integer allocations within 0.05 percentage points of each cell and satisfying each row total. Thirteen tables fit, four if quartiles must also differ in size by at most one. Across all thirteen, empirical mutual information between the label and quartile was **0.566–0.567 bits pooled** and **0.392–0.394 bits conditional on cohort**. Within Pelotas, Bambuí and Salvador it was respectively 0.530–0.533, 0.240 and 0.084 bits.

These are average reductions in uncertainty about the label from knowing the quartile in the observed distribution, calculated using base-two entropy. The conditional value weights cohorts by sample share. It is not a percentage of genetic variation explained. Marginal frequencies matter. In Salvador 763 of 876 participants fall in one bin, so the four bins distinguish very little there. Estimates are descriptive, uncorrected for finite sample bias, and the ranges cover printing precision only.

Site still carries about 0.106 bits about identity given the quartile. Does that quantify a social effect? Consider two completions of the same table.

1. Give everyone in each quartile the same finer coordinate. Knowing it gives no more information than the quartile. Site still carries 0.106 bits.
2. Within each quartile put each cohort in a separate third. The finer coordinate now reveals site, so site adds zero information after conditioning on that coordinate. There is also no cross-site overlap at that resolution.

Both reproduce every Table 2 count. They are mathematical examples constrained by this table alone. The paper's other summaries and individual estimates can constrain them further. Even infinitely precise cell proportions leave the within-bin overlap unspecified.

## Which observations would discriminate?

- **Social classification.** Compare self-description and observer classification for the same people across contexts. Track how institutions use each and what changes when rules change.
- **Ancestry association.** Measure continuous estimates and their uncertainty. Compare cohorts where ancestry ranges overlap, with matched ages and recruitment. The original cohorts range from adolescents in Salvador to older adults in Bambuí. Context, migration history, age and sampling all vary.
- **Persistent boundaries.** Sample across candidate boundaries and migration corridors. Compare predicted relatedness along new routes under gradual isolation, sharp barriers and histories of mixing. Repeat across generations and marker panels. A fitted number of components alone cannot establish a unique partition.
- **Effects on a trait.** Measure the trait and the proposed inherited and environmental pathways directly. These tables contain no test of development, behaviour or disease causation.

## Reproduce

Run `sh replay_labelmap.sh` here with Python 3, curl, sha256sum and elan. [Replay](replay_labelmap.sh) pins the XML hash and checks the [report](labelmap.txt), [tests](test_labelmap.py) and [Lean](LabelMap.lean). [Python](labelmap.py) reconstructs the counts. Tests verify entropy against the direct formula and both finer-coordinate examples. Lean checks the coordinate arithmetic and a lower bound of 55 percentage points on the Pelotas–Bambuí contrast in Q4. It makes no claim about natural human kinds.

[Can three communities be compared on the same ancestry distribution?](QUARTILEMIX.md) examines equal weighting and missing observations.

[Group averages, individual behaviour and severe injury](BITECOUNTS.md) compares questions often conflated in the dog breed analogy.
