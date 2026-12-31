# Could people settle disputes at home and still raid their neighbours?

[Who could stop the fishing?](RUNS.md)

[Matching fishing rights, salmon and storage across two regions](FISHSTORE.md)

> **Working note · open for review.** AI-assisted historical analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Political%20authority). The units are historical survey records. They give no basis for judging individuals or present communities.

**Third-party mediation coexisted with local feuds and frequent raids.** In the Northwest Coast survey region, 29 records describe mediation or arbitration, ownership of fishing sites and no wider political role on five other measures defined below. All 26 with information on feuds include feuding between local kin groups. Fifteen of 27 with information on offensive raids report more than four per year.

A dispute over a landing place might go to an arbitrator while a death called for retaliation. The survey cannot connect particular incidents to particular settlements. It does show why a history of fishing communities needs separate accounts of who controlled access, who settled disputes and who could organise violence.

## Holding the political profile fixed

I selected the same combination in California. Ranges give possible positive counts out of the entire selected group, allowing each missing answer either value. These are bounds on the codes, with no allowance for reporting error.

| Survey region | Records | Local feuds possible or reported | Within-community duels | Frequent offensive raids |
|---|---:|---:|---:|---:|
| Northwest Coast | 29 | 26–29 | 10–24 | 15–17 |
| California | 8 | 8 | 1–5 | 0–3 |

The smallest northern excess for raids is 15/29 less 3/8, or **14.2 percentage points**. For duels either region could lead. Regional labels include inland fisheries. The comparison was exploratory, and neighbouring records can share language, sources and political histories. No estimate here measures an effect of mediation.

A serious weakness is that owners differed. Only two specific ownership codes occur on both sides. Restricting to those leaves six northern records and five California records. For code 8 the sole northern raid entry is missing and none of three California entries reports frequent raids. For code 10 one of five northern records reports frequent raids, one is missing and neither California record reports them. **One observed positive** carries the remaining difference. These small groups provide little basis for generalisation.

## Does political organisation follow a common sequence?

I also tried the simplest cumulative model. Suppose every community can be placed somewhere along one sequence of six functions. A community that has reached the fourth function would also have all three earlier functions. Even two functions pose a problem. Across the 172 records, 41 score positive for common defence and negative for political punishment, while ten have the reverse combination. Whichever comes first, at least ten records contradict it.

I tried all 720 orders. Each row may stop at any point, including before the first function. Missing entries are free. The first calculation minimises the number of records excluded to fit perfectly. The second keeps every record and minimises the number of observed answers changed, allowing a different order. Neither calculation says the original answers were mistakes.

| Records | Minimum excluded | Minimum answers changed | Minimum excluded counting mediation alongside punishment |
|---|---:|---:|---:|
| All 172 | 45 | 54 of 999 | 37 |
| Northwest Coast 34 | 1 | 1 of 204 | 0 |
| California 55 | 15 | 16 of 319 | 8 |
| Both regions 89 | 18 | 19 of 523 | 9 |
| Both, fishing-site ownership 60 | 6 | 6 of 356 | 1 |

The strongest result **in favour** of a common sequence comes from the fishing subset when mediation counts. A single order accommodates 59 of 60 records. Shared absences make that easier. In the full collection, excluding incomplete records still leaves 41 of 154 incompatible with the best strict order. This diagnostic leaves room for a noisy underlying scale and for regional sequences. A cross-section cannot tell us the order in which institutions arose.

## What this changes for the brow hypothesis

Even if [a projecting rim shields an eye in some impacts](../face/COMPLIANT.md), the relevant exposure is a blow near the orbit. A raid might involve projectiles. A duel might have rules that protect the face. Mediation might prevent many fights while leaving some highly visible. The same code could describe all three circumstances. The most useful historical comparison would separate targets and weapons in [injury evidence](../face/CALTRAUMA.md) and ask which kinds of disputes led to those injuries. The survey supplies possible combinations of institutions for modelling earlier coasts. It cannot date those combinations to 100,000 years ago.

## Coding and reproduction

J. G. Jorgensen (1980), *Western Indians*, W. H. Freeman, via [D-PLACE WNAI v3.2](https://doi.org/10.5281/zenodo.17602055), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). New aggregate calculations for noncommercial research. See the [codebook](https://github.com/D-PLACE/dplace-dataset-wnai/blob/934e2a499d1b5810aa9a3e4271c22d049e3909c9/cldf/codes.csv) and [earlier regional comparison](FEUDS.md). Cases 1–34 and 35–90 except 79 define the two regions.

* D, F and A use codes 2–3 on 338–340 for defence, food distribution in scarcity and access to subsistence resources. I follow the village or band labels for code 2. Some long descriptions give only an upper limit on organisation.
* L, T and P use codes 3–4 on 341–343 for civic labour allocation, alliances and punishment. The alternative includes 343 code 2 in P. The matched comparison requires exactly 343 code 2 and observed zeros on D, F, A, L and T.
* Ownership requires 271 codes 2–10, excluding ambiguous code 1 and mixed code 11. Duels use 352 above 1, local-inclusive feuds use 353 codes 2–4 and frequent offensive raids use 361 code 3.

[Python](councils.py) uses the hash-checked download in [feuds.py](feuds.py). [Output](councils.txt) lists northern then California counts for each shared form. [Tests](test_councils.py) compare the optimisation to explicit completions on small examples. [Lean](Councils.lean) checks the conditional pair bound and raid arithmetic. The counts come from Python.

```sh
python3 councils.py > councils.tmp
diff -u councils.txt councils.tmp
python3 -m unittest test_councils
lean +leanprover/lean4:v4.36.0 Councils.lean
```
