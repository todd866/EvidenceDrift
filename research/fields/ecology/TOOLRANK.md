# Who can ask for a tool, and who supplies it?

> **Working reanalysis · open for review.** AI-assisted reconstruction of published chimpanzee experiment summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Chimpanzee%20request%20counts). Trial-level request codes would resolve a denominator discrepancy.

A chimpanzee can see juice in its own booth and still need a partner to get it. In [Yamamoto, Humle and Tanaka, experiment 1](https://doi.org/10.1371/journal.pone.0007416), one animal needed a straw and the other a stick. In 24 trials per pair each held the other's tool. A request could be as simple as putting an arm through the partition.

**One animal supplied all 32 active handovers following a request among the unrelated adults.** She was the lowest ranking of three females, each tested with both others. A rank difference that survives dropping any one pair reverses when we drop the animal shared by the two most asymmetric pairs. This matters for reconstructing how a group works from a few visible exchanges.

## Follow the tool back to its holder

I label the three adults A, B and C in descending rank. Table 1 groups animals by who gave the tool. Here the columns count what the recipient obtained, including taking a tool without resistance.

| Pair | Higher obtained | Lower obtained | Active responses received by higher / lower |
|---|---:|---:|---:|
| A and B | 0 | 3 | 0 / 0 |
| A and C | 20 | 6 | 18 / 0 |
| B and C | 16 | 3 | 14 / 0 |

Higher-ranking recipients obtained 36 tools and lower-ranking recipients obtained 12. Dropping each row in turn leaves differences of +27, +10 and +11. Removing C and both her partnerships leaves **−3**. The remaining pair gives very little evidence about a general reversal. It shows how two apparent examples of the same social rule can depend on one participant.

B changed positions. She obtained three tools from A without an active response to a request and sixteen from C, fourteen through a response. Both her relative rank and her partner changed. A particularly responsive supplier, deference, the cost of refusing and relationships specific to each pair all fit parts of this pattern. The experiment cannot separate them. The 95 other active responses in Table 1 occurred in mother–offspring pairs, in both directions.

## How often did they ask?

The reported request means and sample standard deviations across three pairs permit a reconstruction. Each role has 72 opportunities. I enumerated all triples of counts from 0 to 24 that round to the published summaries, allowing every assignment to pairs with enough requests to accommodate each active response.

| Recipient | Reported mean ± SD (%) | Implied request trials, sorted | Active responses |
|---|---:|---|---:|
| Mother | 84.7 ± 15.8 | 16, 22, 23 | 41 |
| Offspring | 93.1 ± 8.7 | 20, 23, 24 | 54 |
| Higher adult | 63.9 ± 48.1 | 2, 22, 22 | 32 |
| Lower adult | 11.1 ± 12.7 | 0, 2, 6 | 0 |

Conditionally, the two 22s must be the requests directed to C because she responded 18 and 14 times. That leaves only two requests from A to B. The lower adults' counts admit all six orderings. A response here means an active handover coded as following a request. The paper's broader success measure includes other ways of obtaining a tool.

**The request counts disagree.** These roles sum to 182. Independently, the relationship means of 88.9% and 37.5% over 144 opportunities each imply 128 and 54, again 182. The pooled result near Figure 3 gives 176 with a request and 112 without. Rounding to one decimal place cannot close the six-trial gap under equal denominators. I leave the discrepancy unresolved. The [published correction](https://pmc.ncbi.nlm.nih.gov/articles/PMC2775966/) addresses Table 2 for experiment 2. This analysis uses Table 1 only.

## From a request to a political economy

The animal holding the tool had little immediate use for it. Even so, access varied with who asked and who held the tool. Competition over something the holder also wants could change all three. Compare the [bonobos with nuts and stones](NUTCLAIMS.md) and [chimpanzees hearing food calls](GRUNTCHOICE.md). Attention, permission to take, active provision and consumption are separate observations.

For a coastal camp, imagine several households obtaining crossings through one boat owner. A dense record of successful requests could reflect a widely enforced obligation or a single dependable household. To reconstruct that history, count how many people could independently grant access, who could refuse, and what happened when a supplier was away. A missing supplier can erase several relationships from the record together. This analogy gives no date or place of origin for communication.

[The fixed-role follow-up](TOOLFIXED.md) asks how long responses persisted when the recipient could not immediately return a tool.

## Reproduce

Run `sh replay_toolrank.sh` here with Python 3.11+, curl and Lean 4.36.0. The [script](replay_toolrank.sh) fetches the [publisher XML](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0007416&type=manuscript). [Code](toolrank.py) verifies the file hash, extracts Table 1 and uses manually transcribed request summaries from Results. [Output](toolrank.txt) lists compatible assignments in table order. [Tests](test_toolrank.py) independently enumerate ordered triples and check relationship means. [Lean](ToolRank.lean) checks only the deletion arithmetic and count gap given the inputs.
