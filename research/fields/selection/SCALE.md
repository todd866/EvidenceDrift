# Can the choice of depression scale change a trial's apparent success?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FSCALE.md). Please use public evidence only.

Among 126 eligible [Metapsy](https://docs.metapsy.org/databases/depression-psyctr/) study IDs, 27 (21.4%) had at least one matched comparison where the answer changed. The changes concerned the significance threshold. No matched comparison contained both a significantly favourable and a significantly adverse estimate by the rule used here.

[Analysis](scale.py) uses the [same pinned snapshot](CONTROL.md) from the Metapsy project under [ODC Attribution](https://opendatacommons.org/licenses/by/1.0/). From 900 estimates, 810 use post-test means and standard deviations. Exclude 145 missing timing or sample sizes. Group the remainder by study, treatment and control labels including multi-arm identifiers, weeks, and both arm sizes. Require two or more distinct instruments with one record each. Equal counts do not ensure identical respondents. The available instruments are already selected by reporting and extraction.

Define favourable as Hedges' g divided by its supplied standard error above the two-sided 5% normal critical value in the favourable direction. This common screen can differ from a trial's adjusted regression, prespecified analysis or small-sample test. It measures neither clinical importance nor false positives.

| Restriction | Matched groups | Mixed groups | Study IDs with a mixed group |
|---|---:|---:|---:|
| Main | 165 | 32 | 27/126 |
| Exactly two scales | 127 | 22 | 18/99 |
| Also match rater type, any number of scales ≥2 | 93 | 14 | 13/69 |
| Same rater type and exactly two scales | 78 | 11 | 10/60 |

The restrictions overlap. In 26 of 32 mixed groups, at least one estimate clears even a Bonferroni threshold across recorded scales while another misses the original threshold. This asymmetric check excludes a purely borderline explanation for those groups. It does not test a difference between correlated scales.

## How much could selection change what readers see?

Within each group imagine one scale is shown. Give each favourable estimate weight w and all others weight one. [Lean](Real.lean) verifies the comparison with uniform selection by cross multiplication. The gain depends on having both kinds of estimate available. Average probabilities within each study, then across studies.

| Rule | Expected share favourable |
|---|---:|
| Always choose the lowest z | 52.2% |
| Equal weights | 62.0% |
| Twice the weight | 65.0% |
| Five times the weight | 68.1% |
| Always choose the highest z | 71.2% |

These are hypothetical reporting policies applied to the same available results. No observed frequency of selective reporting follows from this calculation.

## A trial that kept its unfavourable primary result

[WARD-BP](https://drks.de/search/en/trial/DRKS00009272) was prospectively registered in September 2015 with Hamilton depression severity as primary. The current entry lists both nine weeks and six months. The [paper](https://pubmed.ncbi.nlm.nih.gov/33321501/) identifies nine weeks as primary and reports an adjusted estimate of −0.19 (95% interval −0.43 to 0.05). It labels the secondary findings exploratory. The nine-week Metapsy comparison (104 and 105 analysed versus 210 randomised) gives z values 1.54 for Hamilton, 2.01 for QIDS and 3.18 for PHQ-9. The paper kept the instrument despite having more favourable alternatives. This checks one current registry record against publication, without reconstructing amendment history or adjudicating the full cohort.
