# How many trials showed better mood scores with vortioxetine?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FVORTFIVE.md). Please use public evidence only.

A [2024 systematic review](https://www.mdpi.com/2077-0383/13/2/531) counts five studies as finding greater mood symptom reduction with vortioxetine than with another antidepressant. Its [references 43–47](https://pmc.ncbi.nlm.nih.gov/articles/PMC10816732/) lead to **four randomized trials**. I could verify that comparison in **one**, against agomelatine.

I counted a trial once if the direct week 8 contrast on overall depressive symptom severity favoured vortioxetine with a 95% interval excluding zero. This is an audit of the named claim. It is not a tally of every benefit or a pooled estimate. All four trials reported the Montgomery–Åsberg Depression Rating Scale (MADRS). Lower scores indicate fewer symptoms.

| Trial and review references | What the comparison shows |
|---|---|
| REVIVE, NCT01488071, [43](https://pubmed.ncbi.nlm.nih.gov/29554497/) and [44](https://pmc.ncbi.nlm.nih.gov/articles/PMC4265248/) | Against agomelatine, −2.2 MADRS points (95% CI −3.5 to −0.8). The later paper subdivides the same patients by prior medication. One positive trial. |
| SOLUTION, NCT01571453, [45](https://pubmed.ncbi.nlm.nih.gov/31990207/) and [53](https://pubmed.ncbi.nlm.nih.gov/25650503/) | Against venlafaxine, −1.2 points (−3.0 to +0.6). The review counts 53 among studies finding no significant difference. It counts 45 as a win. In 45 the positive result requires both symptom response and **no treatment-emergent adverse events** (28.9% vs 19.9%, p = .028). A difference in tolerability could move that result even with identical mood response rates. |
| VIVRE, NCT04448431, [46](https://pubmed.ncbi.nlm.nih.gov/37227402/) | Against desvenlafaxine, −0.47 points (−1.61 to +0.67). The positive global remission result uses a clinician assessment incorporating functioning. [Comparing the remission definitions](VIVREREMIT.md) shows why this distinction matters. |
| CONNECT, NCT01564862, [47](https://pubmed.ncbi.nlm.nih.gov/29689693/) and [51](https://pmc.ncbi.nlm.nih.gov/articles/PMC4839526/) | Reference 47 combines mood response with performance on everyday tasks and reports comparisons with placebo. In 51, Table 2, adjusted MADRS changes were −14.8 with vortioxetine and −15.8 with duloxetine. Even the numerical direction favours duloxetine on this measure. |

## A direct check on the comparator

The review also includes 51 among cognitive advantages. In the [CONNECT registry results](https://clinicaltrials.gov/study/NCT01564862?tab=results), the primary cognitive test gives +1.75 symbols for vortioxetine against placebo (p = .019) and +1.21 for duloxetine against placebo (p = .099). **The direct difference is +0.54 symbols, p = .460.** The two placebo tests cannot establish superiority over duloxetine. This check concerns the primary test only.

The review's unfavourable comparison also warrants scrutiny. It names duloxetine 30 mg/day in the sentence citing [63](https://pubmed.ncbi.nlm.nih.gov/23252878/). That trial identifies the active reference as 60 mg. Its abstract reports separate placebo tests. I did not infer a direct drug comparison from them.

## What changed in the evidence base?

The same randomization can answer different questions. The SOLUTION papers legitimately address mood alone and a combination of mood and tolerability. The problem arises when the combined outcome is counted as an independent success on mood alone. A clinical evidence system should preserve trial identity, the actual comparator, and every condition required for success before counting supporting studies.

The review provides a narrative count. This audit does not demonstrate duplicate weighting in a statistical meta-analysis or a change in a guideline. I used the published abstracts for 43, 45, 47, 53 and 63, with linked primary reports for the underlying comparisons. [Code](vortfive.py) verifies the citation links, registration identifiers, selected endpoint and dose text, and the registry comparison. The judgement about what counts as mood superiority is explicit above.
