# The p-values fit the opposite rows

A [2019 diabetes meta-analysis](https://pubmed.ncbi.nlm.nih.gov/31689753/) reports a statistically significant protective association in its Asian subgroup. We rebuilt that comparison from the genotype counts. **The subgroup gives p = 0.340. The paper reports 0.015.** The European row has exactly the opposite problem.

| miR-27a rs895819, CC versus TT | Rebuilt odds ratio (95% CI) | p in [Table 5](https://pmc-oa-opendata.s3.amazonaws.com/PMC6946283.1/medi-98-e17519-g007.jpg) | Rebuilt two-sided p |
|---|---:|---:|---:|
| Asian subgroup as defined in the paper, three studies | 0.799 (0.505–1.266) | **0.015** | **0.340** |
| European subgroup, one Italian study | 0.149 (0.032–0.693) | **0.340** | **0.015** |
| All four studies | 0.654 (0.372–1.148) | — | 0.139 |

The [reconstruction](diabetes_genotype.py) uses [Table 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC6946283.1/medi-98-e17519-g003.jpg). It reproduces all four individual odds ratios and the subgroup estimates in [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC6946283.1/medi-98-e17519-g008.jpg). We pooled log odds ratios by inverse variance with DerSimonian–Laird random effects. The Asian interval crosses one even at the most favourable rounding limits. The abstract's claim of statistical significance fails.

The p-values match the opposite rows to three decimals. A second calculation also gives 0.015 after rounding, the test for **heterogeneity across all four studies**. This tests whether the estimates vary more than expected by chance. We cannot tell which value was copied. Neither supports the claimed subgroup association.

There is a second issue with how the studies were grouped. [Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6946283.1/medi-98-e17519-g002.jpg) codes both Iran and Italy as population-based controls. Pooling those two studies gives 0.305 (0.141–0.663). Table 5 gives 0.15 (0.03–0.69), matching Italy alone. The direction survives that regrouping. The Asian subgroup estimate is a separate question, and two different significance decisions cannot establish a difference between populations.

## A later paper repeats the finding

A [2023 paper, discussion around reference 37](https://pmc.ncbi.nlm.nih.gov/articles/PMC10454730/) repeats the significant Asian association. It also discusses conflicting evidence. Its own main finding concerns a different variant.

Of eight PubMed records linked as citing the 2019 review on 29 December 2026 UTC, six yielded matched full text. We identified one explicit repetition. We have no evidence here of a change to a clinical guideline.

## A retraction during peer review

A [2024 review of animal wound experiments](https://doi.org/10.1016/j.heliyon.2024.e25762) searched through 1 March 2023 and was submitted on 2 September. [Reference 33 was retracted on 1 November](https://pubmed.ncbi.nlm.nih.gov/37946739/). The review records revision and acceptance on 1 February 2024. The retracted study remained in both forest plots.

We removed its rows and refitted each comparison, including the between-study variance. **The blood vessel result in the first subgroup loses statistical significance.** Wound closure remains significant.

| Outcome, first subgroup | Published rows, refitted SMD (95% CI) | Without reference 33 | Two-sided p, before → after |
|---|---:|---:|---:|
| Blood vessel density, four studies | 5.80 (0.89–10.71) | 4.96 (−0.74–10.66) | 0.021 → 0.088 |
| Wound closure, eight contributing studies | 1.06 (0.52–1.60) | 0.98 (0.43–1.52) | 0.00012 → 0.00044 |

The intervals widen as evidence is removed. All four point estimates remain positive. The blood vessel result is sensitive to the removal of one study. This does not establish a zero effect or show what happened in patients.

### Which analysis made it into the abstract?

In [Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10881542.1/gr2.jpg), three comparisons have printed means, standard deviations and sample sizes but carry no weight. They are labelled “Not estimable”. Two calculations recover the different numbers in the results paragraph.

| Wound closure, first subgroup | Rows | Standardised mean difference | Q | I² |
|---|---:|---:|---:|---:|
| As weighted in the plot | 8 | **1.06** | 9.76 | 28% |
| Include all three unweighted rows | 11 | 2.69 | **88.87** | **89%** |

The paper combines the study count and heterogeneity from the second line with the effect from the first. The three rows can be calculated from their printed values. Why the plot omitted them remains unresolved. Including them **increases** the estimated benefit.

In [Figure 3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10881542.1/gr3.jpg), the first subtotal is 5.80 (p = 0.02), the combination subtotal is 4.34 (p = 0.006), and the total is 4.90. The abstract attaches 0.006 to 5.80 and presents the total as the combination result. The plot gives p = 0.62 for the difference between subgroups. A test against zero within a subgroup answers a different question.

The [25 transcribed comparisons](wound_forest.csv) are ordered by figure, subgroup, review reference number, experimental mean, SD and n, then comparator mean, SD and n. A and B denote the first and second plotted subgroups. The [replay](wound_forest.py) uses [RevMan's standardised mean difference equations](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/statistical-methods-revman5) and the same [random-effects calculation](inverse_variance.py) as the genotype example. Reproducing mixed totals treats rows as independent as plotted. Some arms reappear in other contrasts. We make no inference about unique animal counts from those totals.

## When the graph clears up the text

* [A review of inflammatory markers](https://doi.org/10.3389/fphar.2026.1799944) reverses seven intervals in prose. [Figure 7](https://pmc-oa-opendata.s3.amazonaws.com/PMC13132865.1/fphar-17-1799944-g007.jpg) restores a missing minus sign on every one of those lower bounds. In panel d, the text gives 0.58 to 7.96, while the graph gives −0.58 to 7.96. The graph agrees with p = 0.0905. An automated system reading only the prose could conclude the opposite.
* [A second review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11934660/#Par36) places a collagen estimate of 5.16 outside its interval of 2.95–4.26. Elsewhere it gives 7.84 with limits of 44.34 and 11.35. These statements cannot be read as printed. We have not substituted guessed values.

## What LeanScience checked

The [interval extractor](interval_claims.py) scanned 66 distinct full texts. These came from the [Duped citation screen](wound_allocation.md) and a follow-up search of papers citing the wound review and references 54, 66 and 101. The sets contained 50 and 17 texts with one overlap. This is a targeted sample.

The parser found 184 explicitly labelled 95% interval statements in 15 papers. It recognised six effect labels and searched abstract and body paragraphs. Images, unlabeled values and unsupported syntax can escape it. **21 checks fired on 18 distinct paper, measure and number combinations in seven papers.** Text repeated in the abstract and results can trigger the same check twice. One statement can fail multiple checks. Four papers were examined in detail here. The counts measure screening activity, not the prevalence of bad science.

For each flag the compiler stores the source hash, paragraph, offset, printed digits and check. It generates integer inequalities allowing half a last digit in each direction and arbitrary positive rescaling to cover rational refinements. Lean checked all 21. Examples include [`ci_31689753_0_inside_significant`](../lean/IntervalClaims.lean#L5), [`ci_38390125_1_small_p_normal`](../lean/IntervalClaims.lean#L8), [`ci_40128791_2_above`](../lean/IntervalClaims.lean#L11) and [`ci_42078932_3_reversed`](../lean/IntervalClaims.lean#L14).

Endpoint order is directly checkable. Symmetry, significance and small-p checks require extra assumptions. They apply to corresponding two-sided tests and intervals, with normal critical values for the small-p bound. They can misfire for asymmetric methods or a nearby p-value testing another hypothesis. Lean checks the inequalities given the extraction. It cannot establish that a nearby p-value belongs to the same test.

Codex checked the sources. Gemini independently assessed the transcribed tables and excerpts. A separate [statsmodels replay](../tests/test_interval_replay.py) checks selected pooled estimates and intervals including the retraction sensitivity. The checks are automated. No human review is implied.
