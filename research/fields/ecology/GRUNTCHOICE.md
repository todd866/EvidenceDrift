# The first place a chimpanzee looks and the first place it eats

> **Working reanalysis · open for review.** AI-assisted reconstruction of paired responses and exact enumeration of a published simulation. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Chimpanzee%20playback). Replication against the original simulation code would be welcome.

[Capuchin alarm calls](CAPFOOD.md) offer a related case where listeners moving may still leave food inaccessible to the caller.

**Ten of twelve chimpanzees approached the room broadcasting food grunts first. Six of those ten ate there first. Four ate in the other room first.** The two animals that approached the silent side first also ate on that side first. Every animal has a first feeding site recorded. These data cannot tell us whether any animal originally intended to feed.

In [O’Bryan et al.](https://doi.org/10.1007/s10329-021-00936-4), each chimpanzee already knew about both food sites. An approach could involve looking through the doorway or entering. A recording could draw an animal over, only for the animal to find that the apparent caller was absent. The authors themselves raise that possibility in the [discussion](https://bpb-us-e1.wpmucdn.com/blogs.rice.edu/dist/5/9711/files/2021/11/playback_manuscript.pdf). Investigating company can have value even when there is little to learn about food location.

## Follow the same animals

I linked the first approach and first consumption within each trial using [Supplemental Table 4](https://static-content.springer.com/esm/art%3A10.1007%2Fs10329-021-00936-4/MediaObjects/10329_2021_936_MOESM1_ESM.docx). In the first two rows the reference is the playback room. With silence on both sides the reference is simply the right room.

| Trial | Both firsts at reference | Approach only | Feed only | Neither | Changed sides |
|---|---:|---:|---:|---:|---:|
| Food grunt | 6 | 4 | 0 | 2 | 4 |
| Other call | 6 | 1 | 2 | 3 | 3 |
| Silence | 6 | 2 | 1 | 3 | 3 |

Two of the four who switched after food grunts also switched under control calls. None of those four switched under silence. The interesting feature is the direction of the four changes. Switching itself was common across conditions. The data give the first site for each action, so later feeding at both remains possible.

Five animals approached the speaker first only under food grunts and two only under control calls. The two-sided exact sign comparison of those seven discordant pairs gives 0.453. For first feeding the split was three versus five (0.727). Within food-grunt trials the four versus zero directional split gives 0.125. These are exploratory fair-direction references assuming independent discordant animals. Shared recordings, social groups and the mixture of control calls limit generalisation. A direct advantage over other calls is uncertain. Testing each condition separately against chance answers a different question.

## Why the side check is sensitive

Eight food-grunt speakers were on the right, and eight animals went right first. The paper reports a two-sided binomial probability of 0.039 for ten or more matches counting both tails. That calculation fits an independent fair choice of speaker side per animal under no response. The authors also ran a side preference simulation. Here are three ways to count the same observation under different assumptions.

| Reference | What stays fixed | Two-sided probability |
|---|---|---:|
| Fair independent speaker placement | Each animal's approach under no effect | 0.03857 |
| Supplement's baseline simulation, enumerated | Eight right speakers and each animal's three baseline choices to sample from | 0.05775 |
| Conditional speaker assignment | Eight right speakers and the twelve observed approaches under no effect | 0.13333 |

For the middle row the two training trials and silent trial give one animal with zero right approaches, two with one, eight with two and one with three. Draw one of the three choices per animal and assign eight speakers right uniformly. Sampling without replacement across conditions has this same single-condition marginal. Each animal with r right choices contributes r matching draws if its speaker is right and 3 − r if left. Accumulate counts by right speakers used and matches so far.

Of 495 × 3¹² equally weighted assignments, 7,595,424 yield at least ten matches. Double that upper tail following the supplement. Its reported 0.046 corresponds to 23 hits in 1,000 runs. Under the enumerated model there is about a 15.5% chance of 23 or fewer hits in 1,000 independent runs. Simulation variation can readily account for crossing 0.05. This reproduces the written procedure without access to the authors' seed or code.

For the last row there are 32 assignments with ten matches and one with twelve among 495. Doubling a discrete upper tail is a convention, and conditioning on the observed speaker count was optional under the reported randomisation. The three rows share the same observations. None measures the probability that a particular motive is true.

## What a listener could gain

At a shore landing, knowing where the catch will appear may be easy. Knowing who is distributing it, whether a previous claim will be honoured and where help is wanted can still be worth a detour. In this account, a person who looks in and leaves with nothing might have learned something valuable. An archaeologist tracing where food was consumed could miss that whole exchange.

This experiment leaves open a simpler possibility that a familiar sound drew attention momentarily. It has no real distributor, transfer or debt. A useful comparison would keep both patches known and vary whether a familiar partner can actually control access. Follow inspection, permission, food obtained and the next encounter separately. That would connect [calling and injury exposure](MACAQUETRAUMA.md) to [returns between partners](CROSSRETURN.md) without assuming a single origin for communication.

## Reproduction

Run `sh replay_gruntchoice.sh` here with Python 3.10+, curl and Lean 4.36.0. The [script](replay_gruntchoice.sh) downloads and checks the publisher's supplement in temporary storage. [Python](gruntchoice.py) outputs [aggregate counts and distributions](gruntchoice.txt). [Tests](test_gruntchoice.py) independently reconstruct the distribution by counting right approaches then allocating speakers, and check published margins. [Lean](GruntChoice.lean) checks the implied movements and the threshold comparison given the counts. It does not validate the behavioural assumptions.
