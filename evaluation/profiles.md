# Which patients disappear from a subgroup table?

Take the [International Stroke Trial](https://hehta.github.io/RESIDE/reference/IST.html). Keep treatment allocation, all 19,435 participants' baseline profiles, the total deaths in each arm and every death count broken down by **any four of five** baseline characteristics. Ask which arm had a lower recorded death proportion for each of the 32 full profiles.

**Thirty of 32 answers can reverse together.** Two alternative sets of event counts give exactly the same summaries. For 30 profiles, the arm with the lower proportion in one has the higher proportion in the other.

This experiment removes information from a public dataset on purpose. It measures what a reader could recover from those summaries. It makes no claim that the investigators reported those particular tables or drew a wrong conclusion. The original overall result is identical in every reconstruction.

## What changed when we put the records back together?

We fixed three binary characteristics per dataset, eight profiles each. We gave the reader the exact number of records in every profile of each arm, even when we removed the corresponding event counts. We compared crude event proportions in profiles with at least ten records per arm. A reversal requires strictly positive and strictly negative differences to be possible.

| Dataset | Profiles | Either sign with all one-way tables | Either sign with every two-way table | Observed sign opposite to overall |
|---|---:|---:|---:|---:|
| Colon cancer | 7 | 7 | 5 | 0 |
| Primary biliary cholangitis | 7 | 7 | 6 | 3 |
| Veterans' lung cancer | 1 | 0 | 0 | 0 |
| Chronic granulomatous disease | 2 | 2 | 0 | 0 |
| Ursodeoxycholic acid | 4 | 4 | 0 | 1 |
| Breast cancer | 8 | 8 | 7 | 2 |
| Diabetic retinopathy | 6 | 6 | 0 | 0 |
| Stroke, early death | 8 | 8 | 8 | 4 |
| **Profiles counted once** | **43** | **42** | **26** | **10** |

The last column answers a different question. Of 43 observed differences, 32 had the overall sign, ten went the other way and one was zero. Sampling variation alone can produce such disagreements. These counts do not identify ten genuine treatment interactions.

With arm totals alone all 43 profiles could go either way. The median width of the compatible difference in percentage points fell from 200 with totals to 142.47 with single characteristics and 28.70 with pairs. After pairs, 16 differences had a definite strict direction and one was fixed at zero. Eleven of the 43 values were pinned down exactly. Restoring the joint event counts fixes all **sample** differences. Uncertainty about populations remains.

**Where the summaries succeeded matters.** In the eye data, juvenile diabetes is defined using age at diagnosis. Crossing it with age at diagnosis of at least 30 creates an empty combination. An empty cell can mathematically fix the missing interaction, even for large neighbouring groups. In the lung data, 128 of 137 records have the event. Very few non-events can be moved. In contrast, all eight stroke profiles have at least 430 records in each arm. All eight still permit either sign.

The eight datasets form a purposive panel. Four have at least one ambiguous profile after pairwise disclosure. Giving each profile equal weight favours datasets with more populated cells. At minimum sizes of 1, 10 and 25 per arm, respectively, the counts permitting both signs after pairs were 29/58, 26/43 and 14/20. The populations behind those fractions change. Separately, across all three two-characteristic collapses per dataset, 63/84 supported profiles could reverse given their two one-way tables. Those collapses reuse the same participants.

## Why a better predictor cannot always recover the answer

Within one arm, take a count table indexed by three bits. Add one event to each profile with an even number of ones and subtract one from each odd profile. Every pairwise table stays fixed because each sum contains one plus and one minus. For a given arm any two compatible tables differ by an integer multiple of that pattern. Zero events or a full cell can block one direction. An empty cell blocks both.

Take the largest allowed positive shift in one arm and the largest negative shift in the other, then exchange extremes. The same two tables attain both endpoints for **every** profile, alternating which endpoint comes first. The [constructor](profile_corners.py) checks cell capacities and recomputes every retained pairwise margin.

A reader who must choose a sign for each profile from these summaries receives identical inputs in both constructions. On the 26 disagreements the reader must make at least **13 mistakes in one of the two constructions**. This is a worst-case bound for compulsory binary answers. Abstention is available in practice. We make no assumption that either construction is likely.

The extreme tables can move a lot of events. In a follow-up we capped each arm's absolute change in recorded event proportion **in every profile**, including the small ones. At caps of 1, 2, 5 and 10 percentage points, 4, 7, 8 and 12 of the 43 differences could still reverse between two allowed completions. All seven at the two-point cap came from stroke. A single rare cell can forbid even a one-event shift in a small trial.

[Stroke in five dimensions](stroke_profiles.md) · [Datasets, endpoints and checks](profile_sources.md) · [Exact bounds](profile_loss.py)

Lean checks the alternating pattern in [`parity`](../lean/Profile.lean#L10), sufficiency of one cell in [`complete`](../lean/Profile.lean#L17), endpoint monotonicity in [`corners`](../lean/Profile.lean#L26) and the prediction bound in [`unavoidable`](../lean/Profile.lean#L44) and [`thirteen`](../lean/Profile.lean#L55). The observed count of 26 is an empirical input.
