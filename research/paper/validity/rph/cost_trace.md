# Where did the $18,592 figure go?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fcost_trace.md). Please use public evidence only.

Two later reviews use the same lower and upper amounts from [Njagi et al.](https://doi.org/10.1093/hropen/hoad007). The [Indian expenditure audit](art_cost_source.md) shows why the upper value cannot be a weighted average of the groups cited for it.

| Later work | Location and use | What changed |
|---|---|---|
| [Discontinuation scoping review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10894784/) | Introduction, reference 7, background on financial losses | Describes $2,109 to $18,592 per fresh cycle. The underlying expenditure table does not establish the number of cycles or distinguish fresh from frozen treatment. |
| [Review of genetic factors in fertilisation failure](https://pmc.ncbi.nlm.nih.gov/articles/PMC13227840/) | Introduction, reference 5, background on ART costs | Gives the same amounts as a worldwide range. The source selected studies in low- and middle-income countries and used purchasing-power adjustment. |

The first passage adds precision about treatment and the second expands geographic scope. Both rely on one estimate. Neither passage establishes that the sum entered a pooled treatment effect, budget decision or guideline. We found no basis to assign a patient impact to these repetitions.

## What was searched

The [OpenAlex citing query](https://api.openalex.org/works?filter=cites:W4322730891) returned 377 distinct records in the saved enumeration. The work metadata's separate citation count was 394. Coverage follows the enumerated IDs. Of those, 223 had no PMC identifier in the returned metadata, five had identifiers but no XML retrieved and 149 had article bodies. This is a partial, access-selected cohort.

* One of the 149 bodies had a match to 18,592 or 18,593 in the formats screened. Its paragraph also contained the lower endpoint and an explicit reference to the source.
* The discontinuation review was one of the five unavailable XML records. A separate web search located the passage and the [publisher-deposited bibliography](https://api.crossref.org/works/10.1007/s10815-023-02982-x) confirms reference 7. It is counted separately. The manual search was targeted and incomplete.
* The screen checks the body for the amount independent of citations, then checks linked paragraphs. It can miss paraphrases, other rounding, images, abstract-only statements, supplementary files and derived calculations. An unmatched record cannot be declared free of reliance.

## A second source of missed citations

141 bodies explicitly linked the review. Five more contained it inside a numbered citation range. For example, [this article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12545081/) cites 20–22 with hyperlinks only at the endpoints. The review is 21. We accept an implicit link only if the endpoint IDs agree with their bibliography numbers, both are bibliographic links separated by a dash and every interior label is unique. The five are recorded separately. Three bodies remain unresolved by these rules. Inclusion in a range does not establish which part of a statement a paper supports.

[Discovery and retrieval](cost_trace_fetch.py) · [Body and range checks](cost_trace.py) · Coverage and source hashes. The snapshot records public identifiers and digests, without article bodies. The five missing files and the 223 records without a PMC ID are retained. The live query can change. Snapshot verification checks the frozen article hashes and extracted fields independently of live discovery.

[Where WHO cited the cost review and what changed after a separate correction](who_version.md)
