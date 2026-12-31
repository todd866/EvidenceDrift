# What can orbital fractures tell us about fighting and eye protection?

> **Working note · open for review.** AI-assisted reanalysis of published counts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Orbital%20injury%20comparison).

[What changes when the denominator is everyone with facial injury?](PAIRED.md)

Among patients with an orbital fracture, assaults were associated with more eye injury than falls in two hospital series. The difference shrank when the second study counted only severe injuries. **At least 32 of 35 Bronx assault patients with traumatic retinal changes had no recorded orbital roof fracture.** Using a broken roof to find evidence of damage to the eye would miss most of these cases.

The [contact simulation](RIM.md) gives a possible mechanism. In some approaches from above, projecting the upper orbital rim forward makes bone meet a rounded surface before the model eye. The roof extends behind that rim. Neither study measures brow projection, impact direction, eye position or what happens when the socket escapes fracture. Neither estimates the benefit of a prominent brow.

## How much does the endpoint matter?

| Series and finding | Assault | Fall | Difference in percentage points (95% interval) |
|---|---:|---:|---:|
| Bronx, retinal changes anywhere | 35/121 | 1/49 | 26.88 (15.54 to 35.68) |
| Bronx, central involvement | 16/121 | 0/49 | 13.22 (4.45 to 20.40) |
| Second series, any eye injury | 161/201 | 82/129 | 16.53 (6.65 to 26.43) |
| Second, moderate or severe | 62/201 | 30/129 | 7.59 (−2.39 to 16.89) |
| Second, severe | 24/201 | 12/129 | 2.64 (−4.67 to 9.15) |

[Bronx, Tables 1–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC11575742/) includes 204 of 219 reviewed cases with CT-confirmed orbital fracture and a documented dilated examination. Commotio retinae describes traumatic retinal changes. Their presence does not establish permanent visual loss. The reported odds ratio of 5.22 can be recovered by comparing assaults with **all other causes** (6/83 affected). The table above compares assaults specifically with falls.

Even adding all 15 excluded cases as affected falls leaves a 3.93 point gap. Splitting them between affected falls and unaffected assaults never produces a smaller gap. It would take 19 such additions to reverse the ordering. This exercise cannot address who reached the hospital or sustained a fracture in the first place.

[Second series, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6834889/) includes 512 of 592 patients after excluding 80 unable to cooperate. The mechanism rows sum to 71 severe cases, one more than the abstract reports. We use the table throughout. Severity covers several different diagnoses. All eight severe cases with a roof fracture could belong to the assault group, or none could. The two series use different endpoints and we do not pool them.

Intervals use Newcombe's independent Wilson score method. The [full output](orbital.txt) includes two-sided Fisher tests. These exploratory comparisons overlap and have no multiplicity correction. Neither procedure addresses selection or confounding.

## What survives the missing cross-tabulation?

Bronx Tables 2–4 give injury by cause and by wall separately. Assuming central and peripheral involvement cover all cases, 19 central plus 33 peripheral among 41 affected implies 11 with both. This leaves 8 central only, 22 peripheral only and 163 unaffected. Within each category of size N, if A were assaults and W had a particular wall fractured, their overlap runs from max(0, A + W − N) through min(A, W). Enumerating these integers gives the following ranges.

| Wall | Assaults with this fracture | Of those, with retinal changes |
|---|---:|---:|
| Medial | 18–94 | 18–23 |
| Lateral | 6–51 | 6–12 |
| Floor | 60–113 | 21–27 |
| Roof | 0–20 | 0–3 |

Each row stands alone. Table 1's counts by number of walls imply 308 wall entries, while the location counts sum to 309. The counting convention needs clarification before fitting a joint model. These are possible ranges under the stated margins. The number of ways to complete a table supplies no probability for any one completion.

Two conclusions need only the simpler counts of any retinal change.

* Only three of the 20 roof cases had retinal changes. Among patients without a roof fracture, the assault rate of retinal changes is at least 32/118 and the rate for all other causes together is at most 6/66. The gap is at least 18.03 percentage points. Both extremes occur together if all three affected roof cases were assaults and all 17 unaffected roof cases had other causes.
* Splitting by any single wall leaves an assault excess in at least one of the two strata. For example, the pooled rates with and without a medial fracture are 24/95 and 17/109. Both fall below 35/121. If assaults never exceeded the pooled rate within either stratum, their weighted average could never reach 35/121. The [Lean proof](Orbital.lean) checks all four splits and the roof bounds conditional on the counts.

## Consequences for reconstructing past fights

Assault can involve weapons or repeated blows. A fall may follow a confrontation. Both the mechanism and skull geometry could affect entry into a fracture series. Even an exact within-wall association could arise through selection. The published counts cannot rank fighting, accidents or other pressures as explanations for brow evolution.

For a coastal and inland comparison around 100,000 years ago, separate exposure to blows from the chance that a blow leaves a mark on bone. A community that suppressed routine fights could still experience raids. A projecting rim could spare the eye while leaving more visible skeletal damage. The next mechanical comparison should track eye deformation and bone strain together under matched contacts from above and straight ahead, then vary the mix of contacts independently of habitat.

## Reproduce from this directory

The [script](orbital.py) checks SHA-256 digests of two open article XML files fetched with curl and reads aggregate tables in memory.

```sh
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python orbital.py > orbital.tmp
diff -u orbital.txt orbital.tmp
lean +leanprover/lean4:v4.36.0 Orbital.lean
```
