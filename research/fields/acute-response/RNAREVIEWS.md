# Four reviews, one source for the LINC00504 mechanism

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FRNAREVIEWS.md). Please use public evidence only.

A [29 December 2026 retraction](https://doi.org/10.1080/15384047.2026.2766684) cites concerns about western blots and quantitative PCR. We followed the [2021 breast cancer paper](https://pubmed.ncbi.nlm.nih.gov/34908514/) into four earlier reviews. Each describes LINC00504 interacting with TAF15 to stabilise CPEB2 in breast cancer cells. The claim matters because three of these reviews explicitly connect the pathway to radiation response.

| Review | Where to look | What it transmits |
|---|---|---|
| [2022, radio-lncRNAs](https://pmc.ncbi.nlm.nih.gov/articles/PMC9604926/) | 59 | Radiation response, in prose and a table |
| [2024, JAK/STAT](https://pmc.ncbi.nlm.nih.gov/articles/PMC11254501/) | 18 | Molecular stability after depletion |
| [2025 online, breast cancer radioresistance](https://pmc.ncbi.nlm.nih.gov/articles/PMC12877951/) | 61 | Reduced radiosensitivity, including Table 2 |
| [2026, TAF15](https://pmc.ncbi.nlm.nih.gov/articles/PMC13820980/) | 66 | Reduced radiosensitivity |

All four references resolve to the same DOI. In the last review a table also lists reference 67. That [paper](https://pubmed.ncbi.nlm.nih.gov/36895010/) shares TAF15 and breast cancer but studies circDNAJC11 and MAPK6. Treating it as another test of the LINC00504–CPEB2 mechanism would change the question.

**Removing one source leaves zero direct experimental sources for this specific link in the four passages checked.** This does not disprove the mechanism or invalidate the rest of the reviews. All four appeared before the retraction. No guideline or patient outcome was tested here.

Selection on 2 January 2027: [Europe PMC citing records](https://www.ebi.ac.uk/europepmc/webservices/rest/MED/34908514/citations?format=json&pageSize=1000) returned 19 MED records and two preprints. Eight MED records had review indexing. We examined all four of those with PMC identifiers. A [separate title and abstract query](https://europepmc.org/search?query=TITLE_ABS%3ALINC00504%20AND%20TITLE_ABS%3ATAF15%20AND%20TITLE_ABS%3ACPEB2) returned only the original and its notice. Studies using different terms or describing the mechanism only in full text can escape that search.

[Checker](rnareviews.py) verifies versioned full texts, paragraph citations and the distinct adjacent reference. Interpretation of the passages is manual. The number of reviews citing a study measures dissemination. Counting independent support requires retaining the specific RNA, binding partner, target, cell context and endpoint.
