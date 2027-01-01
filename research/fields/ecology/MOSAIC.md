# Did the Atlantic shore offer a way out of predator country?

> **Working reconstruction · open for review.** AI-assisted analysis. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Moroccan%20faunal%20comparison). A reassessment of the layer 8 buffalo identification or evidence about transport would be particularly valuable.

Consider a family moving from a shellfish bed to a spring, a cave and a herd crossing. A productive coast could shorten that circuit, make meetings predictable and let people travel in larger parties. The same spring might bring them into contact with dangerous animals. **My best working picture for this part of Morocco is a shore embedded in big-game country.** The most interesting potential advantage is control over when and with whom to move. Whether families could count on that protection would also depend on who controlled access to water and shelter.

Two observations make me hesitant to assign separate ecological worlds to inland and coastal people around 100,000 years ago. A large-mammal range comparison gives them almost identical potential predators. And the one large plant-eating species that distinguishes two eastern sites from the shore in the model turns up in the coastal excavation table.

## The missing buffalo

In the [main excavation at El Harhoura 2, Table V, printed page 36](https://temaracity.com/docs/Prehistoire%20de%20la%20region%20de%20rabat%20temara%202012.pdf#page=38), layer 8 has 22 bovine remains. **One** is assigned to *Pelorovis antiquus*. The other 21 cannot be assigned to that species from this table. The [occupation inventory and shore calculation](RANGES.md) put the cave about 2.7 km from the modelled sea at 100 ka. The inventory gives layer 8 a range of 81–103 ka and layer 9 a range of 102–114 ka. Both touch the 95–105 ka window. Neither dates the individual find.

A transported piece, a different species assignment or a different climate could each explain the mismatch below. The find puts the animal into the cave record conditional on identification. Where it lived, who brought it there and whether anyone hunted it remain open. Drop this one identification and the direct buffalo comparison disappears.

## What changes when we put animals back?

I sampled [PHYLACINE 1.2](https://github.com/MegaPast2Future/PHYLACINE_1.2/tree/2fb87f0b994ee82daa6691931f15971535322a2e) at the eight [archived sites](https://doi.org/10.1038/s41598-025-95573-y) and one alternative location. [Davis and colleagues’ atlas](https://doi.org/10.1002/ecy.2443) offers current ranges and potential ranges today without human impacts. **Both scenarios concern the present.** This exercise asks how much geographic contrast survives changing the baseline. It cannot restore ancient vegetation, estimate human responsibility for extinctions or show that these animals lived together.

| Location | Potential predators | Potential large plant eaters | Predators across nine cells | Large plant eaters across nine cells |
|---|---:|---:|---:|---:|
| Rabat–Témara, five sites sharing one cell | 4 | 10 | 5 | 10 |
| Taforalt | 4 | 11 | 5 | 11 |
| Rhafas | 5 | 11 | 5 | 12 |
| Bizmoune, archived | 4 | 9 | 5 | 12 |
| Bizmoune, alternative | 4 | 8 | 5 | 11 |

Every current cell has just striped hyena and wild boar under these filters. In the potential scenario all share spotted hyena, striped hyena, lion and leopard. Rhafas adds cheetah. Taking the union with eight neighbours gives every location the same five species. Each grid cell spans roughly 96.5 km per side in projected coordinates. This is a scale check, far too coarse for a daily route.

The shore and Taforalt lists differ only by *Pelorovis*. Rhafas adds that species and cheetah. So even if we assign very different values to each species, any sum of fixed species weights for Taforalt minus the shore reduces to the weight assigned to the buffalo. [The Lean proof](Mosaic.lean) checks that arithmetic for arbitrary integer weights. [The code](mosaic.py) checks the list differences. Neither covers local animal density, behaviour, seasonal overlap or interactions. Lower the plant-eater threshold and other differences may appear. The filters require terrestrial nonmarine mammals excluding humans and true seals, with at least 30 kg and 70% vertebrate diet or 100 kg and 90% plant diet. These are dietary proxies. Wild boar qualifies in the atlas.

## How much does silence in a cave tell us?

Table V lists no leopard or spotted hyena in layers 8 and 9, with 244 and 60 macrofaunal remains respectively. As a sensitivity check, draw 304 remains without replacement from each other main layer that reports either species. Of the equally likely subsets, what fraction contains neither?

| Layer | Either species / total | Chance of missing both |
|---|---:|---:|
| 3 | 8 / 4,324 | 55.8% |
| 4a | 2 / 1,183 | 55.2% |
| 4b | 1 / 320 | 5.0% |
| 6 | 1 / 521 | 41.7% |

The low value for 4b follows from drawing almost the whole collection. This is an exact subsampling calculation on four finite collections. Fragments can belong to one animal, preservation varies, and the pooled sample size borrows from two different periods. These percentages give no probability of ancient predator occupancy. [Marks on bones in a neighbouring cave](DENS.md) offer another route to shared use, with their own sampling problems.

A safe coastal refuge remains plausible at the scale of a particular camp. So does increased competition at a reliable water source. For the larger history of cooperation and conflict, the distinction worth pursuing is whether people could organise safer access within a dangerous landscape. Neither these lists nor a person's brow shape tells us how disputes were settled.

## Reproduce

From this directory run `sh replay_mosaic.sh /path/to/PHYLACINE_1.2` with the checkout pinned above, Git, curl, sha256sum, uv and Lean via elan. The [script](replay_mosaic.sh) checks the atlas revision and tracked inputs, verifies the two geographic downloads, compares [full lists and probabilities](mosaic.txt), runs [tests](test_mosaic.py) and checks the theorem. Table V counts are manual inputs. Check the printed rows independently. No site coordinates or source scans are redistributed.
