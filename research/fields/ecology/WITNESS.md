# Did chimpanzees ask for food from the stranger they saw give it away?

> **Working reanalysis · open for review.** AI-assisted reconstruction of [Subiaul et al., experiment 3](https://doi.org/10.1007/s10071-008-0151-6). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Witnessing%20food%20transfers). The first choice for each observer and session would resolve the ranges.

Four chimpanzees could watch two unfamiliar humans interact with other chimpanzees. One offered food, the other withheld it. The observers then had a chance to ask either human for food. Across eight pairs, they first gestured to the giving donor in **17 of 32 choices**. What happens when we count only sessions with evidence that the observer looked toward *both* people?

Three animals chose the giving donor less often over time, even under that restriction. The fourth moved in the opposite direction. Pooling them obscures both histories.

## What survives the missing session records?

The [paper](https://www2.gwu.edu/~newsctr/newscenter/research/subiaul/subiaulpaper.pdf) reports looking scores by donor and session in Table 2, but first choices by blocks of four sessions in Figure 4. Each observer saw a new pair each session. The first gesture precedes any direct reward from that pair. The animals had extensive prior experience with the task and were selected for sustained success with familiar donors.

I counted a look if the mean rating exceeded the minimum of one for that donor. A brief glance suffices. The experimenter could miss a look, and a glance could miss the transfer. I enumerated all 16,384 ways to place the first choices within those blocks. Each of seven blocks has four possibilities and the last has one. The ranges describe what fits those summaries, with no probabilities assigned.

| Observers in paper order | Sessions 1–4, all | Sessions 5–8, all | Early, both looks recorded | Late, both looks recorded |
|---|---:|---:|---:|---:|
| First three combined | 9/12 | 3/12 | 4–6/7 | 0–3/8 |
| Fourth | 1/4 | 4/4 | 1/4 | 3/3 |
| Together | 10/16 | 7/16 | 5–7/11 | 3–6/11 |

For the first three together, even the smallest possible decline after restricting to both donors is 4/7 minus 3/8, or **19.6 percentage points**. This grouping follows the paper's description of the outcomes. It cannot establish distinct types of learner. In sessions seven and eight the researchers sometimes used food to attract attention, and the donor pairs also changed. Time, donor identity and incentives are intertwined.

Across all observers, 8 to 13 of the 22 choices with looks toward both donors favoured the giver. The corresponding rate could be 53.6 points below or 19.1 points above the rate in the other ten sessions. Restricting to the first six sessions still allows either direction. A causal benefit of looking cannot be estimated here.

The third observer made three early choices of the giver but had no recorded look toward either person in sessions one and four. At least one successful choice therefore occurred without a recorded look. Chance, missed observations and other cues remain possible. Seeing only the person withholding food could also be enough to choose the other one.

## Implications for a history of exchange

At [Taï](TAISHARE.md), watching a request end without a share could reveal something about the requester’s previous work. Here the animal has a different decision, whom to ask for its own meal. A witness might track the giver, the claimant, or a particular relationship. A successful request alone tells us little about which history the witness remembered.

For a coastal crew, a revealing comparison would follow people who saw the same landing but different parts of the distribution. Does a witness later seek out the person dividing the catch, the recipient, or the two together? Record earlier dealings and the cost of staying to watch. Either can influence both attention and subsequent choice. The chimpanzee task offers a way to separate those questions without assuming that ancestral humans distributed food this way.

## Reproduce

Run `sh replay_witness.sh` here with curl, Python 3, uv and Lean 4.36.0 via elan. The [replay](replay_witness.sh) checks a pinned PDF, extracts the donor panels and uses manually transcribed Figure 4 totals. [Enumeration](witness.py) · [results](witness.txt) · [tests](test_witness.py) · [Lean proof](Witness.lean) of the minimum decline and the missing-look bound conditional on the counts.
