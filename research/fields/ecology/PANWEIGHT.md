# Does one animal change the picture of conflict?

> **Working reanalysis · open for review.** AI-assisted sensitivity analysis of [Bryon and colleagues' zoo observations](https://pmc.ncbi.nlm.nih.gov/articles/PMC12978231/). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Pan%20pair%20weights).

**One animal can change the sign of the [earlier bonobo comparison](PANCONTACT.md), even though removing any whole group left it positive.** Removing an animal takes away its relationships while leaving its group mates in the sample. Removing a whole group can also take away relationships that pull the estimate in the opposite direction.

This matters for reconstructing social life. A small number of repeated confrontations may dominate one participant's experience. Other members of the group might rarely see physical contact in their own disputes. Both experiences enter the same group average.

## Which relationships count most?

For each mixed-sex pair with aggression in both directions, calculate the fraction of the female's acts involving contact and subtract the corresponding fraction for the male. Positive values mean a higher contact fraction in the female direction. Contact includes hits, bites, slaps, kicks, trampling and wrestling. The [archive](https://doi.org/10.34894/C7VBHL) counts directed acts. One incident can contribute multiple acts. There is no sequence here linking an initial threat to a later blow.

| Sample | Pairs | Pool acts by direction | Same mix as earlier | Equal weight per pair | More weight on well-observed directions |
|---|---:|---:|---:|---:|---:|
| Bonobos, main | 38 | −16.03 | −9.43 | +0.14 | −7.17 |
| Chimpanzees, main | 56 | −13.24 | −8.59 | +1.11 | −10.82 |
| Bonobos, both over 12 | 21 | −15.35 | +5.49 | +0.84 | +9.69 |
| Chimpanzees, both over 12 | 47 | −15.84 | −11.17 | −2.86 | −13.95 |

All contrasts are percentage points. The first calculation pools contact counts and act counts separately in each direction. The other three average the pair differences with different weights.

* The earlier comparison weights a pair by the mean of its shares of all female and all male acts in this subset.
* Equal weighting describes a uniformly selected eligible pair. An animal in several eligible pairs still enters several times.
* For f female and m male acts, the last column uses weight fm/(f+m), normalised over pairs. With a fixed number of acts this is largest at balance. A pair with 20 acts in each direction carries more weight than one with 39 and one. Frequent acts may come from the same incident.

In the older bonobo sample only eight pairs have at least two acts each way. Requiring five leaves six. In those six even the pooled difference is positive (+5.98 points). Changing the threshold changes the relationships being described. Pairs where only one animal ever challenged the other are absent throughout.

## Remove one participant at a time

For each animal label, remove every pair involving that animal across all groups, then recompute the denominators and weights. The authors report two animals observed years apart in different groups. The analysis retains separate group records for each pair and uses the archive's repeated labels for deletion.

| Both over 12 | Animals in eligible pairs | Earlier weights | Equal weights | Balanced weights |
|---|---:|---:|---:|---:|
| Bonobos | 28 | −0.83 to +9.41 | −4.12 to +6.83 | +2.68 to +14.41 |
| Chimpanzees | 55 | −18.42 to +0.20 | −6.69 to +0.36 | −23.90 to +1.13 |

The bonobo result with earlier weights was positive in 27 of 28 omissions. Equal weighting gave 16 of 28. These are influence checks. A large influence could itself be evidence of an unusual relationship, and removing an animal from a living group could change how the survivors behave. Deleting its records does not simulate that change.

## How unusual is the allocation of contacts?

Hold each pair's number of acts in each direction and total contacts fixed. Allocate its contact labels uniformly among its acts. For a female with a contacts and her partner with b, the reference expectation for female contacts is f(a+b)/(f+m). The difference from a equals the pair contrast times fm/(f+m). The [program](panweight.py) counts allocations by combining exact integer frequencies across pairs.

In the older bonobo sample, 34 female contacts compare with 29.80 expected. An absolute departure at least this large occurs in 16.3% of allocations. In the older chimpanzee sample, 60 compare with 70.23 expected and the corresponding fraction is 1.17%. The reference assumes exchangeable acts within a pair and independent allocations across pairs. Shared animals, coalition events and repeated encounters can violate those assumptions. These exploratory comparisons do not constitute a test of the difference between species.

For the facial protection question, the distribution of contacts over an individual's lifetime matters. A pair average can hide concentrated exposure. Even a complete account of contact would still leave the location, force and consequences of an impact unknown.

## Reproduce

Run `sh replay_panweight.sh` here with curl, uv and elan. The [replay](replay_panweight.sh) uses the [same pinned archive and parser](pancontact.py) as the earlier analysis. [Results](panweight.txt) include thresholds and influence ranges. [Tests](test_panweight.py) check direct enumeration, reversal of directions and repeated labels. [Lean](PanWeight.lean) checks the numerator identity and weight bound after clearing denominators.
