# When a real DOI lends credibility to a different study

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Fselection%2FBIB25.md). Please use public evidence only.

The [screen](bib25.py) used 338 PMC records from Europe PMC, Frontiers in Psychiatry, title term depression, open access, indexed year 2025. Volume year can include articles published online in January 2026. We inspected version 1 PMC XML. A PMID can be added during indexing. Check publisher text before attributing any mismatch to the submitted manuscript.

Of 20,304 bibliography entries, 17,071 titles could be compared via MED identifiers and 25 more via DOI fallback in Europe PMC. The remaining 3,208 include books, missing fields and records outside index coverage. The script measures Dice overlap of distinct lowercase ASCII alphanumeric tokens. Below 0.5 yielded 82 and 17 flags respectively. This exploratory cutoff misses plausible rewrites and penalises translation. Entries can recur across papers. No estimate of AI prevalence follows.

## Three largest PMID clusters

* [Northern Peru](https://doi.org/10.3389/fpsyt.2025.1616381). All 12 low scores involve Spanish titles with English translations. Do not rank papers by raw counts.
* [Adolescent group EMDR](https://doi.org/10.3389/fpsyt.2025.1691529). Eleven flags among 82 references. The authors report no generative AI. Reference 66 presents an EMDR versus CBT comparison. The [linked trial](https://doi.org/10.1186/s12888-016-1081-5) compares venlafaxine with sertraline alongside psychotherapy in refugees. Reference 78 presents a multisite EMDR evaluation where the [record](https://doi.org/10.1111/camh.70029) describes a systematic review. Reference 80 turns a [review of psychological outcomes among Turkish adults](https://doi.org/10.3389/fpubh.2025.1664212) into an adolescent peer support initiative. Counting the latter as intervention evidence changes the question answered.
* [Post-stroke CBT prediction](https://doi.org/10.3389/fpsyt.2025.1722447). Nine flags among 35 references (4, 16–19, 23, 25, 27, 28). The authors disclose AI assistance with language and structure including the Discussion. Reference 17 presents a CBT meta-analysis where the [trial](https://pubmed.ncbi.nlm.nih.gov/33588596/) compares drugs for acute stroke. Reference 27 presents a CBT response study where the [paper](https://pubmed.ncbi.nlm.nih.gov/30334861/) addresses ethnographic methods. The [correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC12893121/) concerns equal contribution. Genuine nearby reviews such as [reference 26](https://pubmed.ncbi.nlm.nih.gov/35352629/) must be assessed separately.

In the last two clusters all 20 DOI strings agree with the DOI in the corresponding MED record. Crossref corroborates the target works. The screen prints both titles for inspection. The publisher pages also print the mismatched titles and DOIs for the two comparator examples. These are demonstrable errors in evidence attribution. Whether a similarly titled work exists elsewhere, how the text was produced and whether conclusions survive removal require separate checks. AI disclosure is neither a ground truth label for individual references nor evidence that an entire paper was generated.

Recheck with a scratch directory argument and requests installed. Retain cached records privately. Index metadata can change. Lookups and the original XML stay outside Git.

The [outcome and regression audit](EMDR.md) checks the adolescent study independently of its references.

The [stroke model audit](STROKEGRID.md) reconstructs the ROC plot and checks the treatment allocation inference.

A [denominator audit](DENOM25.md) checks how often simple tables reconcile and whether pairing changes a published comparison.

The [prediction timing audit](CLOCK25.md) classifies ROC abstract hits by the time represented by the outcome.
