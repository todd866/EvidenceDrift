# Does the comparison table support the claim about dance therapy?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FLEAGUECHECK.md). Please use public evidence only.

[Luo et al., page 5](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2024.1431062/pdf#page=5) describe dance therapy and yoga as significantly effective against usual care for adolescents with depression. [Table 3, page 9](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2024.1431062/pdf#page=9) prints **1.67 (−9.74 to 13.07)** for dance versus usual care. The reverse cell also spans zero. The yoga comparison, 6.94 (1.18 to 12.70), does exclude zero.

The inconsistency extends beyond that sentence. The table compares eight interventions. For a single set of fitted treatment differences, Yoga minus Dance plus Dance minus usual care must equal Yoga minus usual care, up to a common sign convention. The upper triangle gives −6.46 + 1.67 = −4.79 where the third cell gives +6.94. Rounding to hundredths cannot explain that gap.

All 21 triples involving dance fail this identity. All 35 without dance pass it. The reverse triangle gives the same pattern. These are dependent checks on one table, not 42 independent findings. The authors' tests of agreement between direct and indirect evidence address a different question. An internally inconsistent printed table leaves the original fitted values unresolved. The reported 77.5% SUCRA rank score cannot establish significance against usual care.

## A second pattern in prenatal psychiatry

In [Huo et al., Table 3, page 19](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2025.1624924/pdf#page=19), all six failed additive triples for anxiety share one cell. The ACT row and multicomponent column give −0.83 with limits −0.42 to +2.08. The midpoint is +0.83. The path via mindfulness-based intervention gives 0.86 − 0.02 = +0.84. A dropped or added sign is plausible. We have left the source unchanged. This Bayesian review need not obey exact additive identities for marginal summaries. The interval itself includes zero either way.

## How we found these cases

We extended the [earlier check](ODDSCLOSURE.md) to a Europe PMC title search for network meta-analysis and depression, depressive or antidepressant terms. Open-access records with first publication dates in 2020–2026 were eligible. The [scanner](leaguecheck.py) contains the exact query and frozen list of 221 PMC identifiers. We retrieved all 221 XML documents. Three additional search hits had no PMCID.

| Stage | Papers | Tables | Complete table halves |
|---|---:|---:|---:|
| Machine-readable under the specified pattern | 34 | 57 | 71 |
| At least one failed triple on each of the two candidate scales | 8 | 14 | 17 |

The parser accepts square tables with distinct diagonal labels or matching row and column headers, four to sixty treatments, and a decimal estimate followed by a bracketed interval in every cell on one side. For each triple it checks whether sums or products could agree after allowing half a unit in the last displayed decimal place. It tests positive ratios only. A half is flagged if neither scale explains every triple. The incompatible triples can differ by scale.

The screen misses figures, supplements, many layouts and partial tables. Passing local checks does not guarantee global consistency. Bayesian medians, means of ratios and separately estimated direct comparisons can fail even in sound analyses. The six other flagged papers remain unadjudicated. The two examples were selected after screening and verified against the rendered publisher PDFs. Neither the flag count nor these examples estimate the prevalence of faulty science.

The replay accepts a directory of PMCID-named XML files and optionally fetches missing public articles with `--fetch`. The SHA-256 of the ordered screen output before totals was `1f9394d64b43dc60d38db617c99003d2e340095efc8f09a357666e683d8d88ae`. Revisions can change results. The checked examples are [PMC11266190](https://pmc.ncbi.nlm.nih.gov/articles/PMC11266190/) and [PMC12890675](https://pmc.ncbi.nlm.nih.gov/articles/PMC12890675/).
