# Did patients function better at work?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FBREX_DOMAINS.md). Please use public evidence only.

[Otsuka's WHO application, p 28](https://cdn.who.int/media/docs/default-source/2025-eml-expert-committee/addition-of-new-medicines/a.6_brexpiprazole.pdf#page=28) attributes improvement across three domains to pooling three six-week studies. Reference 84 on p 63 is real. It reports [Orion, Fig 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC6494030/), an open-label extension recruiting from those three studies, including people who had never been randomised. The observations are at 26 and 52 weeks. Of 1,547 enrolled for 52 weeks, 723 completed that schedule. A change among observed participants cannot by itself identify the difference versus continued placebo. [Lean](BrexDomains.lean) checks the missing comparator argument for an interior score. It says nothing about the likelihood of either counterfactual.

## Reconstruct the comparison the citation invites

Use the six-week efficacy samples from [Pyxis 2 mg](https://clinicaltrials.gov/study/NCT01360645?tab=results), [Polaris 3 mg](https://clinicaltrials.gov/study/NCT01360632?tab=results) and [Delphinus 2–3 mg](https://clinicaltrials.gov/study/NCT01727726?tab=results). Week 14 in the first two includes an eight-week lead-in. Each value is the adjusted change difference against adjunctive placebo. Negative favours drug on a 0–10 self-rated impairment item.

| Item | Pyxis | Polaris | Delphinus | Common effect (approximate 95% CI) |
|---|---:|---:|---:|---:|
| Work or school | −0.19 | −0.18 | +0.16 | −0.033 (−0.302 to +0.236) |
| Social | −0.50 | −0.40 | −0.34 | −0.395 (−0.617 to −0.173) |
| Family | −0.60 | −0.48 | −0.35 | −0.449 (−0.680 to −0.219) |

[Calculation](brex_domains.py) uses inverse variance weights from printed 95% interval widths divided by 3.92 to estimate standard errors. It assumes independent trials and a common effect within each item. All three rows require the [Delphinus placebo interpretation](SDS_PAIRS.md). The registry links point to quetiapine but only the placebo differences fit the arm means and the application identifies placebo. With literal links the three-study comparisons cannot be assembled. This is an aggregate sensitivity analysis. No exact three-study individual-level model was located.

Using the alternative final-protocol sets for Pyxis and Polaris gives work −0.041 (−0.320 to +0.238) and social −0.431 (−0.659 to −0.203). Withhold family for two reasons.

* Pyxis outcome 13 (zero-based) reports week 14 family changes −0.43 and −0.70, implying +0.27. The contrast is −0.62 (−1.09 to −0.14). The displayed values disagree even in direction. Check source estimates before choosing one.
* Polaris outcome 7 links the final family contrast −0.59 to 1 mg versus placebo, where the means imply −0.51. It fits 3 mg versus placebo (−0.58 after subtraction) within rounding. The 1 mg comparison already has a separate −0.51 entry.

[The six-trial pooled paper, Tables 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6403084/) also finds an inconclusive work effect (−0.16, −0.38 to +0.06). It overlaps the trials above. Only 1,403 participants supplied baseline work ratings against 1,974 with SDS mean scores. The item can be skipped for reasons unrelated to illness. A lower overall disability score can therefore describe a different mix of people and activities. It cannot establish a return to employment. Differences in statistical significance across domains are also insufficient to establish an interaction. The application does not explicitly claim statistical significance in that sentence.

[Whose costs fell?](BREX_COST.md)
