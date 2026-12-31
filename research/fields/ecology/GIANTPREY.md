# Did people at Klasies River process giant buffalo as well as seals?

> **Working note · open for review.** AI-assisted comparison of specimen counts and mark categories. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Klasies%20large%20prey). The most useful check would be the specimen-level coding convention for repeated marks.

**The earliest phase has only four large ungulate fragments. Three were assigned to giant buffalo. If each fragment counted at most once in the cut category, at least one of those three bore a cut.** The same argument applies separately to percussion. Both marks could be on one fragment. The same phase contains five percussion entries and one cut entry on Cape fur seal remains.

The larger middle sample has a weaker link to particular species. Of 60 large ungulate remains, 44 were identified only to bovid size class V. They could accommodate all 13 cut and ten percussion entries. The remaining 16 consist of nine giant buffalo, six hippo and one rhino. Anywhere from zero to all 16 could carry marks.

This gives two plausible histories for a productive shore around the time of the Klasies occupations. People who collected marine food may also have travelled out to large carcasses. Alternatively, people with different ranges could have brought parts to the same shelter. Even use by different generations would suffice. These counts establish neither a kill nor the order of human and [carnivore access](KRMPREY.md). They cannot assign a physique, political system or role in extinction to the people involved.

## Reconstructing the comparison

I used [Table 11](https://link.springer.com/article/10.1007/s12520-026-02470-0/tables/11) and [supplementary Tables S1, S2, S8 and S13](https://static-content.springer.com/esm/art%3A10.1007%2Fs12520-026-02470-0/MediaObjects/12520_2026_2470_MOESM1_ESM.docx) of the [2026 Witness Baulk study](https://doi.org/10.1007/s12520-026-02470-0). The script checks 38 taxon rows against S8 in all three phases. The two tables describe the same material. The phases are in stratigraphic order. [Dating and recovery differences](KRMPREY.md) discourage reading them as a calendar of equal intervals.

“Large ungulate” here means size V bovids, rhino and hippo. This differs from the broader mammal IV–V grouping elsewhere in the paper. Eland and African buffalo are IV. The giant buffalo is *Syncerus antiquus*. The seal is the only marine mammal in the grouping. I could reproduce the S13 ungulate counts by including the ambiguous IV/V row with ordinary ungulates and omitting the indeterminate equid while retaining the two Equus rows. This is a reconstruction from matching totals. Individual assignments remain unverified.

[Figure 9](https://link.springer.com/article/10.1007/s12520-026-02470-0/figures/9) expresses summed entries relative to all specimens in the selected phase sample. By that measure, the large ungulate contribution rose from 4/151 to 23/484. **Within the large ungulate group, entries per specimen fell from 4/4 to 23/60.** Both statements hold even if entries count individual marks. The first reflects a major change in what was available for scoring. Large ungulates went from 2.65% to 12.40% of the selected sample.

## Could the same fragment be counted twice?

The [methods](https://link.springer.com/article/10.1007/s12520-026-02470-0) describe several types of cuts and percussion damage. S13 gives no cross-tabulation. If each column counts specimens positive for that class, the number with either mark ranges from the larger column count to the smaller of the column sum and the group size. The following ranges depend on that convention. If one specimen contributes multiple entries within a column, the distinct-fragment lower bounds and the giant buffalo inference need to be withdrawn.

| Phase and group | Group size | Cut / percussion | Distinct marked | Within group | As share of S13 sample |
|---|---:|---:|---:|---:|---:|
| MSA I large ungulates | 4 | 2 / 2 | 2–4 | 50–100% | 1.325–2.649% |
| SASL large ungulates | 60 | 13 / 10 | 13–23 | 21.67–38.33% | 2.686–4.752% |
| SASU large ungulates | 1 | 0 / 0 | 0 | 0% | 0% |
| MSA I seals | 19 | 1 / 5 | 5–6 | 26.32–31.58% | 3.311–3.974% |
| SASL seals | 25 | 2 / 3 | 3–5 | 12–20% | 0.620–1.033% |
| SASU seals | 16 | 1 / 2 | 2–3 | 12.50–18.75% | 1.227–1.840% |

The large ungulate comparison changes direction with the denominator for **every** possible overlap under this convention. The closest comparison is just 13/484 versus 4/151. Reducing the middle minimum by one would remove that guarantee. For seals the early minimum exceeds the middle maximum under either denominator. S13 records no cut or percussion entries on the 25 fish specimens across the sequence. Fish consumption need not leave either kind of damage.

## How much depends on the size boundary?

Reassign all IV/V fragments to the large group and allow their unknown mark status to vary within the ordinary group's totals. The early range becomes 40–100% and the middle range 15.48–55.95%. The within-group ordering can now reverse. Starting from the early minimum and middle maximum, moving 15 marked middle specimens across the boundary would suffice. Moving one unmarked early specimen too reduces the required middle count to two. These are possible reclassifications, with no estimate of their likelihood.

The ranges concern surviving fragments. A fragmented carcass can dominate a small sample. None of the percentages estimates calories, the probability of hunting a species or the frequency of trips inland.

## Replay

From this directory the [script](giantprey.py) checks hashes of the supplement and parsed journal table, using the [shared reader](krmprey.py). Only [aggregate results](giantprey.txt) are stored.

```sh
set -eu
python3 giantprey.py > /tmp/giantprey.out
diff -u giantprey.txt /tmp/giantprey.out
python3 -m unittest test_giantprey
lean +leanprover/lean4:v4.36.0 GiantPrey.lean
```

[Tests](test_giantprey.py) enumerate mark patterns through six specimens and check the two denominators and named subsets. [Lean](GiantPrey.lean) checks inclusion-exclusion bounds, the reversal, the early pigeonhole argument and the 15-fragment threshold given the inputs. Neither verifies the coding convention.
