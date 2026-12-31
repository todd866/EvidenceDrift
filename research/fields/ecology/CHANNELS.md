# Which families shared the channel?

[What kind of fight left a mark?](FUEGIAN.md)

> **Working reconstruction · open for review.** AI-assisted reanalysis of published ancient DNA summaries. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Patagonian%20channels). Historical names below follow the study's regional assignments. The calculations concern its samples and cannot establish anyone's identity or abilities.

**Two populations could both depend on sea canoes and have very different ties to the same neighbours.** In southern Patagonia the strongest clue comes from the households in between. The Haush of the Mitre Peninsula hunted marine and terrestrial prey. Historical accounts used by the genetic study distinguish their way of life from that of the canoe users along the Beagle Channel and in the western archipelagos.

Consider a family that can stay with relatives across a channel. Its members might learn to hunt from boats, take partners from the other shore or simply exchange food. Each choice changes what the next generation can do. A child can inherit the relationship without inheriting a boat. Several generations later a genetic connection may outlast the reason anyone first made the crossing.

That is an imagined history. The data let us distinguish some of its ingredients.

## The neighbour matters

[Nakatsuka and colleagues (2020)](https://www.nature.com/articles/s41467-020-17656-w) report two tests with the same pooled Haush target and the same Selk’nam reference. I extracted both from [Supplementary Data 3](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-020-17656-w/MediaObjects/41467_2020_17656_MOESM6_ESM.xlsx), sheet I.

| Other reference | Admixture f3 | Standard error | Z |
|---|---:|---:|---:|
| Yámana, Cape Horn mission sample | −0.010798 | 0.001642 | −6.575 |
| Kawéskar, western archipelago sample | 0.000191 | 0.002010 | 0.095 |

A strongly negative value supports ancestry from lineages related to the two references. The second pairing gives little information about mixture. It cannot rule out contacts with the western archipelago. The references differ in date and sampling history as well as place. The mission sample is younger than the target. It represents relatives of a possible source. The table supplies no covariance for testing the difference between the estimates.

Even within the western archipelago the connections differ. In sheet H, all five available rows labelled Selk’nam, Haush or Aónikenk comparing Punta Santa María with Yekchal favour the more southerly Punta Santa María (oriented Z from 4.216 to 7.690). Those rows share references. One regional label conceals considerable variation in who shared ancestry with whom.

## Did bringing boats and bringing ancestry happen together?

The [archaeological debate](https://www.sciencedirect.com/science/article/pii/S1040618213003650) includes a possible reorganisation after a volcanic eruption. The genetic paper places a maritime economy with canoe travel and harpoons by about 6,700 years ago. A later change in the western archipelagos involved declining use of green obsidian. Three early people give very different views of the connection between that history and the ancestry of later residents.

I compared the same 17 later sample rows in sheet B. Nine carry the two regional labels associated with high reliance on canoes (Yámana and Kawéskar). The other eight carry Selk’nam, Aónikenk or Haush labels. These include mixed economies. None of the labels establishes what a particular person did.

For each row, measure how much more genetic affinity it shows to the first early reference relative to the second. Compare each of the nine scores with each of the eight others.

| Early references in years before present | Comparisons where the canoe-associated row scores higher | Canoe-associated rows with Z above 3 toward first reference |
|---|---:|---:|
| Punta Santa Ana 6,600 vs La Arcillosa 2 at 5,800 | 6 of 72 | 0 of 9 |
| Ayayema 4,700 vs Punta Santa Ana 6,600 | 72 of 72 | 7 of 9 |
| Ayayema 4,700 vs La Arcillosa 2 at 5,800 | 72 of 72 | 3 of 9 |

The earliest comparison puts a marine diet against a largely terrestrial one. Its ranks lean in the opposite direction to a simple story of continuous maritime ancestry, but all 17 absolute Z scores are below 1.64. These scores alone cannot establish that the early people came from equivalent populations. A large incoming population genetically distinct from the sampled neighbours would be easier to detect than teachers arriving from a related community.

**The clearest separation occurs when both early people had marine diets.** Ayayema and Punta Santa Ana lived about 1,900 years apart. A familiar livelihood could persist while the families connecting distant shores changed. A later expansion along the channels fits the evidence. So could ancestry already present on a poorly sampled stretch of coast becoming more widespread. The interval is too broad to tie a specific voyage to a change in stone tools.

## How much weight can the clean split bear?

* The 72 comparisons reuse 17 rows, some pooled. Each Ayayema contrast still separates every pair after excluding mission and expedition labels (56 of 56). Moving the two mixed Haush rows into the canoe category breaks separation (61 of 66 and 64 of 66 respectively).
* Give each historical label one median score. Of ten ways to pick two labels from five, the canoe pair gives the largest separation for both Ayayema contrasts. The same two labels also identify particular regions. Ten possible splits do not supply a compelling probability argument, and geography makes random reassignment questionable.
* Sheet C compares later samples directly against a single early reference. All six available cross-category comparisons favour the canoe side for Ayayema, four with Z above 3. Only one of six favours that side for Punta Santa Ana. The comparisons share samples and cover selected locations. These are checks within one study.
* The original paper's partial Mantel analysis retains geography and language as predictors after adjustment. Canoe reliance, geography, historical language assignments and kinship travel together here. The ranking cannot identify which one caused the others.

## What this changes about a coast 100,000 years ago

I would give more weight to a chain of communities where joining one family opened a route to another. The route could spread a technique quickly. Marriage, migration and the eventual concentration of descendants along that route could follow centuries later. The order could reverse if newcomers learnt from residents. Either sequence could leave a strong association between ancestry and a way of life long after its origin.

That makes the [return of work to a harbour](HARBOUR.md), the [survival of ancestry across technological change](../diversity/OAKFLOW.md) and the [ability to refuse a landing owner's terms](WORLDS.md) parts of one historical question. Who could keep a relationship alive when a place became unusable? We have evidence here for differentiated ancestry and contact. We lack the terms of access, the direction of instruction and the political price of refusal. Patagonia supplies a comparison across millennia, with no direct evidence for Pleistocene African institutions or selection on facial shape.

## Reproduce

Run `sh replay_channels.sh` here with curl, uv and Lean via elan. The [replay](replay_channels.sh) checks a pinned workbook digest, compares [results](channels.txt), runs [tests](test_channels.py) and checks [Lean arithmetic](Channels.lean). The spreadsheet reader may warn about unsupported extensions. It reads cached cells without saving the workbook. Data credit to Nakatsuka et al., *Nature Communications* (2020), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include filtering, sign alignment, grouping and ranking. No genotypes were re-estimated.

[Python](channels.py) takes the negative of f4(Mbuti, later sample, first reference, second reference) in millionths and reverses the Z sign in B. For C it aligns the last pair so positive means greater affinity to the canoe side. The two Ayayema gaps between the lowest canoe score and highest other score are 1,840 and 447 millionths. Lean checks the conditional ordering if each score changes by at most 919 or 223 millionths respectively. Those are deterministic tolerances, not estimated sampling errors.
