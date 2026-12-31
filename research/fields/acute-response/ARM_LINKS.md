# What reached the WHO Essential Medicines application?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FARM_LINKS.md). Please use public evidence only.

The [Otsuka application dated 30 October 2024, Table 3, p 35](https://cdn.who.int/media/docs/default-source/2025-eml-expert-committee/addition-of-new-medicines/a.6_brexpiprazole.pdf#page=35) identifies placebo correctly in Delphinus. Three printed 95% intervals exclude zero where the [trial record](https://clinicaltrials.gov/api/v2/studies/NCT01727726) includes it. All three accompanying p values exceed .05. I checked the rendered page. The first two errors recur on p 86. Count them once each.

| Six-week difference vs placebo | Registry | Application p 35 | Printed p |
|---|---|---|---:|
| Quetiapine XR, depressive symptoms | −1.63 to +1.04 | −1.63 to −1.04 | .66 |
| Brexpiprazole, disability mean | −0.52 to +0.07 | −0.52 to −0.07 | .13 |
| Brexpiprazole, work/studies | −0.25 to +0.56 | +0.25 to +0.56 | .45 |

The first and third printed intervals even miss their own point estimates (−0.30 and +0.16). The second contains its estimate but suggests a statistically detectable functional improvement that the text explicitly disclaims. A system extracting only intervals could classify all three incorrectly. No uniform reversal of subtraction order fixes this, as [Lean verifies](ArmLinks.lean).

Across all seven reported triples of estimate and limits on p 35, all absolute values match. Three have every sign reversed relative to drug minus placebo (quetiapine disability, brexpiprazole social and family items). In addition to the three rows above, brexpiprazole MADRS has a positive estimate with an entirely negative interval. Page 86 restores the negative estimate. These discrepancies point in several directions and establish no intent. [Check](arm_links.py) compares hand-transcribed entries with registry values. PDF SHA-256 a10a1d4bcdfe491acdff03f943fa7097aee00abe62835dfeb1430055945a4803.

## Did the registry link error recur?

Of the [42 paired studies](SDS_PAIRS.md), 21 had at least three arms. Nineteen supplied 87 two-group numerical contrasts for the selected outcomes. Compare the absolute reported contrast with every absolute arm difference allowing half a last displayed unit per number. In 75 cases only the linked pair fits. Ten fit multiple pairs including the linked pair. Only two exclude their linked pair, both Delphinus. This diagnostic assumes contrasts of the displayed means and cannot detect a reversed direction. The previously identified trial is included. This is a targeted check, not an independent prevalence estimate.

The [Cochrane review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10406422/) explicitly excluded the quetiapine arm under its comparator criteria. The [WHO committee, executive summary p 17](https://iris.who.int/bitstream/handle/10665/382350/B09544-eng.pdf) declined listing, citing modest incremental benefit and alternatives. Neither document establishes propagation of the US arm error or a changed policy decision. The applicant's table and appendix are dependent descriptions of one experiment.

[Does the cited evidence establish a benefit at work?](BREX_DOMAINS.md)
