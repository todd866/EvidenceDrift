# A coastal route passes several caves. Who was using them?

> **Working reanalysis · open for review.** AI-assisted comparison of route resolution, dating and bone preservation. [Suggest corrections](https://github.com/todd866/LeanScience/issues/new?title=Carmel%20cave%20cluster). Specimen records linking fragments, weathering, excavation area and marks would materially improve the calculation.

**The western Carmel route could have brought travellers near several shelters. We cannot single out Skhul as the meeting place.** [Orbach and colleagues](https://doi.org/10.1016/j.quascirev.2025.109620) place Skhul and el-Wad within 150 m of Tabun. Our [earlier route grid](SKHUL.md) uses cells roughly 390 by 460 m here. The western coast detour of 0.4–1.3 km applies to a point representing the vicinity.

If two stops are linked at walking cost *d*, switching stops can change the best detour by at most *2d*. Each leg changes by at most *d*. The [proof](Carmel.lean) assumes symmetric costs and the same set of beaches. Horizontal separation alone cannot supply that walking cost. A steep entrance or blocked passage could matter more than the distance between cave mouths.

The location could support a recurring rendezvous, short visits by groups moving between habitats, or separate visits centuries apart. We checked two ways to narrow those possibilities. How securely does a Neanderthal skeleton place a potential neighbour there? And does a rich deer deposit indicate people gathering to hunt or share food?

## The skeleton and the deer have different histories

The [Skhul estimate of 100–135 thousand years](https://pubmed.ncbi.nlm.nih.gov/15970310/) assumes the burials fall within a relatively short span. For Tabun C1, [Grün and Stringer, Figure 40 and accompanying text](https://doi.org/10.1016/j.quascirev.2023.108379) report 112 ± 29 and 143 ± 37 thousand years under early and linear uranium uptake. Their revised combined estimate is 170 ± 44 thousand years. Its printed range intersects the Skhul interval only at 126–135 thousand years. These are alternative models of one fossil. The intersection gives no probability of contact.

The revised analysis favours layer C for C1, with different uranium histories in the femur and ribs. The deer counts below come from **layer B in the rear chamber**. Its age estimates depend on older museum samples with limited context. Neither the deer nor a particular flint industry identifies the people who met, or whether anyone met. These records are compatible with recurrent use of the same landscape during the [period of possible earlier gene flow](NEANDRETURN.md). They cannot locate a particular genetic exchange.

## Did people gather deer at Tabun?

The renewed excavation sampled the rear of the inner chamber below a shaft. A deer could fall in without human help. Hunters could also have driven it there, or found a carcass after a fall. The strongest evidence against repeated intensive butchery in the sampled area is the scarcity of marks.

| Layer | Cut marks | Carnivore gnawing | Percussion on eligible bones | Heavy weathering |
|---|---:|---:|---:|---:|
| B1 | 0/546 | 12/546 | 1/137 | 201/545 |
| B2 | 0/505 | 40/505 | 2/93 | 161/505 |
| B3 | 1/528 | 37/528 | 4/151 | 122/528 |

We summed small and medium ungulate entries in [main Table 4](https://www.sciencedirect.com/science/article/pii/S0277379125004408). The first two columns exclude isolated teeth. The authors report no burning on these identified specimens, but some on unidentified fragments and birds. They also report stone tools. Rear-chamber bones put a weak constraint on activities near the entrance.

The gnawing cells sum to 89, versus 90 in the prose. The [supplement, Table 7](https://ars.els-cdn.com/content/image/1-s2.0-S0277379125004408-mmc1.xlsx) gives under 0.1% cut marks for B3. One cut specimen is 0.25% of 397 medium ungulate specimens excluding isolated teeth, 0.19% of 528 including small ungulates, and 0.16% of all 642 with teeth. A pooled denominator across B1–B3 would put it below 0.1%. We could not recover the precise convention. Either way, human processing traces are scarce.

![Upper limb abundance under two reference choices and the sensitivity of cut counts to shared conditions](carmel.png)

### How much processing could be hidden?

The supplement lists cut rates of 2% at Qafzeh, 9% at Tabun C and 13% at Kebara. These are rounded comparisons across different contexts and recovery methods. We use 2% as an illustrative starting point. With 1,579 independent specimens, the chance of at most one cut specimen reaches 5% when the observable rate falls to 0.30%, about 15% of the Qafzeh benchmark. Even discarding all 484 heavily weathered specimens and one unassessed specimen while retaining the cut leaves a boundary of 0.43%. This does not measure the percentage butchered. Processing intensity, mark creation, survival and recognition all affect the rate.

Fragments may share a carcass, burial conditions or excavation history. We let groups draw independent cut probabilities from a beta distribution with mean 2% and within-group correlation ρ. Conditional counts are binomial. We compute the probability of zero or one cut specimen exactly by combining the zero and one terms of each group.

| Where conditions vary independently | Chance of ≤1 at ρ = 0.02 | ρ giving a 5% chance |
|---|---:|---:|
| One draw for the whole deposit | 6.18% | 0.018 |
| Three layers | 0.25% | 0.053 |
| Six layer and size combinations | 0.029% | 0.090 |
| 39 roughly equal groups within layers | below 0.000001% | 0.466 |

The last calculation divides specimens evenly within each layer using the 13, 9 and 17 minimum ungulate counts in main Table 1 as a guide to scale. Those counts cover all ungulates. Individual carcass assignments are unknown. The correlations are scenarios. A single shared process can leave little visible evidence throughout the chamber. Independent variation among many carcasses has much less leverage.

### Which body parts were missing?

Supplementary Table 4 lists minimum animal units, which adjust element counts for how many of each occur in an animal. Taking the maximum for each body region and dividing by the overall maximum matches 20 of 21 reported regional values within rounding. For the B2 neck we get 0.036, where the summary gives 0.143, the unscaled cervical value. Additional unlisted neck elements could change this comparison. The displayed rows also sum to 30, 39 and 30 fewer specimens than the three printed totals. We leave those differences unassigned.

Using the head as reference, upper limb representation falls from 0.417 in B1 to 0.235 in B3. Against metapodials, bones lower down the limbs, it rises slightly from 0.588 to 0.615. The upper limb maximum itself declines from 2.5 to 2 animal units while the head maximum rises from 6 to 8.5. This makes the prominence of heads important to the apparent B3 deficit. Neither reference can by itself identify who removed meat.

**The most plausible history for this part of Tabun remains repeated natural falls with some scavenging.** Occasional human use fits the finds. A specialised communal trap would need an explanation for the lack of processing traces, such as removal of largely intact animals. The broader question of coastal households sharing food remains open. Entrance deposits, transport destinations and dates for individual occupations would be much more informative than a cave-wide tally.

Run `sh replay_carmel.sh` here with curl, uv and elan. The [script](replay_carmel.sh) retrieves the supplementary workbook. [Python](carmel.py) checks its digest, reads Tables 4 and 7, and uses manually transcribed main Tables 1 and 4 counts. See [output](carmel.txt), [tests](test_carmel.py) and [Lean](Carmel.lean) for the travel bound and skeletal ratio comparison. The formal results establish arithmetic only.
