# Could a reader have checked the plan?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2FPROTOCOLS.md). Please use public evidence only.

Among the 1,000 sampled treatment trials, 289 have a protocol or statistical analysis plan attached to the current registry record. Only 18 have an attached file whose recorded upload predates primary completion. The distinction matters for retrospective audit. A date typed on the title page cannot tell a reader when the file became accessible.

| Trials with at least one qualifying file | Protocol | Analysis plan | Either |
|---|---:|---:|---:|
| Attached now | 287 | 282 | 289 |
| Document dated before study start | 76 | 44 | 78 |
| Upload before study start | 9 | 9 | 10 |
| Document dated before primary completion | 240 | 174 | 248 |
| Upload before primary completion | 17 | 15 | 18 |

These are unweighted counts from the [frozen sample](FRAME.md), with 200 trials per year. A combined file can qualify for both columns. A trial can contribute different files to different rows. Dates must fall strictly before the comparison date at the recorded precision. Upload is distinct from public release. Primary completion may precede or follow access to unblinded data.

The historical version service was unavailable to this audit. The current attachments are not necessarily the originals. Other archives, earlier postings and the prospectively registered fields themselves may document prior plans. [ClinicalTrials.gov](https://www.clinicaltrials.gov/submit-studies/prs-help/results-quality-control-review-criteria) describes uploading protocols and analysis plans with results and allowing revisions. All 264 trials with registry results had an attachment, compared with 25 of the remaining 736. Late attachment alone is no evidence of outcome switching.

## Five records with an early upload and a strict registry-to-paper link

This is a selected intersection of the 18 with the original 268 strict candidates. We checked the seven early files for these five trials against current registry entries and reported outcomes. Two comparisons used full article text. Three were limited to abstracts. These checks cannot measure the prevalence of undisclosed changes.

* **Spinal manipulation.** The [protocol, pp. 2, 5–6](https://cdn.clinicaltrials.gov/large-docs/24/NCT05162924/Prot_000.pdf), [record](https://clinicaltrials.gov/study/NCT05162924) and [abstract](https://pubmed.ncbi.nlm.nih.gov/38369221/) agree on pain and disability as primary outcomes. The paper reports different conclusions for those outcomes. This is a useful positive check on an extraction system that might retain only pain.
* **Web-based weight management.** The [plan, p. 2](https://cdn.clinicaltrials.gov/large-docs/45/NCT03435445/SAP_001.pdf) specifies Hochberg adjustment and a 2.5% family-wise level at each time point. The [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC7677024/) names Bonferroni. Its methods retain both 12 and 24 weeks, whereas the [registry](https://clinicaltrials.gov/study/NCT03435445) highlights 24 weeks. The file was uploaded after study start. The methods differ in wording and procedure. Without the underlying family of contrasts, unadjusted tests and analysis code we cannot infer a change in the conclusion. Table 2 gives across-group tests, which do not establish every pairwise contrast.
* **Implant removal.** The [analysis plan, pp. 3–4, 8–9](https://cdn.clinicaltrials.gov/large-docs/37/NCT04120337/SAP_000.pdf) and [article](https://pmc.ncbi.nlm.nih.gov/articles/PMC9527454/) put complications first and removal efficacy second. The [registry](https://clinicaltrials.gov/study/NCT04120337) also lists successful removal among primary outcomes. The plan uses a two-week follow-up visit whereas the registry gives four weeks for complications. The paper's safety conclusion and lower device-only success rates can coexist because they answer different questions.
* **Dry needling.** The [protocol, p. 5](https://cdn.clinicaltrials.gov/large-docs/52/NCT03719352/Prot_SAP_ICF_000.pdf) and [abstract](https://pubmed.ncbi.nlm.nih.gov/34553614/) describe seven-day measurements. The [registry](https://clinicaltrials.gov/study/NCT03719352) gives a one-week primary endpoint but only one day between start and primary completion. Those dates cannot accommodate the stated follow-up if interpreted literally. Incorrect metadata could explain the conflict. The dates also affect our early-upload classification.
* **Achilles tendon repair.** The [record](https://clinicaltrials.gov/study/NCT04263493) names a heel-rise test at one year. The [plan, pp. 5 and 7](https://cdn.clinicaltrials.gov/large-docs/93/NCT04263493/Prot_SAP_000.pdf) describes a relative deficit and uses percentages for the sample size. Its printed formula has ambiguous parentheses. The [abstract](https://pubmed.ncbi.nlm.nih.gov/38353060/) gives absolute side-to-side differences of −2.2 and −2.1 cm. A full report or amendment might contain both scales. We cannot establish a switch from the abstract.

## A numerical check on the last distinction

Take two hypothetical people per group. In each group the uninjured heights are 60 and 120 mm, in that order. Deficits below are positive magnitudes. The raw mean deficits are always 22 and 21 mm. Only the pairing of each deficit to its reference changes.

| Synthetic pairing | Standard deficits (mm) | Delayed deficits (mm) | Mean percentage deficit, standard | Delayed |
|---|---|---|---:|---:|
| A | 32, 12 | 11, 31 | 31.67% | 22.08% |
| B | 12, 32 | 31, 11 | 23.33% | 30.42% |

Each relative mean is the average of two individual ratios. Every statistic based solely on the two sets of raw deficits is unchanged, but the relative ordering reverses. A common divisor would preserve rank. The [Lean proof](Scale.lean) checks both cases. These are synthetic numbers illustrating non-identifiability. No reversal is claimed in the trial.

[Metadata retrieval](documents.py) · [File selection](protocol_check.py) · Counts · Twenty document hashes · [Passage checks](early_check.py)
