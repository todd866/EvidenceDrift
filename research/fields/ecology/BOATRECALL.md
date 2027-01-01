# Did food travel both ways, or did people remember both directions together?

> **Working reanalysis · open for review.** AI-assisted sensitivity analysis of published totals. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Lamalera%20recall). One additional aggregate count could distinguish the examples below.

A household remembers a family that helped it through a bad fishing season. Naming that family as a donor may also bring to mind a gift sent back. If a smaller gift gets counted as a regular relationship, a survey can make exchange look more balanced. If both families forget an occasional return, the same survey can make it look less balanced.

**Two accounts of the same four survey totals imply that 90% or 61% of underlying food ties had a return.** Both reproduce the totals in expectation. They disagree about whether accepting a report from either side or requiring confirmation would make fewer mistakes. These are illustrative fits. Neither percentage estimates what actually happened.

## Two meanings of agreement

[Nolin's 2006 Lamalera survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014574/) asked 317 households separately about recurrent giving and receiving during the hunting season. Interviewers alternated question order. Within the village there were 2,312 giving reports and 1,982 receiving reports.

* **Confirmation** means A reports giving to B and B reports receiving from A. Both describe the same direction. There were 1,183 confirmed ties.
* **Reciprocity in the survey** means someone reported A giving to B and someone reported B giving to A. One household could supply both reports. Accepting either source gives 3,111 directed ties. Of these, 2,088 had a reverse tie.

The paper argues that a low false positive rate and substantial forgetting favour accepting either report. This helps recover missed ties. There are also 100,172 possible directions, most without a regular relationship. Even a small false positive rate can add hundreds of ties.

With equal costs per missing or spurious direction, the two rules differ only on 1,928 unconfirmed reports. If more than 964 are false, requiring confirmation makes fewer errors. This threshold needs no model. The observed margins alone do not say how many are false.

## How the same interviews could arise

Each household reports giving and receiving with separate sensitivities for real ties. In the examples below each prompt has the same chance of naming a tie that does not exist. Different households report independently given the real relationships. Within a household, the two answers about one partner sometimes use a shared memory cue. In that case a single uniform random draw is compared with both reporting probabilities. Otherwise each answer gets its own draw. The shared fraction is a model setting, not a correlation measured in the village.

| False reports per 1,000 absent directions per prompt | Shared fraction | Underlying directed ties | With reverse | Errors accepting either | Errors requiring both | Predicted pairs where both say they gave |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0% | 3,202 | 90.0% | 866 | 2,020 | 631 |
| 4 | 0% | 2,589 | 99.1% | 1,036 | 1,409 | 708 |
| 6 | 50% | 2,035 | 80.0% | 1,273 | 859 | 588 |
| 6 | 80% | 2,035 | 60.6% | 1,273 | 859 | 448 |

The last two rows isolate how the answers are linked. The number of underlying ties and the errors per rule stay fixed. The inferred share with a return changes by about 19 percentage points. At six false reports per thousand and independent answers, fitting the reverse count requires 113% of real ties to have a reverse. That case is impossible. The reverse count genuinely constrains the reconstruction.

**A useful missing count** is the number of unordered pairs in which each household named the other as a recipient. The first and last scenarios predict about 631 and 448 such pairs, respectively. A published cross-tabulation could check that contrast without identifying families. Sampling variability and other reporting models would still matter.

## What this changes for coastal history

The [boat-master comparison](BOATMUTUAL.md) bounds one-way relationships in the recorded network. A household that supplied many crews might also be easier to recall, or have too many partners to name them all. The model here assumes homogeneous reporting and cannot correct rank-specific differences. Neither the direction of food nor agreement on a report tells us whether labour, access to a boat or political support went back.

A reconstruction of an older coast faces a related problem. Several traces of the same relationship can survive together because they share a witness or a deposit. The useful question is which observations could have survived independently. No survey error rate here is a preservation estimate for ancient sites.

[Adding household variation and the boat-master surplus](BOATBALANCE.md) excludes the 99.1% example when the model must reproduce those summaries in expectation.

## Calculation and replay

Let N count possible directions, A and B the giving and receiving totals, C their overlap, and x and y the two false positive probabilities. Conditional independence between households gives an expected true count

`T = (A − Nx)(B − Ny) / (C − yA − xB + Nxy)`.

Giving sensitivity is `x + (A − Nx)/T`, and similarly for receiving. For each possible real pair state, compute the probability that both directions are reported. Weight those probabilities by M mutual directions, 2(T − M) directions belonging to one-way pairs and N − 2T + M directions in empty pairs. Equating the sum to 2,088 determines M. The final column above divides the corresponding directed prediction for two giving reports by two.

[Code](boatrecall.py) also varies x and y separately from 0 to .0099 in .0001 increments at four shared fractions. It keeps sensitivities of at least .55 as a sensitivity exercise motivated by the paper's discussion of omissions. [Grid counts](boatrecall.txt) depend on spacing and carry no probability weights. This is a separate model from the unpublished error calculation mentioned in the paper. It fits four totals, leaving degree distributions, kinship and interview order unchecked.

Run `sh replay_boatrecall.sh` here with Python 3 and Lean 4.36.0. [Replay](replay_boatrecall.sh) uses manually transcribed totals. [Tests](test_boatrecall.py) enumerate all 16 report patterns for each real pair state with exact fractions for selected fits. [Lean](BoatRecall.lean) checks only the equal-cost decision threshold.
