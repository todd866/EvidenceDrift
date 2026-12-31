# What kind of fight left a mark?

[A larger face, but which part of the brow?](FRONTAL.md)

> **Working reconstruction · open for review.** AI-assisted reanalysis of published counts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Fuegian%20trauma). The mapping between two published counts and the cases is my reconstruction. No individual records are distributed.

A man can wrestle for standing among people he knows and carry a weapon when he expects an ambush. His neighbours might admire the first and fear the second. A broken forearm, an embedded projectile and a blow that leaves no permanent trace would tell three very different histories of the same social world.

**Northern Tierra del Fuego has more reported skeletal evidence of violence than the south in a regional review. All four northern cases I can match to its narrower count involve a projectile or an associated point.** The plausible fifth is a possible wrestling injury. None establishes a punch to the brow.

This makes the region a useful comparison for the idea that coastal cooperation reduced face-to-face fighting. The geographical contrast goes in the predicted direction. What drives it is mostly evidence for a different kind of encounter.

## A difference worth explaining

The [2020 review, pp. 44–49](https://www.chungara.cl/Vols/2020/52-1/52-01-04-FLENSBORG_Y_SUBY.pdf) draws a boundary at Lake Fagnano. It relates the north to mobile hunters travelling on foot and the south to maritime hunting. Those are coarse geographical assignments. They cannot establish who paddled, swam, hunted on foot or had relatives across a channel. The mainland forms a third region.

Table 3 reports four people with evidence of violence in the north. The results on page 49 give five. Both give zero in the south. I kept both versions and used people as the unit. The 28 injuries belong to 15 people.

| Comparison | North | South | Difference in percentage points | Two-sided Fisher p |
|---|---:|---:|---:|---:|
| Any recorded trauma | 6/33 | 2/52 | 14.34 | 0.051 |
| Violence, Table 3 | 4/33 | 0/52 | 12.12 | 0.020 |
| Violence, page 49 | 5/33 | 0/52 | 15.15 | 0.007 |
| Violence, adults only, narrower count | 4/23 | 0/39 | 17.39 | 0.016 |
| Violence, removing seven additions across the three regions, either count under the mapping below | 1/29 | 0/50 | 3.45 | 0.367 |

All reported injuries were in adults. Restricting the comparison to adults using Table 1 strengthens the contrast. The mainland has two violence reports among 41 people. Both describe blows to the skull vault attributed to blunt weapons. The evidence includes a woman as well as a man.

### What changes the numerator?

Table 2 describes northern cases with a projectile at the skull and a jaw fracture, projectile fragments in the pelvis, a skull injury with a projectile fragment, and cranial depressions with a point associated with the chest. Association is weaker evidence than an embedded fragment. The last case could include distinct actions with different weapons.

A further northern report describes bilateral forearm injuries. [The earlier case report](https://doi.org/10.1002/oa.1211) draws on historical descriptions of wrestling. The review allows violence or accident. Counting this case would reconcile four with five. I cannot verify the authors' coding decision. Even a confirmed wrestling injury would tell us little about the frequency of punches.

### What changes the sample?

The methods start with a [119-person demographic series](https://doi.org/10.1016/j.quaint.2017.04.035) and add seven. Every addition can be matched by source or site to a trauma report in Table 2.

* The mainland adds one from Palermo Aike.
* The north adds four from Bahía Santiago, a museum forearm report and two from a mission collection. These include three projectile cases and the ambiguous forearm case.
* The south adds two from Bahía Valentín and Shamakush. Both have injuries with no attribution to interpersonal violence.

Removing the additions from both numerator and denominator leaves eight people with any trauma among 119. In the north it removes three of four or four of five violence reports. The same one remains either way. This measures dependence on how the collection grew. It cannot establish that the earlier series was representative or that the added cases should be discarded. The adult sensitivity uses the review's age assignments throughout.

## What might remain invisible?

Suppose the two regions experienced the same violence but the odds of a violence report were twice as high in the north because of differences in recovery, preservation or documentation. Conditional on exactly four reports among the 85 people, the chance all four appear in the north rises from 2.0% at equal odds to 8.8%. With five reports it rises from 0.7% to 4.6%. These scenarios use independent observations and a common odds ratio. The factor of two is illustrative. The review gives no inventory of observable facial bones from which to estimate it.

The reverse possibility matters too. A real excess of armed encounters could produce the same pattern under equal reporting. The [later report from Caleta Lennox in the Fuegian archipelago](https://journals.upress.ufl.edu/bioarchaeology/article/view/1599) describes a potentially lethal sharp-force injury to the skull. It makes a general picture of peaceful southern waters harder to sustain. Adding one striking case to the older denominator would repeat the sampling problem.

## Where this leaves the coastal history

I would reconstruct households with several ways of earning standing, settling disputes and responding to outsiders. A skilled crew might suppress fights during a crossing, reward wrestling ashore and participate in armed raids. Control of a landing could make safe passage especially valuable and an ambush especially consequential. A maritime community could therefore have fewer public blows to the face and considerable lethal conflict, or the reverse.

In a separate [limb study, Tables 5–6](https://www.scielo.cl/scielo.php?pid=S0718-22442005000100003&script=sci_arttext), the Yámana series has higher mean shaft indices for the clavicle, humerus and radius in both sexes than the Selk’nam series. The samples are tiny and shorter bones can raise the indices. Heavy upper-body work among canoe users is one possible explanation. The [genetic comparisons](CHANNELS.md) show that particular neighbours mattered for ancestry. These series and the trauma compilation cannot be joined person by person. A heavier arm, a maritime diet and an injured skull in the same region need not belong to the same life.

For the [brow protection proposal](../face/ADVANCE.md), the missing history is the burden of repeated frontal impacts over generations, including injuries a projecting brow might have prevented. Counting all violence could badly misrepresent that exposure. The regional evidence leaves room for organised contests alongside weapons and gives little basis for deciding which social arrangements favoured brow retention.

## Reproduce

Run `sh replay_fuegian.sh` here with Python 3.10+ and Lean via elan. The [script](replay_fuegian.sh) checks [output](fuegian.txt), [tests](test_fuegian.py) and [Lean](Fuegian.lean). [Python inputs](fuegian.py) are hand transcriptions and reconstructions from the linked review. The replay verifies calculations from those inputs. It does not validate the historical diagnoses.

Fisher tests sum fixed-margin tables no more probable than the observed one under equal odds. In the reporting scenario the weight at i northern cases among k is C(33,i) C(52,k−i) rⁱ for north-to-south report odds ratio r. The model conditions on the number recorded. Lean checks the four-case equal-odds range, the common remainder under both codings and the equivalence of multiplying either of two illustrative odds factors by the same amount. None of those arithmetic results establishes how reporting actually varied.
