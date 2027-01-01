# Who gets food beyond a primate's closest partners?

> **Working reanalysis · open for review.** AI-assisted comparison of published chimpanzee counts and three open Alaska networks. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sharing%20across%20relationships). A key linking numeric Alaska layers to resource names and the denominators of the Taï percentages would help.
[A separate hunting study](TAISHARE.md) asks what an observer could infer from a request that ends without a share.

[Follow-up preserving each participant’s roles](ROLECYCLES.md) shows how the choice of partners changes both the count of reverse links and the number of pairs eligible to have them.


A chimpanzee can favour a close partner whenever that partner is present and still share food with a wide circle. **At least 78 of 89 pairs recorded sharing in the Taï partner analysis fell outside the study's mutual grooming preference category.** A close bond may help explain who gets a share on a particular occasion. Most of the distinct relationships through which food moved still need an account.

Think of a third animal watching a transfer. Does the possessor routinely tolerate approaches? Does this particular recipient have a claim? Did a persistent request work? Each possibility suggests a different decision about approaching tomorrow. The act can be informative even if the possessor never meant to address the observer. The data below do not show what a bystander learned.

## Grooming, pressure and timing

[Samuni and colleagues (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6191705/) used grooming histories through the preceding day. They identified preferred male and female grooming partners and required mutual preference for the bond indicator. In the food partner model, the bond coefficient was 1.076 with standard error 0.473. The separate coefficient for grooming received was 0.288 with standard error 0.178. The measures use different scales. Comparing their significance levels cannot establish that an enduring relationship displaces short-term exchange.

The model covers 120 bouts, 718 possible recipient observations and 186 distinct pairs. Of these pairs, 89 shared and 11 had a bond. Even placing all 11 in the sharing set leaves 78 others, or 87.6% of sharing pairs. This assumes the reported 11 counts distinct pairs ever classified as bonded in this sample. Grooming preferences can change. Others may be kin, frequent associates or partners in activities the indicator omits. A single pair can share many times, so the bound says little about the fraction of food distributed.

The paper also reports sharing with 62% of bond partners and 35% of other partners. If the 245 sharing events described in the methods each mark one positive row out of 718, the pooled rate is 34.1%, below either percentage even after rounding. Under that same reading, requiring at least one row per reported pair, the two percentages would require at least 252 positive rows. The descriptive figures could average across bouts or cover different observations. I could not retrieve the [event workbook](https://doi.org/10.6084/m9.figshare.7128524.v1) for a row-level check. This rules out one pooling rule and leaves the published regression untested.

A [captive chimpanzee experiment](https://www.sciencedirect.com/science/article/pii/0047248489900742) reported more food sharing after grooming received earlier that day and less after grooming in the opposite direction. Its nine adult animals and provisioned food trials differ from the wild study. [Male bonobos](https://www.bonobosworld.org/images/zotero/Surbeck_and_Hohmann_2015_short_term_exchange_bonobos.pdf) showed a relationship between grooming given and received over sessions even when consecutive bouts were uneven. Each design observes a different time window. Immediate turn-taking, tolerating a familiar neighbour and maintaining a partner across lean periods could coexist.

## How many returns become visible when the category changes?

For a human comparison I reanalysed the [Baggio et al. Alaska networks](https://github.com/manlius/Alaska/tree/6f3803f855c8d7565076e224c33c69a6fd812067). A layer combines a resource and a social activity. The [study and supplement](https://doi.org/10.1073/pnas.1604401113) describe sharing, joint harvesting and contributions including labour and supplies. Nodes include households, crews and organisations. The archive supplies numeric layer identifiers. I could establish changes of layer but could not identify a particular food-for-labour exchange.

| Network | Linked pairs | Both directions in some common layer | Both directions only across layers | One direction throughout |
|---|---:|---:|---:|---:|
| Kaktovik | 759 | 72 | 68 | 619 |
| Venetie | 603 | 39 | 88 | 476 |
| Wainwright | 1,220 | 96 | 195 | 929 |

In Wainwright, 195 of 291 pairs connected in both directions would escape a search for a return in the same layer. The resource alone could have changed. No timing establishes which way came first. A shared activity might itself generate links in both directions. These are counts of recorded relationships, with no inference about debt, intention or equivalent value.

I dropped links connecting a node to itself across layers, ignored weights and counted each unordered pair once. The files contain 163, 205 and 217 distinct endpoints respectively, one fewer per file than the stated network sizes. Isolated nodes cannot change the linked-pair totals.

More layers also create more chances for a reversal. For pairs without a common two-way layer, keep the k occupied layers and give each an independent fair direction. The chance of observing both directions is 1 − 2^(1−k). That benchmark predicts about 180, 172 and 364 cross-layer pairs respectively, above all three observed counts. It ignores stable roles and differences in who can supply each resource. Finding hidden reverse links therefore gives little reason on its own to infer deliberate repayment.

## Back to the landing

[One-way food ties in Lamalera](BOATMUTUAL.md) leave a question about other forms of support. Alaska shows how often a direction can appear only after changing categories in other communities. The primate studies show why recording earlier grooming and longer partnerships separately matters. Their units differ too much to transfer a rate from one setting to another.

A useful history of a crowded landing would track who was present, who approached, who was tolerated, who helped before a catch and who joined the next trip. Someone who watched several distributions could learn both how a particular partner treated them and how that partner treated others. The evidence supports studying those possibilities well before assuming speech, formal accounts or enforceable debt.

## Replay

Run `sh replay_crossreturn.sh` here with Python 3.8+ and Lean 4.36.0 via elan. An optional first argument accepts the absolute path to the archive's Networks directory. The [script](crossreturn.py) checks file hashes and uses manually entered Taï totals. [Results](crossreturn.txt) · [tests](test_crossreturn.py) · [Lean bounds](CrossReturn.lean) · [replay](replay_crossreturn.sh). Lean checks the pair subtraction and pooling contradiction. The minimum of 252 comes from integer enumeration.
