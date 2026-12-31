# Who uses force when other people settle a dispute?

> **Working note · open for review.** AI-assisted analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Dispute%20settlement%20and%20force).

[Simulation of the division of labour and selection](ROLES.md)

A fishing crew might entrust a quarrel over access to someone both parties respect. An authority could also enforce the settlement by force. Those histories could spare the disputants the same number of fights while exposing other people to very different risks. For the evolution of facial protection the question is who still gets hit, how, and how often over a lifetime.

## A contrast that changes with the outcome

I joined [Standard Cross-Cultural Sample records](https://github.com/D-PLACE/dplace-dataset-sccs/tree/6857ed61d7ed6cb91ac03622a5086b97e7df6ae5/cldf) by society. Of 186 records, 88 have a dominant mode of local dispute settlement (769). Within those 88, the focal year and subgroup labels agree across settlement, force, fishing and assault. These labels do not establish that the reports describe the same incidents or survey periods.

| Dominant mode | Frequent force by disputants | Individual assault rated at least moderate | Both outcomes positive among jointly rated |
|---|---:|---:|---:|
| Parties encouraged to settle it themselves | 19/31 | 13/24 | 8/24 |
| Informal resolution drawing in others | 10/27 | 16/20 | 9/20 |
| Authorities often intervene | 5/30 | 9/20 | 4/20 |

The first contrast between the outer rows is **44.6 percentage points**. Restricting to the same records with both measures gives 15/24 versus 5/20, a 37.5 point gap. The assault difference on those records is **9.2 points**. The informal group records the highest share for assault. Treating the three political arrangements as a ladder of increasing restraint would obscure this.

The [codebook, p. 117](https://growthecon.com/assets/Standard_Cross-Cultural_Sample-Codebook.pdf#page=117) explicitly excludes police and institutional force from 770. Questions 769 and 770 belong to the same coding project and their meanings overlap. [Individual assault, p. 321](https://growthecon.com/assets/Standard_Cross-Cultural_Sample-Codebook.pdf#page=321), comes from another coding project that may draw on the same ethnographies. It too lacks a count of facial blows. High force and high assault are classifications of societies. The numbers are neither incident rates nor estimates of an individual's risk.

## How much could missing ratings explain?

Assault codes 0 and 88 are unresolved or unknown. Code 5 corresponds to the original moderate category. Completing every missing assault observation at this threshold allows a difference from −21.4 to +34.5 points. Even the maximum, 20/31 minus 9/30, falls below 44.6 points. Across all eight possible ordered assault cuts the largest possible difference is 25/31 minus 11/30, or 44.0 points. [Lean](Disputes.lean) checks the integer inequalities. One changed resolved rating could erase that last margin. Counting force used at least sometimes instead of often also reduces the force difference to 36.9 points. The ordering depends on what the categories mean.

Removing one region at a time gives a force difference of 41.3 to 48.9 points in the full 88. On the 64 joint records the corresponding ranges are 33.1 to 41.4 for force and 1.2 to 18.3 for assault. Restricting to close agreement among assault coders (1671 codes 1–2) leaves 43 records and gaps of 56.7 and 3.3 points respectively.

A tougher comparison asks where both outer modes were actually observed within the same region and fishing category. With all five fishing codes distinguished, just **five pairs** remain on the joint panel. An equal weight per matched cell gives +40 points for force and −40 for assault. A single pair can change either estimate by up to 40 points if its ordering reverses. These estimates show how little comparable evidence is left. None of the checks accounts for the 98 records without a settlement mode, shared ancestry or reverse causation.

## Does this describe aquatic societies?

Among 16 records where fishing is the largest food source (7 codes 4–5), the three settlement modes have 10, 5 and **one** observation. Requiring fishing to supply over half of food leaves six, three and **zero**. The last comparison cannot estimate the association within those economies.

A broader grouping with human, sail or motor powered boats (15 codes 4–6) gives 13/23 versus 2/13 for frequent force and 10/18 versus 5/9 for assault. Those two assault proportions are identical. These boats can operate inland. Their presence identifies neither regular swimmers nor a maritime political system.

Authority in disputes also differs from unilateral leadership. Of the 30 cases where authorities often intervene, 13 report independent leadership decisions, 13 few decisions without consultation and four reliance on persuasion (763). Frequent nonbinding mediation (771) has 18/57 frequent force ratings, occasional mediation 11/19 and rare mediation 4/12. The data resist a simple account in which adding any third party reduces violence.

## What would change the evolutionary interpretation?

As an illustration, assign frequent-force societies one unit of exposure and the rest a quarter unit. The means for parties settling their own disputes and for authorities intervening are 0.710 and 0.375. A 1.89-fold difference in the fraction of contacts striking the face in the second group would erase the implied advantage. Giving other societies three quarters of a unit moves that multiplier to 1.14. These assignments illustrate sensitivity. The ratings supply no conversion to exposure units.

I would keep two branches in the coastal reconstruction. In one, repeated cooperation and shared sanctions reduce dangerous encounters across the community. In another, authority concentrates force among enforcers, outsiders or people denied access to the landing. Both can lower recorded self-help. A comparison that distinguishes them would record the role of each participant, location, weapon, injury site and time exposed. The [jaw model](KLASIES.md) then poses a further question about what tissue could protect against those particular loads.

## Reproduce

From this directory with Python 3.11+, curl and Lean installed, run the following. The [script](disputes.py) checks the two public file hashes and printed outcome margins. The [aggregate output](disputes.txt) includes each threshold, geographic overlap and alternative political measures. These are exploratory historical comparisons. No anatomical records are linked to these societies.

```sh
python3 disputes.py > disputes.tmp && diff -u disputes.txt disputes.tmp
lean +leanprover/lean4:v4.36.0 Disputes.lean
```
