# A safety comparison reverses in an IVF evidence table

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fivf_sources.md). Please use public evidence only.

[ESHRE's ovarian stimulation guideline](https://www.eshre.eu/Guidelines-and-Legal/Guidelines/Ovarian-Stimulation-in-IVF-ICSI) links [Annex 6, printed page 12, table 12a](https://www.eshre.eu/-/media/sitecore-files/Guidelines/COS/2025/2025_Annex-6_Summary-of-findings-tables_.pdf#page=12). Inspect its headings as well as the row. The outcome is ovarian hyperstimulation syndrome (OHSS).

| Record | Lower-risk arm implied | Comparator | Odds ratio (95% CI) |
|---|---|---|---|
| [Cochrane, 36 trials](https://www.cochrane.org/evidence/CD001750_gonadotrophin-releasing-hormone-antagonists-versus-gnrh-agonist-subfertile-couples-undergoing) | Antagonist | Agonist | 0.61 (0.51–0.72) |
| Annex as labelled, 36 trials | Long agonist, 73/1000 | Antagonist, 114/1000 | 0.61 (0.51–0.72) |

For long agonist relative to antagonist, reciprocating the published rounded odds ratio gives approximately 1.64 (1.39–1.96). The absolute risks in the annex are illustrative. The difference is 41 per 1000 in the wrong direction if an automated reader accepts the column headings. This does not estimate actual patient harm. The [guideline recommendation](https://doi.org/10.1093/humrep/deag018) favours the antagonist on safety, consistent with Cochrane. We cannot infer that anyone followed the inverted comparison. The [direction check](effect_direction.py) requires manual matching of endpoint, study set and arm identities before comparing odds. It does not infer causation or verify trial eligibility.

## Zero is an unsafe substitute for missing

The same page displays anticipated long-agonist risks of zero with intervals from zero to zero alongside unavailable relative effects. [Toftager et al.](https://pubmed.ncbi.nlm.nih.gov/27060174/) reported severe OHSS in 27/528 antagonist and 44/495 agonist participants and moderate OHSS in 54/528 and 77/495. Thus a zero taken literally would misrepresent both outcomes. The table footnote derives anticipated risks from a comparison risk and relative effect. If the latter is unavailable, retain a missing value. Do not replace the modelled cell with the raw trial rate.

The [layout audit](annex_zero.py) paired 95 zero displays and zero-width intervals with unavailable relative effects on 33 pages of the linked PDF. A literal phrase search found 47, with the remaining 48 split across lines. The ledger indexes page-local lines from Poppler 26.12.0 layout output, starting at one. Every usable risk stays blank. These are candidate display issues, not 95 confirmed false trial results. We visually checked page 12. Gemini reviewed the extracted page against supplied counts and flagged direction independently of the subsequent Cochrane check. No human adjudication or confirmation of the underlying software mechanism.

## A different failure that barely changes the pooled ratio

[Datta et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7902993/) describe Oudshoorn as contributing cumulative outcomes over 18 months. Their Figure 6 instead matches [Oudshoorn Table IV, printed p. 2512](https://researchmgt.monash.edu/ws/portalfiles/portal/255080485/255080255_oa.pdf#page=7), first cycle including fresh and frozen transfers. Two women lacked cycle data. [Table II, printed p. 2510](https://researchmgt.monash.edu/ws/portalfiles/portal/255080485/255080255_oa.pdf#page=5) gives the full randomised comparison for ongoing pregnancies within 18 months leading to live birth, including spontaneous conceptions.

| Window | Reduced dose | Standard dose | Difference | Five-trial fixed RR |
|---|---:|---:|---:|---:|
| Figure 6 | 91/253 (36.0%) | 104/266 (39.1%) | −3.13 pp | 0.960 (0.860–1.071) |
| Table II substitution | 169/255 (66.3%) | 185/266 (69.5%) | −3.27 pp | 0.966 (0.883–1.057) |

[Recalculation](ivf_horizon.py) holds the other four rows fixed. Results include the high-responder subset and the earlier [Zhang stress test](ivf_bundle.md). The first-cycle endpoint is meaningful. A patient asking about the whole treatment period would get a number about 30 percentage points lower in each arm if given that endpoint. This difference combines opportunity, conception route, time and missingness. It is not a causal benefit from extending treatment.

Other Figure 6 checks by depth of verification

* [Van Tilborg](https://pubmed.ncbi.nlm.nih.gov/29121326/) matches 117/261 and 106/250 at 18 months.
* [Heijnen](https://pubmed.ncbi.nlm.nih.gov/17336650/) highlights term births at a year. The [companion economic analysis](https://doi.org/10.1093/humrep/dem372) reports singleton and multiple live birth deliveries summing to 92 and 102. Term-only counts differ.
* [Casano](https://pubmed.ncbi.nlm.nih.gov/23086704/) and [Liu](https://pubmed.ncbi.nlm.nih.gov/32211953/) confirm allocations and cumulative outcome reporting. Exact event counts remain unverified against original tables.

These two audits trace different publications. No citation path from the Datta discrepancy to the ESHRE reversal is asserted.

[Gemini experiment and additional dose tables](ivf_reader.md) test propagation and row-specific direction checks.

[Full numerical screen and letrozole reconstruction](annex_math.md) follow the 18 rows whose intervals exclude one.
