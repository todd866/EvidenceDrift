# How much does one Bronze Age cemetery matter to a much older map?

> **Working reanalysis · open for review.** AI-assisted reconstruction of published group estimates. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Hub%20proxy).

[What changes when the basal reference moves?](HUBBASAL.md)

**Omitting the Kashkarchi group, two people buried in the Ferghana region about 3,050 years ago, reverses a narrow lead for the Iranian uplands over a coastal candidate near Hormuz.** The gap changes from +.002531 to −.000626 in correlation units. Both gaps are tiny. There is no independent reason here to exclude the group.

We are asking about the geography of a proposed population hub 70,000–45,000 years ago. A burial locates a person near the end of that history. It takes an assumption about continuity to locate their much earlier ancestors. [Vallini and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC10963722/) recognise this problem, including the possibility of movement after farming spread. We measure how much it matters for [two specific locations](GULFMARGIN.md) in our reconstruction.

![The difference between two correlations switches sign as the inclusion threshold changes](hubproxy.png)

## Who supplies the contrast?

[Six Central Asian groups](HUBPOWER.md) account for 69% of the squared difference between the two standardised distance predictions. Their 34 distinct individuals come from [Narasimhan and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC6822619/). That study finds substantial continuity from earlier Copper Age groups into the main Bronze Age oasis population alongside evidence of movement in both directions between southern Central Asia and the steppe. At Gonur, people with different ancestry profiles shared a burial locality. This provides regional context. We cannot assign the outlier histories to the four Gonur records used here.

| Workbook group | People | Estimated West Eurasian component | Upland lead after omitting group |
|---|---:|---:|---:|
| DashtiKozy | 3 | 79.8% | +.000845 |
| Dzharkutan | 8 | 76.1% | +.002553 |
| Geoksyur | 8 | 78.5% | +.002781 |
| Gonur | 4 | 88.1% | +.003808 |
| Kashkarchi | 2 | 77.1% | −.000626 |
| SappaliTepe | 9 | 81.4% | +.005061 |

Each group contributes one point irrespective of sample size. Removing SappaliTepe nearly doubles the upland advantage. The two effects pull in opposite directions. A single modern map coordinate can stand for a cemetery, an aggregate of genetic subgroups or a population with a long local history. Dzharkutan combines three source labels and SappaliTepe two. The labels alone cannot establish separate migrations.

## What survives a change of ancestry model?

I held each published Basal Eurasian share fixed. From the remaining allele sharing with Tianyuan I estimated the eastern fraction using the mean of four early West Eurasian reference values and the paper's choice of Han, Onge or their midpoint as eastern reference. I then removed the estimated eastern contribution to allele sharing with Kostenki14. **All 111 West Eurasian fractions and all 111 corrected scores (KB) agree with the workbook to within 10⁻¹⁰.** This checks the arithmetic conditional on the basal estimate and the reference model. It cannot validate the original genome calls or identify ancient populations with living reference groups.

- A cutoff of three in absolute Z for the Irula versus Han comparison reproduces the estimates. Changing it to 1.96, 2.5, 3.5, 4 or 5 preserves the upland lead at the 75% inclusion rule. Leaving out each western reference in turn also preserves it.
- Three of the six groups use the midpoint reference. Allowing each of those three independently to take either endpoint or the midpoint gives 27 scenarios. At 75%, all favour the uplands. At 80%, 21 favour Hormuz. In all 189 comparisons across seven cutoffs from 70% to 85%, Hormuz scores above the Levant reference. These counts describe the choices tested and carry no probability weights.
- The plot keeps the published estimates fixed and changes only the inclusion rule. The authors linked 75% to their validation. Lower cutoffs admit estimates with greater potential for error. Even moving upwards, the lead changes when Kashkarchi drops out just above 77.09% and changes back when SappaliTepe drops out just above 81.40%.

The stronger geographical conclusion concerns a wider region. Within it, seasonal movement between elevations, a coastal trading centre and an inland population supplying most later migrants could all coexist. Closer evidence would pair dated coastal and inland occupations with evidence of movement between them. The later genetic gradient alone gives little basis for deciding who taught whom.

## Reproduce

Run `sh replay_hubproxy.sh` with uv, curl and Lean via elan. The [reader](oahub.py) verifies the [workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10963722.1/41467_2024_46161_MOESM4_ESM.xlsx) and relief hashes. Tables 1–3, 10 and 11 supply membership, geography, allele sharing, Z scores and fitted fractions. Only aggregates are reported. We use [the earlier route assumptions](OOAHUB.md), a −80 m threshold, fivefold water cost, and strict greater-than inclusion. No baseline observation equals 75%. Both sites were chosen on these data. The comparison does not rerun the original global scan.

[Analysis](hubproxy.py) · [Results](hubproxy.txt) · [Tests](test_hubproxy.py) · [Lean](HubProxy.lean). Lean checks only the share arithmetic behind inclusion.
