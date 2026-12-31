# What does a citation to the IVF report-card study actually support?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcitation_scope.md). Please use public evidence only.

Three later papers use the same health economics article for statements about pregnancy outcomes or the affordability of repeat treatment. **All three uses occur in introductions.** Counting them as independent confirmation of patient response to report cards would manufacture support for that claim.

The [2019 article](https://doi.org/10.1002/hec.3900) describes a change in how US fertility clinic information was displayed and how choice varied with multiple-birth rates. The [working paper analysis](report_card.md) concerns estimated preferences inferred from market shares. The journal abstract does not establish clinical pregnancy rates, interindividual variability or the effect of out-of-pocket costs on repeat treatment. The final full text was unavailable to this audit. These are questions for source verification, not determinations that the statements are false or absent everywhere in the article.

## Following the references

[OpenAlex](https://api.openalex.org/works?filter=cites:W2256436066) returned nine works. Crossref deposited references identified the article by DOI in seven and by title alone in one more. Six citing works yielded full XML. Five had identifiable in-text uses, with seven mentions between them.

| Citing work | Location | What the citation is being asked to support |
|---|---|---|
| [Review of treatment costs in lower-income countries](https://pmc.ncbi.nlm.nih.gov/articles/PMC10029849/) | Introduction, Wu 2019 | The connection between out-of-pocket expenses and willingness or ability to undergo repeat cycles. This is a different exposure and decision. |
| [Study of short-chain fatty acids](https://pmc.ncbi.nlm.nih.gov/articles/PMC10180850/) | Introduction, ref 3 | An assessment of clinical pregnancy outcomes as unsatisfactory. No performance benchmark is identified by the citation. |
| [Dyslipidemia case–control study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12826224/) | Introduction, ref 2 | Clinical pregnancy rates per cycle and variation between individuals. The report-card model concerns clinic-level live births and multiple births. |
| [MRI price disclosure](https://pmc.ncbi.nlm.nih.gov/articles/PMC12809894/) | Introduction, ref 21 | Presentation can matter for consumer response. This is a plausible analogy. The citation gives 28(8), 1056–69 while [the journal record](https://api.crossref.org/works/10.1002/hec.3900) gives 28(7), 868–83. Title and author match. |
| [Russian insurance policy analysis](https://doi.org/10.3897/popecon.4.e59062) | Literature review, ART usage factors, methods table B49 | The first two mentions concern information and utilisation. The table pairs Wu with another source beside internet access as an awareness proxy. Evidence on displaying outcomes cannot by itself validate that proxy. |

The [digital reporting review](https://doi.org/10.2196/80435) remains unconfirmed. Neither its 81 Crossref references nor the main XML reference list matched the title or DOI. Supplements and index matching remain possible explanations. The remaining three [clinical](https://doi.org/10.1016/j.rbmo.2021.08.030), [molecular](https://doi.org/10.1096/fj.202504288rr) and [economics](https://doi.org/10.1016/j.econlet.2020.109629) articles have bibliography matches only in this replay. No inference about citation use follows from the articles' topics.

## What stronger evidence looks like

For repeat treatment, a [US study of insurance mandates and discontinuation](https://pubmed.ncbi.nlm.nih.gov/36368429/) measured a more relevant endpoint. Patients in states without mandates had an adjusted discontinuation risk ratio of 1.26 versus states with comprehensive coverage mandates. State policy differs from individual out-of-pocket expense. Neither that estimate nor the report-card model establishes the size of the cost effect in lower-income countries.

## Audit boundary

The index snapshot lists DOI, deposited reference count, DOI matches and title matches after the cohort comparison line. The manifest fixes the nine works and manual annotations. The [extractor](citation_scope.py) checks the citing DOI and XML hash, follows explicit reference IDs through paragraphs and table rows, checks a phrase for the assigned role and records context hashes. Title matching is a candidate identifier. Human reading supplied the classifications. A hash verifies continuity of the text, not its meaning. The three candidate mismatches did not supply effect estimates at those citation locations. This selected citation neighbourhood cannot estimate a field-wide error rate.

[Reconstructing the fertility cost review from its supplement](art_cost_units.md)
