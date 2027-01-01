# Could a more fragile forehead reduce deformation behind it?

> **Working analysis · open for review.** AI-assisted reanalysis of reported simulation peaks. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Sinus%20loads). These comparisons cannot predict brain injury or establish selection for a brow ridge.

A bone can break more readily while tissue behind it deforms less. There is evidence worth pursuing for both parts of that story, from different studies. **We lack a paired measurement showing that the fracture itself protected the brain.**

* A [cadaver experiment](https://pubmed.ncbi.nlm.nih.gov/21280876/) found higher fracture risk where contact overlapped a frontal sinus. Acoustic sensors detected fracture onset before force necessarily reached its maximum. The anatomy varied between specimens.
* A [four-way reconstruction of one head](https://doi.org/10.3389/fphys.2017.00493) varied frontal sinus volume. Under its chosen force the larger cavity made the outer wall look more vulnerable while smaller cavities shifted vulnerability deeper. Its tensile criterion predicted no failure.
* [Song and colleagues](https://doi.org/10.1155/2015/848079) compared a head model with and without sinuses. In the forehead case, both models fractured. The simulated fractures were larger than in the physical comparison. The researchers compared force and displacement with cadaver tests. The two brain measurements below come from the simulation.

For an evolutionary reconstruction these differences matter. A crew might settle status disputes with frequent controlled contests while facing occasional severe accidents at work. Changes in either activity could alter the mix of contacts, even if the other persisted. People could also inherit different internal structures beneath similar [external profiles](BROW_CT.md). None of these studies isolates the effect of projecting the brow farther forward.

## The same change in anatomy under three loads

I subtracted the simulated peak effective strain without sinuses from that with sinuses at two brain elements in [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4606157/#tab3). A is toward the front near the cavities and B is central. Percentages here use the value without sinuses as the reference.

| Load | A change | B change | A relative | B relative |
|---|---:|---:|---:|---:|
| Forehead | −0.190 | −0.040 | −25.3% | −10.0% |
| Cheek | −0.006 | +0.003 | −3.5% | +2.6% |
| Upper jaw | +0.100 | −0.050 | +12.5% | −2.4% |

The article's 34% forehead contrast at A is consistent with asking how much higher 0.75 is than 0.56. Going from 0.75 to 0.56 gives a 25% reduction. At B, Table 2 also shows opposite movements for the two stress peaks under forehead loading. The negative peak shrinks in magnitude by 0.06 MPa and the positive peak grows by 0.06 MPa. Peaks can occur at different times.

The forehead setup used a heavier loading scenario in energy terms. The model used a 14.5 kg bar at 3.5 m/s there and 2.7 m/s elsewhere. The frontal target was about 20 mm above the ridge. Location, speed and anatomy all enter this comparison. The [punch simulation and chewing study](BACKING.md) addressed different loads. Chewing on altered brow shapes tells us little about collisions, just as a simulated collision with one brow shape tells us little about the value of facial expression.

## Which results survive changing the distribution of contacts?

Give the three scenarios any nonnegative weights adding to one, identical across anatomies. These weights describe a thought experiment. No historical frequencies enter. With forehead weight f, the largest possible change at A is −0.190f + 0.100(1−f), putting the rest on upper jaw. At B the worst remaining load is cheek. **At least 10/29 forehead weight guarantees neither weighted mean rises** using the printed numbers. Below that, some allocations still lower both.

I repeated the comparison for relative changes and for differences of squared peaks to give larger peaks more influence. Each cell gives the minimum forehead weight that guarantees both summaries stay level or fall for every remaining mix. None is a biological threshold.

| Summary | Printed exactly | At least two decimals | As many decimals as shown |
|---|---:|---:|---:|
| Raw peak | 34.48% | 37.93% | 52.63% |
| Relative change | 33.04% | 36.41% | 52.46% |
| Squared peak | 40.58% | 44.23% | 59.05% |

For the last two columns allow half a unit in the last place independently in either direction. The upper jaw values 0.8 and 0.9 might omit trailing zeros. Treating them as 0.80 and 0.90 explains the middle column. These bounds cover rounding alone. Neither mesh uncertainty nor variation among heads is included.

## An exact pattern that could be a rounding accident

Add the change at A to twice the change at B. Cheek and upper jaw each give zero. Forehead gives −0.27. Thus both raw means cannot increase together in any mix of the printed cases. I chose the factor two after seeing the table.

Now mix 50 cheek cases with three upper jaw cases. Each change sums to zero separately. Raise both with-sinus cheek entries by just 0.0001 and both means rise. Lower them by the same amount and both fall. All four altered entries would print exactly as before. The equality supplies no evidence for a conserved quantity.

I would keep separate histories for [contact near the eye](RIM.md), failure of the outer wall and transmission into the head. For a lighter coastal skeleton, the interesting possibility is that a change in internal support could alter those outcomes in different directions. The missing comparison is a series of heads varying external projection and internal support independently under matched loads, with the timing of failure and internal motion measured together.

## Reproduce

Run `sh replay_sinusload.sh` here with curl, Python 3.10+ and Lean 4.36.0 via elan. The [calculation](sinusload.py) checks the source XML hash and reads Tables 2 and 3 of Song et al. (2015), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). [Exact results](sinusload.txt) · [Endpoint and rounding tests](test_sinusload.py) · [Lean proof of cancellation and the sharp raw bound](SinusLoad.lean). The proof uses integer scenario counts and scaled printed inputs. The calculation reweights reported results without rerunning the finite element model.
