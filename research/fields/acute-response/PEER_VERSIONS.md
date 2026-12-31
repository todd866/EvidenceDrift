# What was added when patients were offered peer support?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPEER_VERSIONS.md). Please use public evidence only.

The [Dutch alcohol guideline](https://richtlijnendatabase.nl/richtlijn/stoornissen_in_het_gebruik_van_alcohol_2023/interventies_gericht_op_maatschappelijk_en_persoonlijk_herstel.html) cites two positive estimates from [White, Table 1 and Figures 3–4](https://doi.org/10.1186/s12888-020-02923-3). White explicitly distinguishes adjunctive and substitute roles. All seven contributions to these two estimates are adjunctive. They come from five trials. None required alcohol-use disorder in the review's population description. Neither pooled endpoint measures drinking. Comorbidity remains possible and the guideline discusses other evidence.

| Trial | What changed compared with control | Recovery weight | Empowerment weight |
|---|---|---:|---:|
| [Chinman](https://doi.org/10.1007/s11414-013-9343-1) | VA intensive case management teams gained floating peer specialists |38.5%|42.7%|
| [Johnson](https://doi.org/10.1016/S0140-6736(18)31470-3) | Both arms got a workbook after crisis care. One was offered up to ten facilitated sessions |40.3%|—|
| [Salzer](https://pubmed.ncbi.nlm.nih.gov/27618460/) | Additional contact with a centre providing advocacy, information, referral and skills training |21.2%|20.6%|
| [Mahlke](https://qmro.qmul.ac.uk/xmlui/bitstream/handle/123456789/19639/Mahlke%20Effectiveness%20of%20one-to-one%20peer%20support%202016%20Accepted.pdf?sequence=1) | Six months of individual recovery support alongside psychiatric care |—|25.2%|
| [Yamaguchi](https://doi.org/10.1176/appi.ps.201600544) | Shared decision-making system including a computerised aid and peer support |—|11.5%|

[Python](peer_versions.py) uses manually coded Table 1 roles and reconstructs the weights from the printed inputs, preserving their [known limitations](PEER_SYNTHESIS.md). The totals of 593 and 519 overlap. Within Chinman, 43% of intervention veterans had zero recorded contacts. Investigators describe under-recording. Team changes can also reach people indirectly. Coding all assigned participants as recipients would be unjustified.

## Which staffing decision follows?

Let U be the usual-care mean, P the added peer programme mean and M the mean with the same programme delivered by a comparable non-peer worker. A decision to commission the whole service asks about P−U. Choosing a provider asks about P−M. The identity P−U = (P−M) + (M−U) needs no assumption that contact, trust and lived experience act independently. M must first be defined in a feasible way. If changing provider changes the relationship, that is part of this staffing contrast.

[Lean](PeerVersions.lean) proves that for U < P strictly below the scale ceiling, both signs of P−M remain possible even with M ≥ U. With unrestricted residuals, any number of package contrasts admits any common staffing term. Holding the original scales and weights fixed, a staffing contribution of +0.10 with other contributions averaging 0.1154 fits the recovery estimate exactly as well as −0.10 with 0.3154. These are constructed alternatives, not estimates of mechanisms. The same argument holds at every row, even with exact population means.

[Wrobleski et al.](https://pubmed.ncbi.nlm.nih.gov/25803949/) actually compared peer and mental-health workers on quality of life. The pilot reports no demonstrated superiority. Its endpoint and population differ, and it cannot establish equivalence. The abstract says 15 randomised while White lists 12/9. Denominator reconciliation remains open.

A useful comparison would follow the same service through referral, first contact, repeated encounters, worker changes and exit. Record who chose the worker, continuity, what could be disclosed privately, whether practical obstacles were resolved and whether goals were patient-defined. Preserve trajectories and both parties' accounts. Randomise a feasible staffing policy before contact, retain non-engagers in the assigned arm and separately investigate how relationships develop. Selecting only people who formed a strong bond would condition on a consequence of assignment.

[What did the ENRICH engagement threshold capture?](ENRICH_CONTACTS.md)

[Who controls a peer service? Two separate trials and a retention discrepancy](PEER_POWER.md)
