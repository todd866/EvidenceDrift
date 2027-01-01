# Who actually received sham stimulation?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FSAFETYARMS.md). Please use public evidence only.

[Chai et al.](https://doi.org/10.3389/fpsyt.2026.1962608) describe 225 controls as receiving sham stimulation in their safety analysis. Matching [Figure 5 on page 9](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/pdf#page=9) to their own Table 1 puts **144 of those 225 controls (64%) in comparisons between active forms of ECT**. The pooled calculation reproduces. The comparison it describes does not.

## Reconstruct the safety forest

| Figure 5 rows | Experimental events / total | Control events / total | Fixed-effect odds ratio (95% interval) |
|---|---:|---:|---:|
| All seven as printed | 40/227 | 43/225 | 0.88 (0.52–1.49) |
| Four ECT comparisons | 21/145 | 31/144 | 0.58 (0.30–1.12) |
| Remaining three including unresolved Rush row | 19/82 | 12/81 | 2.05 (0.80–5.26) |
| Huang and Luo only | 4/58 | 2/58 | 1.85 (0.37–9.15) |

The [calculation](safetyarms.py) retains the forest's column order throughout. It uses Mantel–Haenszel odds ratios, omits double-zero rows from the odds ratio and adds 0.5 to each cell for a single zero. The headcounts include the double-zero row. The ECT subset combines different active comparisons and has no common sham interpretation. The last row is a sensitivity check on matching labels, with just six events. These estimates establish neither excess harm nor equivalent safety.

Table 1 describes Li, Dominiak, Tan and Zhao as active ECT comparisons. For example, [Dominiak et al.](https://pubmed.ncbi.nlm.nih.gov/33310500/) explicitly assigned 45 people to bilateral and 46 to right unilateral ECT. Comparing different ECT techniques answers a different safety question from offering stimulation versus sham.

## Which seven trials?

The seven rows flagged for safety in Table 1 include Wu and exclude Rush. Figure 5 instead plots Rush (15/24 versus 10/23) and omits Wu. Huang and Luo are the only two names in Figure 5 also marked for safety with sham in Table 1. Primary verification of their event definitions remains open.

* **Rush.** Table 1 links both Rush 2005 and Kang 2026 to reference 54, which is [Kang's adolescent trial](https://doi.org/10.1001/jamanetworkopen.2026.17336). The likely [Rush trial](https://pubmed.ncbi.nlm.nih.gov/16139580/) evaluated implanted vagus nerve stimulation. Figure 6C labels its only 47-person comparison tDCS versus sham, with no implanted VNS node. Equal sample sizes do not establish which records the authors analysed.
* **Wu.** Table 1 labels Wu 2026 direct current (tDCS). [Wu's paper](https://doi.org/10.1038/s41746-026-02575-9) describes alternating current (tACS). Its week-four Hamilton response counts of 26/60 and 5/60 match Figure 3. Wu reports ten and six adverse events. Event counts alone do not tell us how many distinct participants had at least one event, so we did not insert these numbers into Figure 5.

There is a separate scale discrepancy in Figure 3. The Rush row uses 20/112 and 8/110, giving an odds ratio of 2.77 (1.16–6.60). Rush reports primary 24-item Hamilton response rates of 15.2% and 10.0%. With those denominators the only integer counts are 17 and 11, giving 1.61 (0.72–3.62) by the same unadjusted log-Wald calculation. The secondary self-report rates of 17.0% and 7.3% do not reproduce both plotted counts either. This reconstruction assumes the intended citation was Rush, which the bibliography fails to resolve.

## A consistent table can describe the wrong comparisons

The [earlier consistency check](ODDSCLOSURE.md) found all 15 safety point estimates algebraically compatible. Yet the safety rows in Table 1 contain no link between ECT and the sham group of treatments. [Figure 6C](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2026.1962608/pdf#page=10) supplies two such links, BT ECT versus sham and LUL ECT versus tACS. Neither appears among those rows. The diagram contains one triangle and one four-edge cycle, despite the text describing two triangles.

A reusable audit needs to check treatment identity, outcome definition and comparator before testing the numerical model. We have no original analysis file to distinguish mislabelling in the publication from miscoding in the analysis.
