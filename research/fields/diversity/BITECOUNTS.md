# Can a familiar dog still pose a serious risk?

> **Working reanalysis · open for review.** AI-assisted check of published aggregates. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new). The most useful additions would be the event definitions, population denominators and calculation behind Table 5.

**Typical behaviour, bite frequency and severity after a bite are three different outcomes.** A dog can be friendly in most encounters, yet cause severe injury in a rare encounter. An observed injury establishes a possible outcome. Estimating its frequency requires knowing who was exposed and how often.

## Two results about behaviour

[MacLean et al. (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6790757/) compared behavioural data from over 14,000 dogs across 101 breeds with breed-level genetic relatedness. The mean estimated among-breed heritability across 14 traits was 0.51. [Morrill et al. (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9675396/) report a mean breed effect of 0.089 by generalised eta squared across behaviour measures in their confirmed purebred analysis of 78 breeds. The former asks how relatedness tracks differences among breed averages. The latter concerns how much individual variation breed membership captures. Neither estimates the chance of a severe attack.

## What the injury reports establish

[Essig et al. (2019)](https://pubmed.ncbi.nlm.nih.gov/30579079/) combined a literature review with 240 facial injury cases from two centres. They reported both greater frequency and greater severity for pit bull and mixed-breed labels. That signal merits attention. The clinical series alone cannot count uneventful encounters.

[Lee et al. (2021), Tables 4–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8597704/) report 1,252 injuries among 967 paediatric patients. Table 5 attributes 75 bite events to pit bulls, estimates a 2.90% share of local dogs and prints a relative risk of 8.53 against the general dog population.

If those are the matched numerator and denominator, dividing the breed-specific rate by the overall rate cancels the county dog count. The result is (75 / 967) / 0.029 = **2.67**. The paper's own printed bite share gives 7.75 / 2.90 ≈ 2.67 too. This is a check of the table's arithmetic. Neither value should be used as a child's personal risk estimate.

- Holding 967 and 2.90% fixed, 8.53 would require about 239 events. Holding 75 and 967 fixed, it would require a dog share of about 0.91%.
- The unknown-breed row contains 593 events. Moving about 164 of those to the pit bull row could bridge the numerical gap with a fixed denominator. This is a sensitivity scenario only. There is no evidence here for that allocation.
- Table 5 counts sum to 973. Table 4's pit bull body-region counts sum to 104 and intervention counts to 94. The operating-room cell gives 26 and 34.6%, close to 26/75. Injuries, events and patients may have different denominators. They need reconciliation before comparing severity rates.

These checks cannot establish whether the published ratio reflects a separate calculation, a different population or a reporting error. They also leave the separate severe-injury estimate unresolved. Hospital referral, licensing, child contact, dog size, identification reliability and whether breed is recorded can all affect comparisons. A useful design would count exposed child–dog time in defined settings, ascertain bites beyond hospitals, report injury severity separately and validate breed labels independently.

For practical protection, [CDC guidance](https://www.cdc.gov/healthy-pets/about/dogs.html) recommends supervision even with a familiar dog. Prevention need not wait for a precise breed ranking.

## What transfers to human studies?

The distinction between predicting group means, individual outcomes and rare events applies across species. Modern dog breeds have histories of [intensive selective breeding](https://www.nature.com/articles/ncomms2814). [Human ancestry and self-identification](LABELMAP.md) reflect different mating, migration and classification histories. Dog findings supply no estimate of inherited behavioural differences between human racial categories. For either species, observing a group difference leaves its causal history open.

[Observation timing](LAGGEDPAIRS.md) gives an exact example of how a measurement design can discard a predictive relationship. It is an abstract model. Run `sh replay_laggedpairs.sh` here to check [the table extraction](bitecounts.py), [all rows](bitecounts.txt), tests and Lean rounding bound.
