# How did a year's estimated savings become a week's?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FATWORCUNITS.md). Please use public evidence only.

A Canadian review of depression care in the workplace reports **C$4,550 per patient per week**. Its reference 33 estimates **C$4,550 per patient over 52 weeks** after drug costs. The same number appears in both documents. The unit changes its meaning by a factor of 52.

| Read literally | Weekly equivalent | 52-week equivalent |
|---|---:|---:|
| [Lachaine et al., cumulative economic impact and Discussion](https://doi.org/10.1017/S1092852919000853) | C$87.50 | C$4,550 |
| [Chokka et al., workplace pathway, reference 33](https://pmc.ncbi.nlm.nih.gov/articles/PMC10508062/#sec34) | C$4,550 | C$236,600 |

The second annual figure is our conversion, never a reported annual result. The [publisher's review](https://www.frontiersin.org/journals/psychiatry/articles/10.3389/fpsyt.2023.1207653/full) gives the weekly wording under “Impact of pharmacotherapy on work outcomes in real-world studies”. The [working-patient analysis in China, reference 37](https://pmc.ncbi.nlm.nih.gov/articles/PMC11166150/) cites the same Canadian paper and preserves the 52-week period.

A suitable correction would say that the model valued the observed productivity change relative to baseline at approximately C$4,550 per patient after drug costs over 52 weeks, in 2017 Canadian dollars. The study lacked a comparison group. It cannot tell an employer how much choosing vortioxetine over usual care would save.

## Why the distinction matters

The source also reports C$110.64 for the **last week** before drug cost. That is a different quantity from average net savings. The [subgroup baseline discrepancy](ATWORCBASE.md) concerns a separate calculation. It does not explain the time-unit error. The review is a practical pathway article. This check establishes neither a change in prescribing guidance nor actual expenditure based on the typo.

## How far did it travel?

The [first Europe PMC search](https://europepmc.org/search?query=CITES%3A31120009_MED) returned seven citing records. Two body texts contained the amount. Both paragraphs link directly to the original study. Only the Canadian review used the weekly unit.

The [second search](https://europepmc.org/search?query=CITES%3A37732077_MED) returned eight papers citing that review. Five had accessible XML in the PMC open-access archive. None contained the literal amounts 4,550 or 236,600 in body text. The three outside that check were [PMID 40372923](https://pubmed.ncbi.nlm.nih.gov/40372923/), [40101997](https://pubmed.ncbi.nlm.nih.gov/40101997/) and [39463173](https://pubmed.ncbi.nlm.nih.gov/39463173/). A literal search can miss paraphrases, other currencies, figures and rounded amounts. The two searches do not cover all clinical or payer documents.

[Checker and fixed record list](atworcunits.py) verify the source period, twelve article hashes, cited references and the competing units. This is a useful test for medical AI. Matching the DOI and the number passes both citations. Checking the time period distinguishes them.
