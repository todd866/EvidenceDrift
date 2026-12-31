# Who could join a coastal community?

[Could two fishing communities exchange partners and keep eating differently?](BRITTANY.md)

> **Working reconstruction · open for review.** AI-assisted reanalysis of published burial counts. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Odake%20burials)

A bay could support generations of skilled divers even if few local children grew up diving. People might arrive already trained, acquire rights through marriage, teach relatives and eventually be buried among them. Equally, a few households might supply divers locally while trading with inland partners. Both histories could leave a shell mound with distant goods, varied diets and a single report of bone growth in an ear canal.

**At the Early Jomon site of Odake in Japan, the strongest clue is how different lives could end up in the same burial cluster.** The proposed sign that newcomers received a distinctive burial gives little independent leverage on how they joined.

## A mountain connection and a diver?

The [2022 study, Table 1 and “Social structure of Odake people”](https://www.jstage.jst.go.jp/article/ase/130/1/130_2202192/_html/-char/en) places both examples in phase III, group j. One combines a diet rich in C3 plant sources, unusual tooth wear and a reported G2 maternal lineage. The other has an ear exostosis. The study considers migration from the mountains and another coast respectively. Local diving is plausible too given the shell remains. We lack a count of assessable ears. Neither a maternal lineage nor a food source locates a childhood home. Sharing a burial phase allows a time gap between lives.

The study proposes that men joined their wives' communities and that large stones placed on bodies could mark outsiders. That connects economic skills to family politics in a way we can examine. The descent of rights through women would be a further proposition. A husband could live with his wife's family while boat access depended on a different set of relatives or on demonstrated skill.

## Does burial add an independent clue?

I counted the five examples discussed in that passage (28, 32, 41, 45, 64). They span tooth extraction, diet, water exposure and unusual burial orientation. These are exploratory interpretations. There is no uniform migrant screen.

* Of 65 table rows, 11 lack a sex assignment. Counting tentative assignments, 39 of 54 are male. Five random rows among the 54 would all be male about 18% of the time. This calculation ignores age and who could be examined.
* Eight stones are marked present. All eight accompany male labels, including three labelled juvenile. One additional uncertain stone accompanies a tentative female label. I count only definite records. A blank can include lost evidence.
* Two of the five examples have definite stones. One, 64, was discussed partly because of the exceptional burial. Remove it from the highlighted list to reduce circularity, retaining the row in the comparison pool.

| Examples highlighted | With stone | Expected among matched draws | Fraction with at least this many |
|---|---:|---:|---:|
| All five | 2 | 1 | 2/9 |
| Exclude orientation example | 1 | 2/3 | 5/9 |
| Also exclude marine diet example | 1 | 2/3 | 5/9 |

Draw without replacement within male-labelled rows of the same phase, burial subgroup and broad age class (juvenile versus adult, mature or old). In phase II subgroup 1, two of three juveniles are highlighted. In phase III subgroup 3, two of six adults are highlighted. Each pool contains one stone. The fifth example is the only eligible juvenile in its pool and has no stone. Hitting both stones thus has probability (2/3)(2/6). After the exclusion, hitting either has probability 1 − (2/3)(4/6). Even treating the tentative male adult as ineligible and removing that example too leaves 1 − (2/3)(4/5) = 7/15.

These fractions describe the reference draws. They give no probability of a marriage rule. Matching on cemetery divisions could hide a practice of burying newcomers together. Pooling all male rows gives 27% and 62% for the first two comparisons. Table 1 repeats identifier 4 across subgroups and includes an uncertain phase III entry. I count rows and take III? as III. Neither issue affects the two matched draws. The observations cannot resolve injury exposure or establish kinship.

## What might persist when a shoreline moves?

If fishing access travels through spouses, a displaced household might rejoin a partner settlement with its skills intact. If crews recruit directly, the same specialist might find work while losing access for dependants. If goods alone move, the trading network could survive even as a particular local skill disappears. Compare [childhood diet at Yoshigo](YOSHIGO.md), [boat recruitment](CREWS.md) and [reciprocal hosting](HOSTS.md). These are separate comparisons across places and periods.

For a much older drowned coast, the historical question is who could take whom along when a landing place failed. A productive coast could draw in people with markedly different childhoods. Their descendants might inherit access to boats, food and protection in different combinations. That makes even a real association between facial form and burial place hard to interpret. Where someone grew, worked, faced violence and was buried could be four different places. The useful next evidence would link childhood residence, close kin across burial clusters, adult exposure and injury in the same people, with preservation recorded for each trait.

## Replay

Run `sh replay_jomon.sh` here with Python 3.11 and Lean 4.36.0 via elan. The [aggregate table and enumeration](jomon.py) reproduce the [output](jomon.txt). The [tests](test_jomon.py) check totals and independent formulas. [Lean](Jomon.lean) checks the counting identity and fractions under the stated pool sizes. The [runner](replay_jomon.sh) does not fetch the article or verify the historical interpretation.
