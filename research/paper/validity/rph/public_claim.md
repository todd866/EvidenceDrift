# The counts survived. The trial's decision rule disappeared.

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Fpublic_claim.md). Please use public evidence only.

The [UK research summary](https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/evaluating-ida-on-day-5/) reports the same four outcome counts as the [randomised trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC11564097/). It describes rates as comparable and presents faster assessment as a potential efficiency gain “without compromising clinical outcomes”. The [published abstract](https://pubmed.ncbi.nlm.nih.gov/39122964/) explicitly says noninferiority was not established. The public results paragraph gives neither the margin nor the interval. Its descriptive comparison can be read literally. The stronger reassurance goes beyond the test.

## Same evidence, different decisions

The trial compared iDAScore with a defined manual selection procedure in women under 42 with at least two early-stage blastocysts on day five. Differences are AI minus manual, in percentage points.

| Outcome | AI | Manual | Published difference (95% CI) | Independent crude difference (Wald 95% CI) |
|---|---:|---:|---:|---:|
| Clinical pregnancy, primary | 248/533 | 257/533 | −1.7 (−7.7 to +4.3) | −1.69 (−7.68 to +4.31) |
| Live birth, secondary | 212/533 | 232/533 | −3.9 (−9.9 to +2.2) | −3.75 (−9.67 to +2.16) |

The prespecified five-point margin belongs to pregnancy. The lower limit missed the required boundary by 2.7 points. Both zero and a seven-point loss are compatible with the interval. The result does not establish inferiority either. The crude birth calculation is a separate estimator. Its small difference from the published estimate is not classified as a reporting error.

The ranking task took 21.3 versus 208.3 seconds on average, about 187 seconds saved. The methods describe a paired timing substudy across three laboratories. This measures an operational benefit to a laboratory. The trial did not convert saved seconds into patient willingness to accept a lower chance of pregnancy, a lower fee or a shorter treatment wait.

The [HRA process](https://www.hra.nhs.uk/planning-and-improving-research/policies-standards-legislation/research-transparency/informing-participants/) requests a plain-language summary from sponsors. The page lists Vitrolife A/S. Hosting does not establish regulatory endorsement. The individual writer, editorial process and chronology of the two texts are unknown. This is a comparison of two accounts of one trial, without evidence that one copied the other or that incentives caused the omission. The HRA gives ACTRN12620000197932 and the article links ANZCTR record 379161. Matching rests on intervention, design, countries, clinic count, outcomes and timing, without assuming the identifiers are interchangeable.

## Australian context

The [2019–20 Australian and New Zealand audit](https://pubmed.ncbi.nlm.nih.gov/33594674/) found add-ons on 31 of 40 websites. Time-lapse systems appeared on 33%. The [2019 Cochrane review](https://www.cochrane.org/evidence/CD011320_time-lapse-systems-embryo-incubation-and-embryo-assessment-couples-undergoing-vitro-fertilisation) found insufficient evidence for choosing between systems on clinical outcomes. In 2024 [TILT](https://pubmed.ncbi.nlm.nih.gov/39033010/) reported 175/520 versus 172/522 live births for time-lapse selection versus standard care, a difference of +0.7 points (97.5% CI −5.85 to +7.25). TILT tested a different comparison from the AI trial.

A purposive website check illustrates why the exact claim matters. These pages have no established link to the trial summary. They cannot tell us prevalence or what was displayed during the earlier audit.

| Page | What the claim concerns | What would test it |
|---|---|---|
| [IVFAustralia](https://www.ivf.com.au/success-rates/our-laboratories/embryoscope) | AI prediction of implantation | External prediction validation in the stated population |
| [FertilitySA](https://www.fertilitysa.com.au/service-pages/time-lapse-embryo-monitoring) | Possible implantation and pregnancy gains in selected patients | Prespecified population and comparative outcomes |
| [Queensland Fertility Group](https://www.qfg.com.au/ivf-technologies/our-laboratories/embryoscope) | Possible reproductive benefit and routine adoption without surcharge | Specify endpoint and comparator separately from uptake |
| [Fertility North](https://www.fertilitynorth.com.au/about-us/advanced-technology/embryoscope/) | Selection quality and success language without surcharge | Define success and measure it per patient |
| [Concept Fertility](https://www.conceptfertility.com.au/about-us/our-technology) | Inference from implantation and loss to live birth without surcharge | Direct live births per assigned patient over a fixed horizon |

The last three pages weaken a simple explanation based on selling a separate fee. No inference about margins, motives or actual purchasing follows.

[Source checks](public_claim.py) verify selected source phrases, counts and trial identity clues against live records. The site examples are manually read. [Lean](Noninferiority.lean) checks the interval logic only. The interpretation of the summary remains a human-readable judgment. This case was selected by searching for an explicit time comparison. It is unsuitable for estimating the frequency of overstatement.

[A paired UK report audit](hta.md) examines 31 additional records including successful comparisons.

[Australian add-on payments](costs.md) separates commercial exposure from evidence of benefit.
