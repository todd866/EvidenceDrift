# Which disputes involved physical contact?

> **Working reanalysis · open for review.** AI-assisted analysis of 22 zoo groups from [Bryon and colleagues (2026)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12978231/). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Pan%20contact). The comparisons below describe recorded acts. The study's statistical models address rates and group structure separately.

[Individual sensitivity check](PANWEIGHT.md) — Removing one of the 28 bonobos in the older paired sample changes the sign of the common-mix result. Equal weights reduce the gap to 0.84 percentage points.

Imagine one animal frequently threatening a partner who usually backs away. A second partner resists. If most threats go to the first partner and most counterattacks come from the second, a comparison of the two directions mixes who was involved with what happened between them.

**Among 21 female–male bonobo pairs over age 12 with aggression recorded both ways, the female-to-male direction had a 15.35 percentage point lower share of acts involving contact. Giving both directions the same mix of pairs reversed that comparison to 5.49 points higher.** The result changes again when younger animals are included. These records link actions to partners. They do not tell us who started a dispute.

## First count all mixed-sex pairs

The [archived dyad file](https://doi.org/10.34894/C7VBHL) reproduces the published 3,243 directed acts including 1,193 contacts across both sexes and the 2,127 acts including 833 contacts when both individuals were over 12. The table restricts those totals to mixed-sex pairs. A cell gives contacts divided by all directed acts in that direction.

| Sample | Female toward male | Male toward female | Female share of mixed-sex contacts |
|---|---:|---:|---:|
| Bonobos, main file | 172 / 623 | 134 / 294 | 56.2% |
| Chimpanzees, main file | 67 / 177 | 333 / 863 | 16.8% |
| Bonobos, both over 12 | 48 / 221 | 55 / 144 | 46.6% |
| Chimpanzees, both over 12 | 61 / 161 | 296 / 707 | 17.1% |

In the older bonobo sample, one group supplied 62 of 103 contacts, 19 directed by females and 43 by males. The other groups together gave 29 and 12. Omitting one group at a time puts the female share between 41.8% and 70.7%. Among older chimpanzees that range is 12.8% to 23.6%. The omission ranges describe influence. They carry no population confidence level.

Counts can include more than one aggressor or target in an incident. The paper includes hitting, biting and wrestling under contact. The remaining acts include threats and chases. These categories cannot establish that a recorded threat developed into physical contact. The main sample uses the archive as deposited. The paper specifies eligibility at the end of observation, and some file ages fall below seven. Filtering the main file at seven would change the published sample.

## Then compare the same partners

A contact fraction in each direction requires at least one recorded act each way. That leaves 21 of 85 older mixed-sex bonobo pairs. The female direction has 34 contacts in 156 acts and the male direction has 39 in 105. Ten pairs have a higher contact fraction in the female direction, four tie and seven have a higher fraction in the male direction.

For each pair let p and q be its two contact fractions, with female as actor first. Let u be its share of all acts by females in the restricted set and v its corresponding share of acts by males. The pooled difference sums (u × p − v × q) over pairs. For the common mix give the pair weight (u + v)/2 in both directions. The remainder is the contribution of differing pair frequencies. This weighting gives each direction equal influence on the mix. It gives more influence to frequently observed pairs.

| Pairs with acts both ways | Pairs | Pooled gap | Common mix | Different pair frequencies | Common mix omitting one group |
|---|---:|---:|---:|---:|---:|
| Bonobos, main | 38 | −16.03 | −9.43 | −6.61 | −13.02 to −6.98 |
| Chimpanzees, main | 56 | −13.24 | −8.59 | −4.65 | −14.77 to +0.78 |
| Bonobos, over 12 | 21 | −15.35 | +5.49 | −20.84 | +1.47 to +10.53 |
| Chimpanzees, over 12 | 47 | −15.84 | −11.17 | −4.68 | −18.42 to −2.42 |

Entries after pair counts are percentage points, female minus male. Selecting pairs that both acted can exclude strongly asymmetric relationships, including those in which one partner avoids challenging the other. The age comparison changes both partners and groups represented. It cannot track maturation. A positive common-mix result does not imply female dominance. Rank, kin, coalition partners, opportunities to withdraw and observation conditions can all affect these fractions.

## How this bears on the human question

[Wild focal follows of male apes](https://maudmouginot.github.io/files/mouginot_2024_aggression_pan.pdf#page=2) recorded 77 contacts among 521 aggressive interactions involving male bonobos and 99 among 654 involving male chimpanzees. Contact fractions were close, about 15% in each sample, while the pooled rates per thousand focal hours were about 38 and 14. These observations include aggression received and given. They cover different populations and protocols from the zoo data. The authors also describe frequent male coalitions in chimpanzees relative to bonobos. A partner's allies could matter even on days when no ally intervenes.

At a crowded human landing, someone allocating food might face frequent challenges from dependants who rarely press them and occasional confrontations with rivals backed by allies. A change in the mix of challengers could change the apparent danger of the position without changing how either relationship works. [Grooming and aggression can overlap](MACAQUEPAIRS.md), too. For a history of facial protection, the relevant exposure would depend on the number of encounters, their partners, physical contact, which contacts struck the face and the consequences of those strikes. Neither study identifies impacts to the brow or selection on facial shape.

## Replay

Run `sh replay_pancontact.sh` here with curl, uv and elan. An optional first argument accepts the absolute path to the [main archive](https://dataverse.nl/api/access/datafile/552841) from DataverseNL version 1.1. The [program](pancontact.py) verifies the digest, extracts only dyadic_complete.xlsx and matches reversed rows by group and animal labels, checking age, sex and observed time. It uses workbook headings because the column order differs from the README. [Full counts](pancontact.txt) · [tests](test_pancontact.py) · [Lean identity and count comparison](PanContact.lean) · [replay](replay_pancontact.sh). The identity uses scaled integers. The weights and data interpretation remain modelling choices.
