# Beyond the HTA journal

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Foutside_plan.md). Please use public evidence only.

Freeze after checking PubMed search count (4075), before fetching records. Query:

    (noninferiority[tiab] OR non-inferiority[tiab]) AND randomized controlled trial[pt] AND 2020:2025[dp] NOT "Health Technol Assess"[jour]

All returned identifiers. Report coverage by journal and declared grant metadata (present versus absent only, no attribution to industry). Require a technical abstract and one English plain-language summary indexed with that article. This is a sample of indexed pairs. It misses stand-alone summaries and untagged trials. Count reports, not independent trials.

Apply [the existing review rules](hta_plan.md) to each pair. Separate failed, mixed, unclear and successful tests. Read for plain-language communication of the clinical uncertainty even without numerical margins, including reports of worse outcomes. Do not label descriptive similarity as a false assertion that the test passed. Keep superiority statements about other outcomes separate. Denominators for paired analyses exclude records without primary clinical noninferiority results. Preserve anonymised aggregate counts for unpaired reports and source identifiers and text hashes for pairs. No pooling with the earlier journal.
