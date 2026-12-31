# When does a fighter still have to prove himself?

[Who gets to fight again in a maritime polity?](BOUTS.md)

[Who takes the risk when others stand up for you?](ESTEEM.md)

[What changed in the fishing communities of Arica?](ATACAMA.md)

> **Working reconstruction · open for review.** AI-assisted historical synthesis with two simulations. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Contests%20and%20standing). The histories are conjectural. Neither simulation assigns a temperament or social order to a face.

**A weapon can change how people kill each other without changing what young men have to do to earn respect.** A boxing match can remain a public test of composure, skill and courage long after a different technology dominates lethal encounters. The larger evolutionary question is whether a good navigator, provider or mediator can earn the same rewards without entering the ring.

## Two futures for the same landing

Imagine several households that depend on a difficult crossing. A crew must read the current, maintain equipment, bring back a catch and persuade other households to help after a bad season. Repeated trips make competence visible. A skilled navigator can earn a reputation in front of people who would lose something if they trusted the wrong person. Someone who organises a feast can show both skill and a willingness to share. In that setting, a young man who would once have had to fight for standing may have another way to earn it.

Now keep the crossing, gear and catch exactly the same. Change who chooses the crew. If respected fighters can decide who gets a place, the value of the crossing raises the stakes of the contest. Political complexity can give a successful fighter more to win. A third possibility is that people hire a small group to guard the landing. Most households avoid fighting, while a few experience it repeatedly. [Who bears the risk](ROLES.md) matters for selection.

I would reconstruct a shifting mixture of these arrangements in connected populations. Productive shores could have been especially important because success there could depend simultaneously on technical skill, trust, timing and permission. A river corridor or an [inland refuge](../ecology/SPRINGS.md) could reward similar skills. Access to an alternative landing gives people bargaining power. Dangerous routes, monopolised boats or kin obligations could take it away. That is why the availability of a way around a powerful person matters as much as the number of occupations.

The strongest part of this account is that **audiences can reward different kinds of costly performance**. The weakest is the proposed chain from such rewards to inherited facial change. It requires recurrent impacts that projection can mitigate, consequences for survival or reproduction, heritable variation and enough generations under similar incentives. Development, diet and changes elsewhere in the skull can also change the brow. No fossil series here connects all those steps.

## What gives the stories some purchase?

