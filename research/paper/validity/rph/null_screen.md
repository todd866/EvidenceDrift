# Which question did the p-value answer?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fnull_screen.md). Please use public evidence only.

A [hip fracture review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7211383/) reports significantly fewer complications with unlocked nails. Its abstract, results and conclusion carry the claim. Figure 7 gives **p = .11 for the treatment comparison**. The .03 in the prose belongs to the test of differences between studies.

[Reconstruction](locking.py) from the four rows in Figure 7, with unlocked first, gives an odds ratio of 0.545 (95% CI 0.258–1.154), effect p = .1128 and heterogeneity p = .0260. This recovers the plot from its inputs. It does not establish that the inputs are valid.

One row deserves particular scrutiny. The figure counts 30/35 versus 29/35 complications in Li et al. [The trial abstract](https://pubmed.ncbi.nlm.nih.gov/25913263/) identifies those exact counts as patients completing one year. We cannot establish the true event counts from that abstract. Omitting the row gives OR 0.453 (0.206–0.996), p = .049. This unplanned sensitivity analysis crosses .05 in the opposite direction. It is not a corrected result. Confirmation requires the original outcome table and event definitions.

## A wider screen

The [Europe PMC frame](null_frame.py) covers MED records first published in 2020–2025 with fracture or fractures in title/abstract and meta-analysis in the title. This includes fracture risk as well as treatment. There was no clinical eligibility adjudication. The 29 December 2026 retrieval returned 2,765 distinct PMIDs, 2,618 with abstract text. A [strict parser](null_screen.py) found 1,958 adjacent metric, estimate, 95% interval and p-value patterns across 553 abstracts. Of these, 1,853 aligned, 44 touched a decision boundary, 30 were malformed or inverted, four were indeterminate and **27 in 20 abstracts** were discordant under an assumed shared two-sided test. Two initial false flags were caused by spaces inside decimal p-values and removed on replay.

That is 20/553 (3.62%) in the parseable subset. It cannot estimate a literature-wide error rate. A p-value may test a different null, use another method or carry a rounding discrepancy. The 2,212 records outside the parser are unclassified. The seed ankle review is included. The candidate ledger separates leads from checked findings.

| Source | Nearby p | Treatment p | What the source shows |
|---|---:|---:|---|
| [Hip nail locking, Fig 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC7211383/) | .03 | .11 | Heterogeneity p presented alongside a significant treatment claim |
| [Paediatric femur malalignment, Fig 4B](https://pmc.ncbi.nlm.nih.gov/articles/PMC10545301/) | .96 | .03 | Opposite crossing, text reports higher malalignment and repeats .96 |
| [Radial head complications](https://pmc.ncbi.nlm.nih.gov/articles/PMC11373464/) | .42 | .003 | Results distinguish both tests but change the OR label to MD |
| [Weber B ankle fractures](crossbat.md) | .20 and .69 | .006 and .0002 | Two automatically detected examples, two additional boundary cases on manual review |

Other mechanisms produce the same alert. The [hip block review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10954362/) prints two positive upper bounds where the corresponding body estimates have negative upper bounds. The [arthroplasty paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7454150/) calls two quantities mean differences in the abstract and odds ratios in the results. Changing the null from zero to one changes the interpretation.

## Propagation

Europe PMC returned six citing records for PMID 32420389. In four accessible XML citation contexts, the citation supports [general complication concerns](https://pmc.ncbi.nlm.nih.gov/articles/PMC11954384/), [operative burden](https://pmc.ncbi.nlm.nih.gov/articles/PMC10801105/), [avoiding locking in selected fractures](https://pmc.ncbi.nlm.nih.gov/articles/PMC8420836/) or [background incidence](https://pmc.ncbi.nlm.nih.gov/articles/PMC7488409/). None explicitly repeats the incorrect .03 treatment test in that context. Two contexts remain unresolved. No change in clinical guidance has been demonstrated.

## Independent reading

[Matched prompts](null_pairs.py) take the first flagged comparison per PMID and one distinct all-aligned control matched on printed metric and preferentially year, then closest abstract length. All 20 pairs match year. Gemini sees shuffled abstracts and target strings without screen labels. It can infer the rule. Agreement is a check on parsing, not a clinical gold standard. [Lineage checks](lineage.py) keep absent p targets uncertain, require aligned arms and distinguish a possible shared cohort from mathematically forced repeated entries. Multi-visit bounds count excess entries, not distinct returning patients.
