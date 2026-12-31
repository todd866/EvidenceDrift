# Three patients, one complication event?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fspine_counts.md). Please use public evidence only.

The [spinal fracture cohort, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10556924/) reports three of eleven people with ankylosing spondylitis (AS) had complications. Its mean of 0.09 events per person allows exactly one event in that group. Both statements cannot hold for the same nonnegative integer outcome. [Lean](SpineCounts.lean) verifies the contradiction. The results text ties the event row to unique complications. A different coding definition could explain a discrepancy, but would need to be specified.

The [abstract](https://pubmed.ncbi.nlm.nih.gov/34668427/) attaches P = .009 to a claim that diffuse idiopathic skeletal hyperostosis (DISH) patients experienced more complications than both other groups. In the body the contrast instead groups DISH and advanced spondylosis against AS. The same omnibus P cannot establish both pairwise comparisons. This matters even if the tables are repaired.

## Two reconstructions, preserving different evidence

| Fixed margin | AS | DISH | Advanced spondylosis |
|---|---:|---:|---:|
| Patients | 11 | 21 | 16 |
| People with any complication | 3 | 15 | 9 |
| Events implied by printed means | 1 | 29 | 17 |
| Sum of eight organ or complication rows, excluding mortality | 4 | 30 | 17 |

**Start with the moments.** [Enumeration](spine_counts.py) fixes the three totals implied by rounded means and uses sample SDs 1.86 and 1.39 in the larger groups. In AS the only histogram has SD 0.301511, allowing truncation to .301. The body gives a different AS SD of 1.54, identical to the overall figure. There are 1 × 54 × 8 candidate triples before considering repeat events or the test. Assuming ten patients had multiple events as described and a tie-corrected asymptotic Kruskal–Wallis test rounded to .009 leaves four. The paper lists multiple methods without assigning each test. Filtering on P checks compatibility and cannot independently validate P.

All four have 24 people affected, three fewer than reported. In a sensitivity exercise change the minimum number of zeros to ones within each group to restore 3, 15 and 9 affected. The four omnibus P values become .0406, .0409, .0527 and .0532. This deliberately abandons the original means and does not impose the eight category margins.

**Start with the categories.** Suppose each category counts affected people once, each person contributes at most one event per category, the eight categories exhaust the outcome and mortality is separate. Enumerate sorted patient counts compatible with each binary patient-by-category matrix using the Gale–Ryser inequalities. There are 1 × 130 × 18 marginal choices. Requiring ten people with multiple events leaves 301 triples. The 51 category entries then imply 14 entries beyond each person's first two. Omnibus P spans .04776–.10811 and nine triples give P below .05. Histograms have unequal numbers of underlying assignments. Nine out of 301 is **not** a probability.

| Two-sided exact patient rank comparison | Four moment scenarios | 301 category scenarios |
|---|---:|---:|
| DISH vs AS | .0013–.0027 | .0140–.0287 |
| DISH vs advanced spondylosis | .5972–.6530 | .2125–.9670 |

The replay conditions on tied ranks, permutes patient labels at fixed group sizes and counts absolute deviations from the null mean at least as large as observed. These exploratory tests assume exchangeability, carry no multiplicity adjustment and make no causal claim. Neither family covers every possible coding rule. The source data needed are a count definition and a frequency table by group including zeros, alongside the actual contrasts tested. [Tests](test_spine_counts.py) check all 3×3 binary matrices and a tied example against labelled enumeration.

## What travelled downstream?

Europe PMC returned seven citing records for PMID 34668427, including a preprint and similarly titled journal paper. Two versioned full texts were checked. [Citation replay](spine_links.py) verifies the reference and sentence, without judging the other sources in each citation group.

* [Elective fusion study, introduction, ref. 16](https://pmc.ncbi.nlm.nih.gov/articles/PMC13091908/) invokes worse fracture surgery outcomes against healthy controls. The three groups here all had spinal disease.
* [Robot-assisted surgery study, discussion, ref. 29](https://pmc.ncbi.nlm.nih.gov/articles/PMC11188516/) cites a reduction in complications with minimally invasive surgery. All three groups received minimally invasive fixation. There was no open-surgery arm.

These are missing comparisons in one cited source. Neither passage repeats the .009 result. No impact on a guideline or care decision has been demonstrated.

## Search denominator

In the [116-paper selected collection](opportunity.md) a retrospective search of first table cells for “any complication(s)” or “any adverse event(s)” found four papers. Only this one paired that label with a mean event count in the same table. Gemini had flagged the AS conflict. [CROSSBAT](https://pmc.ncbi.nlm.nih.gov/articles/PMC5372107/) gives any, major and minor counts, allowing three surgical patients with both types and zero in the comparison arm assuming exhaustive types. [PMC5534062](https://pmc.ncbi.nlm.nih.gov/articles/PMC5534062/) and [PMC13874045](https://pmc.ncbi.nlm.nih.gov/articles/PMC13874045/) give an any row without the corresponding multiplicity breakdown there. The ankle example itself misses this wording screen. The remaining 112 are unclassified by this rule. This is a retrieval audit, not a prevalence estimate.

[Follow the entire citation groups](screw_counts.md) for the co-cited controls, surgical comparison and a patient-level test that a screw-level audit would wrongly flag.