* The [Suri discussion of ritual contests and changes in weapon use](https://doi.org/10.1086/711689) describes how public fighting, male reputation and courtship could be linked. A [cross-cultural review](https://hraf.yale.edu/ehc/assets/summaries/pdfs/games-and-sports.pdf#page=9) reports that combative sports and warfare often occur together. Public contests might train fighters, channel aggression or reward an existing ideal. Coexistence alone cannot choose among those mechanisms.
* [Meriam turtle hunting and public feasting](https://pubmed.ncbi.nlm.nih.gov/10899477/) offer an example of a skilled, costly activity with a large audience. It also signals physical ability. A change in the route to respect can reduce exposure to head blows while continuing to reward strength.
* [A field study of working divers](https://pubmed.ncbi.nlm.nih.gov/21560982/) describes different tasks and schedules for shell collection and spearfishing. On [page 28](https://theaquaticape.org/wp-content/uploads/2010/04/underwater-working-times-in-two-groups-of-traditional-apnea-divers-in-asia-the-ama-and-the-bajau.pdf#page=2), the Ama used fins, belts and a floating basket. Their cooperative limited fishing time. Using the reported mean depth of 7.5 m and approximate speed of 0.8 m/s gives about 19 seconds of vertical travel in a 38-second dive. That leaves about half the dive for work at depth. Extra flotation can make holding depth harder. [Vertical travel alone](TRIM.md) can miss much of the task. This calculation uses averages and says nothing about an optimal body mass.
* For the deep past, [Klasies River](../ecology/GIANTPREY.md) gives grounds for considering both marine provisioning and access to very large terrestrial animals in the same economy. It cannot establish who supplied whom. [Fishing rights and storage](../ecology/FISHSTORE.md) show how little comparative overlap remains when asking whether similar opportunities led to different political choices. The historical examples above are possible mechanisms, with no assumed direct line back to a particular Pleistocene community.

## A model of the decision to enter

Let a person earn H from other activities if they skip the contest. Entering earns B + qH before a private cost c. B is the reward from the contest itself. Someone who enters retains a fraction q of the other opportunities, with q above one if recognition opens doors. The private cost varies uniformly from zero to one. For example, highly skilled contestants could face lower expected losses. Participation then conveys information about skill, though a spectator could also infer that someone lacked other opportunities. The model fixes the audience reward and does not assume an honest signal in equilibrium.

The incentive to enter before costs is x = B + (q − 1)H. A person enters when c < x. Suppose an inherited trait reduces the cost of entering by 0.10 and costs 0.04 whether or not its bearer enters. These are illustrative payoff units. With B = 0.60 and H = 0.50 the [model](contests.py) gives the following [results](contests.txt).

| What competing does to other opportunities | Entry without protection | Entry with protection | Mean advantage of protection |
|---|---:|---:|---:|
| Gives them up entirely | 10% | 20% | −0.025 |
| Keeps half | 35% | 45% | 0 |
| Keeps them all | 60% | 70% | +0.025 |
| Adds another half | 85% | 95% | +0.050 |

The payoff calculation allows the trait itself to change participation. With entry share p equal to x clipped to [0,1], average surplus over staying out is xp − p²/2. Evaluate it at x + 0.10 and x, subtract the two and charge 0.04. Away from the clipping boundaries, protection pays when baseline entry exceeds 35%. This number comes entirely from the chosen costs. If another source of harm independently gives protection 0.025 in expected benefit, it exactly offsets the first row's loss. The model holds that other benefit fixed while changing contests.

A community might move from physical trials to competitive seamanship and still sustain face-to-face contests among a small elite. A different community could use public testing to let outsiders demonstrate competence and gain access without inherited rank. The most informative historical comparison would follow **who could gain a crew position, marriage opportunities or authority without fighting**, especially across a change in access rules. A count of battles or job titles would miss that change.

## What protection could plausibly matter?

A more prominent brow only helps against some contacts. [Jebel Sahaba](SAHABA.md) shows why projectile injuries and blunt injuries need separate treatment. The [simulation](footprint.py) uses the [two previous skull surfaces](TRANSFER.md), with both eyes represented by spheres of radius 12 at reference depth. It asks whether extra projection creates enough space between first bone contact and first eye contact to accommodate a specified amount of further travel. It models neither a weapon tip nor penetration of tissue.

For each radius I used the same 113 frontal paths per orbit, the points on a two-unit square grid within a disk of radius 12. The patch centred 25 units above the eye moves forward by up to four units. The table counts paths where the edit changes which surface is reached first, with no further travel.

| Rounded contact radius | Atlas, out of 226 | CT at threshold 1500, out of 226 |
|---|---:|---:|
| 2, 4, 8 or 12, each | 0 | 0 |
| 20 | 14 | 0 |
| 35 | 15 | 0 |
| 60 | 0 | 0 |

At radius 2 neither original surface intercepted the object first on this grid. At 60 both already intercepted it on every path. The same zero gain has opposite explanations. Lowering the patch centre to 19 produces three switches at radius 20 on the reference CT. In the atlas at height 25 and radius 35, allowing eight units of additional travel leaves two newly protected paths. The [full grid](footprint.txt) includes two more CT thresholds. Real objects can deform, as in [artificial orbit experiments](https://pubmed.ncbi.nlm.nih.gov/14736763/). Contact order does not measure injury prevention. The anatomy calculation supplies no numerical payoff for the contest model.

## Replay

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [UNC CT courtesy of North Carolina Memorial Hospital](https://graphics.stanford.edu/data/voldata/). Follow the [archive instructions](ATLAS.md#replay) to place the ZIP at /tmp/bp3d.zip. The code checks the selected members and the CT digest. No scans or meshes are included.

```sh
set -eu
export OPENBLAS_NUM_THREADS=1
python3 contests.py > /tmp/contests.out
diff -u contests.txt /tmp/contests.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python footprint.py /tmp/bp3d.zip > /tmp/footprint.out
diff -u footprint.txt /tmp/footprint.out
uv run --python 3.13 --with numpy==2.6.0 --with scipy==1.18.1 python -m unittest test_contests
lean +leanprover/lean4:v4.36.0 Contests.lean
```

[Tests](test_contests.py) check integrated payoffs, thresholds and synthetic contacts. [Lean](Contests.lean) checks conditional threshold arithmetic and a clearance bound. Neither establishes the history.
