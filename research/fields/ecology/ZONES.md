# What would we miss at the cave entrance?

> **Working reconstruction · open for review.** AI-assisted measurements of a published graph. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Contrebandiers%20sectors). The most useful check would be the eligible bone counts by layer and mark type.

Imagine excavating the mouth of Contrebandiers Cave on Morocco’s Atlantic coast. You would find [tools suited to working hides](HIDES.md). You might expect more evidence for scavenging in the dark recesses. What you would miss is **the strongest concentration of cut marks in the Aterian deposits**. Even the lowest cut-mark percentage at the back exceeds the highest at the front. Human processing extended well into this shelter.

That changes how I picture the coast around 100,000 years ago. A place that looks like a stopping point from the entrance could have supported substantial work further inside. Families might have returned to familiar work areas. People might also have brought different carcass parts inside on different visits. The excavated layers need not represent a single community or even the same millennium.

## Where were people cutting and breaking bones?

I read all 16 rows of [Figure S7, PDF page 12](https://pmc-oa-opendata.s3.amazonaws.com/PMC8478944.1/mmc1.pdf#page=12). Here are the six rows grouped as Aterian in that figure. Each percentage describes a separate kind of mark. One bone can have several. Values are approximate.

| Area | Layer | Listed specimens | Cuts | Percussion | Teeth |
|---|---|---:|---:|---:|---:|
| Front | IV-2 | 1,492 | 13% | 6% | 4% |
| Front | IV-2B | 29 | 20% | 8% | 8% |
| Centre | 4 | 1,188 | 11% | 5% | 4% |
| Rear | V-1A | 440 | 37% | 21% | 4% |
| Rear | V-1B | 558 | 35% | 20% | 9% |
| Rear | V-2 | 890 | 22% | 12% | 8% |

[The excavation and dating sections](https://pmc.ncbi.nlm.nih.gov/articles/PMC8478944/) locate sectors IV and V at opposite ends of the cave. The combined estimate for IV-2 and nearby equivalents is 95.9 ± 4.1 thousand years. Single luminescence estimates for V-1B and V-2 are 113 ± 7 and 107 ± 9 thousand years. The dates for V-1A depend strongly on the uptake model. A change over time could resemble a division of space. The sector comparison also combines different opportunities for preservation and excavation.

**Cut and percussion frequencies both increase towards the rear relative to the front.** Any positive weighting within those sectors preserves each comparison. On a 642-pixel scale the smallest rear cut bar measures 144 pixels and the largest front one 129. Even moving both edges five pixels against the result leaves a gap. The tooth-mark bars overlap. Within the rear, V-1A and V-1B have very similar cut and percussion rates while the tooth frequency more than doubles. A single measure of how much control people exercised would obscure that difference.

## What if only some bones could be scored?

The caption gives 6,603 large-mammal bones. The 16 labels for number of identified specimens sum to 7,657. Removing the two later Iberomaurusian rows gives 6,477. The methods describe 11,702 macrofaunal fragments overall. These numbers could refer to different stages of selection. I cannot recover the eligibility rule from the figure. The [earlier comparison](DENS.md) used the caption and made its count check conditional on the labels.

I tried one possible reconciliation. Allow every layer a positive number of eligible bones up to its label. Require the total to equal 6,603 and each of the three mark counts to be an integer using that layer's common denominator. I measured median coloured edges over three scan lines per bar. With two pixels of tolerance, layer 5D alone prevents a solution. Three pixels allow 17 eligible bones there, although the label is 20. The tolerances are sensitivity choices, with no claim of statistical coverage.

I allowed five pixels either way, about 0.78 percentage points. The resulting pooled ranges below cover all compatible allocations, rounded outwards. Each endpoint can use different weights.

| Area | Cuts | Percussion | Teeth |
|---|---:|---:|---:|
| Front | 12.5–14.4% | 5.4–7.1% | 2.8–4.6% |
| Centre | 9.8–11.4% | 4.6–6.3% | 3.1–4.7% |
| Rear | 22.5–36.7% | 11.8–21.0% | 4.9–9.2% |

The rear still leads on tooth marks in this model. Drop the caption constraint and the largest feasible total allowing the front to catch up is **6,421**. One hypothetical allocation gives 67 tooth-marked bones among 1,517 at the front and 29 among 662 at the rear. None of those counts is an observed tally. Different denominators by mark type or different definitions of a specimen could invalidate this model altogether.

## What kind of social world could leave this pattern?

People who could count on help securing a shelter might work deep inside while others kept watch or gathered food. Scavengers could enter after they left. The same pattern could arise from unrelated visits, differences in the parts carried inside, or better survival of marked surfaces at the back. A high percentage can come from intensive processing of very few animals. It cannot tell us the size of the party.

I would give more weight to repeated human use across the cave and less to a simple division between a human entrance and a carnivore den. For the [surrounding coast](RANGES.md), this makes excavation coverage a second concern alongside the loss of submerged camps. Even a surviving site can give a selective view of what people did. Comparing the same skeletal elements and surface condition in dated deposits across sectors would help distinguish changes in work from changes in what survives.

Run `sh research/fields/ecology/replay_zones.sh` with curl, sha256sum, uv and Lean 4.36.0. [Replay](replay_zones.sh) checks the source hash. [Code](zones.py) combines feasible layer counts by dynamic programming and checks that every pooled denominator can be completed in the other layers. [Output](zones.txt) includes both tolerances and the failed tighter fit. [Tests](test_zones.py) compare with direct enumeration on small examples. [Lean](Zones.lean) checks the conditional cut ordering and the reversal arithmetic.
