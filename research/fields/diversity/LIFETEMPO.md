# Does diabetes at younger ages imply faster ageing?

> **Working reanalysis · open for review.** AI-assisted, including a separate Gemini arithmetic check. Published aggregates only. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new).

**The answer to “where does incidence rise faster with age?” changes with the scale.** Across three age bands, a remote Northern Territory cohort shows a larger absolute rise and a smaller proportional rise than an approximate national comparison. Neither measures how quickly an individual's body ages.

## What was measured

[Hare et al. (2022), Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC9125760/#F4) report new diabetes diagnoses in Aboriginal people in remote NT communities during July 2016 to June 2019. Across all ages 481 of 483 cases were type 2. I use the three bands with comparison ratios in the Discussion. Rates and differences are per 1,000 person-years.

| Age | NT figure | Reported multiple | Implied national rate | Difference |
|---|---:|---:|---:|---:|
| 20–29 | 7.5 | 26 | 0.29 | 7.21 |
| 30–39 | 15.1 | 12 | 1.26 | 13.84 |
| 40–49 | 15.6 | 5 | 3.12 | 12.48 |

Divide the figure label by the multiple to reconstruct the benchmark. The authors cite personal communication for the age comparison against 2014 national type 2 diabetes registry data. The national population includes people of multiple ancestries. Registration, diagnosis and calendar years differ. These estimates cannot serve as independent replication or as a genetic comparison.

From the youngest to oldest band, NT incidence rises by **8.10** versus about **2.83** nationally. Divide instead by each starting rate and the increases are **2.08×** versus **10.82×**. A high starting rate can produce both results. The relative gap narrows throughout while the absolute gap peaks in the middle band.

Allow ±0.05 on each NT rate and ±0.5 on each multiple as a sensitivity exercise. Even the smallest NT rise (8.00) exceeds the highest implied national endpoint (3.48 rounded). The smallest implied national fold change exceeds the largest NT fold change. Yet the precise claim that NT incidence more than doubles from the twenties to the thirties fails at 15.05 / 7.55. These are rounding checks only. Sampling error and ascertainment could matter much more.

## Where life history enters

An [ethnographic study of three remote communities](https://doi.org/10.1080/00664677.2015.1027657) proposed that uncertainty and social arrangements shaped early childbearing. A [study of Bangladeshi migrants](https://www.nature.com/articles/s41559-018-0567-6) linked childhood environment with male reproductive development. Both make developmental flexibility worth considering. Neither links reproductive timing to diabetes in this cohort. A [critique of the fast–slow framework](https://www.sciencedirect.com/science/article/pii/S1090513818302848) motivates measuring these traits separately.

One possibility is that reliable access to food and help with childcare changes the costs of having children earlier while also protecting long-term health. Another is that early adversity affects both reproductive timing and metabolic risk. These can coexist. Early diagnosis also removes susceptible people from later incidence denominators. Different birth cohorts face different conditions.

A useful comparison would follow growth, puberty, caregiving, reproduction and repeated measures of physical function in the same people across changing conditions, with community leadership. Ask whether timing changes together, whether function starts lower or declines faster, and whether diabetes surveillance differs. Inferring an inherited adaptation would additionally require evidence about transmission and reproductive success. A community label cannot supply those observations.

## Separate table check and replay

[Table 1](https://doi.org/10.1136/bmjopen-2021-059716) gives 1,216 below 7% HbA1c overall, but 375 + 641 = 1,016 regionally. The printed Top End cell gives 40%, whereas 641 / 2,095 is 30.6%. Holding the other counts fixed would imply 841. That is a possible reconciliation only. This row plays no role in the incidence calculations.

Run `sh replay_lifetempo.sh` here with curl, sha256sum, Python 3 and elan. The [script](replay_lifetempo.sh) pins the XML by hash. [Python](lifetempo.py) checks the caption, extracts ratios and table cells and reproduces the [report](lifetempo.txt). The three figure labels require manual verification against [PDF page 7](https://ris.cdu.edu.au/ws/portalfiles/portal/59143416/e059716.full.pdf#page=7). [Tests](test_lifetempo.py) check rounding and gaps. [Lean](LifeTempo.lean) checks fixed integer inequalities for the central comparisons and extreme bounds. It establishes no biological cause.

[How precise is the reported peak?](RATEWIDTH.md) checks the age 50–59 interval against the study-wide event count.
