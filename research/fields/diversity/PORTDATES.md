# Did two Borneo maritime communities form 250 years apart?

> **Working analysis · open for review.** AI-assisted check of published model outputs. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Borneo%20admixture%20dates). Information on how the reported fits were selected would help resolve the dating question.

**The genetic evidence leaves room for a different social history.** Families from an existing maritime network could have joined local households in both places over overlapping periods. Alternatively, successive movements could have established one community before the other. The estimated dates describe ancestry mixing among forebears of people sampled today. Either community could have acquired a shared name, language or occupation at another time.

[Kusuma et al. (2017), Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC5567155/) propose a movement from Sulawesi to Kotabaru in southeastern Borneo about 925 years ago and to Derawan in northeastern Borneo about 675 years ago. Their historical account links an earlier dispersal to the influence of Srivijaya. I checked how much of that sequence is visible in the dates alone.

## Keep the settings together

[Supplementary Table S4, pages 47–48](https://pmc-oa-opendata.s3.amazonaws.com/PMC5567155.1/ejhg201788x2.pdf#page=47) gives GLOBETROTTER fits with other Bajo communities excluded or allowed as ancestry proxies, each under two settings labelled null0 and null1. The methods describe standardising against a null individual and checking results without that step. I retain the table labels. The authors favour exclusion and report poorer fits when other Bajo are allowed.

Here are the first dates in generations ago. A positive gap means the Kotabaru estimate is older. I multiply by the authors' 28 years per generation. Where a fit gives two dates, the first is the older. A dagger marks a scenario labelled uncertain.

| Other Bajo proxies | Setting | Derawan | Kotabaru | Gap in years | Gap from printed endpoints, generations |
|---|---|---:|---:|---:|---:|
| Excluded | null0 | 24.02 | 23.38† | −18 | −8 to 7 |
| Excluded | null1 | 30.77 | 33.29 | +71 | −6 to 11 |
| Allowed | null0 | 26.65† | 38.60 | +335 | 2 to 21 |
| Allowed | null1 | 32.47† | 13.80† | −523 | −29 to −11 |

The nearest entries to the reported 24 and 33 generations are Derawan null0 and Kotabaru null1 with other Bajo excluded. Combining those gives 9.27 generations, about 260 years. The printed ranges of 20–27 and 29–37 separate. **Neither matched setting in that panel separates the ranges.** Population-specific fit choices could be justified. The supplement leaves me unable to reproduce the selection from one shared setting. Of the matched pairs in that panel only null1 avoids an uncertain label for either community.

The endpoint calculation subtracts opposite ends of two printed ranges. It illustrates how much the order could vary inside those ranges. A confidence interval for the difference would require joint uncertainty information. The two open-panel rows are stress tests. Kotabaru also has a younger date of 6.2 generations under open null0. Reading every fitted date as the same migration would conflate different events.

## What survives a second method?

[Table S5, page 48](https://pmc-oa-opendata.s3.amazonaws.com/PMC5567155.1/ejhg201788x2.pdf#page=48) gives MALDER estimates using candidate sources informed by GLOBETROTTER. Six Derawan rows repeat 26.61 ± 5.76 generations. Two Kotabaru rows repeat 40.48 ± 4.56. Three further Kotabaru combinations failed because the authors report long-range correlations between markers. Repeated estimates on the same samples cannot count as independent replications.

The second method does favour earlier Kotabaru mixing. Its gap is 13.87 generations, about 388 years. With the printed standard errors and correlation ρ between date errors, the variance of the difference is 5.76² + 4.56² − 2ρ × 5.76 × 4.56. An illustrative normal interval using 1.96 standard errors includes zero at ρ = 0 and excludes zero at ρ = 0.5. Neither correlation is estimated here. This leaves real support for the proposed direction alongside substantial uncertainty about the spacing.

**The older Kendari signal in Sulawesi has stronger support.** Excluding other Bajo, both fits give two dates, around 63–66 and 6–7 generations ago. The older printed range lies at least 24 generations beyond both Borneo ranges under either matched setting. MALDER also gives an old and a young date, 78.64 and 6.12 generations. Allowing other Bajo yields uncertain single dates of 43 and 47 for Kendari. Even a secure early mixture could have occurred before the ancestors involved became maritime specialists.

## What kind of political history could produce this?

[Manguin's archaeological synthesis](https://academic.oup.com/edited-volume/42054/chapter/355848271) describes a Sumatran maritime centre drawing on river basins that supplied resins and gold. That economic geography gives a reason to consider changes in inland production, control of river mouths and demand for crews together. It supplies no direct date for a particular household leaving southeastern Borneo.

A ruler redirecting trade might move whole households. Rising demand along an existing route might instead recruit relatives over generations while people continued to marry locally. Both histories can leave [strong family links and distinctive local ancestry](BAJOLINKS.md). The useful distinction is when settlement, work and family movement changed relative to each other. Dated changes in harbour occupation and supply routes on both sides of the crossing would help distinguish them. For much older drowned coasts we may lose those observations entirely. Keep both histories available when interpreting a surviving genetic signal.

## Reproduction

Run `sh replay_portdates.sh` here using curl, uv and Lean 4.36.0. The [replay](replay_portdates.sh) checks a pinned supplement, runs the [extraction](portdates.py), compares [output](portdates.txt), runs [tests](test_portdates.py) and checks [Lean](PortDates.lean). The proofs cover matched differences, the Kendari bound and two squared comparisons under the stated error assumptions. They cannot validate the original fits. This is a review of published estimates without individual data or a refit.
