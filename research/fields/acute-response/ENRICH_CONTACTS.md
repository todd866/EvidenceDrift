# Can a service count identify a relationship?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FENRICH_CONTACTS.md). Please use public evidence only.

[White et al., ENRICH process study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10240623/) used a threshold developed with lived-experience advisers. Engagement required at least two meetings, including one in the community after discharge. It measures receipt of a minimum service. Whether two people trusted one another is a separate question.

## Reconstructing the distinction

The Results give 265 participants with contact data, 163 engaged and 91 with zero face-to-face contacts after discharge. The engaged group's reported post-discharge minimum is one. These margins fix every cell.

| Post-discharge face-to-face contacts | Engaged | Below threshold |
|---|---:|---:|
| None |0|91|
| At least one |163|11|

A flag for any such contact agrees with the threshold for 254/265 (95.8%). This is overlap within the same observation period. It has no prospective prediction interpretation. A person unable to arrange another appointment and a person who declined after losing trust can occupy the same cell.

The study assigned zero minutes and zero relationship-building activities when there was no contact. Table 3 associates each additional first-contact activity with higher odds of reaching the threshold (OR 1.42, 95% CI 1.13–1.85). Its count component estimates IRR 0.97 (0.88–1.09). These model components ask different questions. First-contact activities were not randomised. Published margins cannot separate the contribution of having any first contact from variation in its content among those who met. The 91 zeros above concern the later period and cannot be substituted for missing first meetings.

## An impossible distribution under ordinary quartiles

The [published PDF, p. 4](https://journals.sagepub.com/doi/pdf/10.1177/00207640221148090#page=4) and [archived XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC10240623.1/PMC10240623.1.xml) give 163 engaged participants, post-discharge mean 7.1, SD 4.0 and quartiles 1 and 14. Conventional unweighted quartiles require at least 40 observations in each tail. Even allowing the quartiles to round to whole contacts, the low tail lies at or below 1.5 and the high tail at or above 13.5. A mean in [7.05,7.15] implies

    SD² ≥ 40 × (5.55² + 6.35²) / 163 > 4.05².

The population denominator is the more permissive choice. [Lean](EnrichContacts.lean) checks the tail bound by induction, conditional on these counts. A unit of 1/16300 represents any mean of 163 integer contacts exactly. [Python](enrich_contacts.py) checks the source and obtains a minimum SD of 4.178 with rounding, 4.527 using the displayed quartiles exactly. A transcription error or a different denominator could explain this. Aggregate data do not tell us which number to replace.

## What survives

The [randomised trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776565/) measured readmission using separate records (136/287 versus 146/291, adjusted RR 0.97, 95% CI 0.82–1.14). The inconsistency above does not overturn that result. The complier analysis (RR 0.88, 0.76–0.99) relies on receipt assumptions. It cannot identify the effect of trust itself.

[Sells et al.](https://pubmed.ncbi.nlm.nih.gov/16870970/) assessed perceived relationship qualities at six and twelve months and reported a peer advantage at six months only. Separate significance tests do not demonstrate a time interaction. Preserve both waves. For ENRICH, link attempted and completed contact times, reasons for gaps, worker changes, patient and worker accounts and readmission dates. A return to hospital can itself prevent community contacts. Estimate the effect of an offer separately from the course of relationships after meeting.

[What does the reported complier result estimate?](ENRICH_ESTIMAND.md)

[Does the report preserve the legal status of the first return?](ENRICH_ORDER.md)

[Who decides when the relationship ends?](PEER_CHOICE.md)
