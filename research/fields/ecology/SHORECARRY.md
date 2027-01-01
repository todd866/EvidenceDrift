# Who could supply a meeting on the Témara shore?

> **Working reconstruction · open for review.** AI-assisted scenario study. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Temara%20freshwater). A dated freshwater source on the exposed shelf would materially change the calculation.

Imagine a party walking down to collect shellfish. Others arrive from farther along the coast. If the nearest party can bring enough water for everyone to stay and work, the visitors can travel light. Who can count on that provision matters as much as where the water is.

**In the central landscape at 100,000 years ago, supplying only one's own party required a maximum loaded journey of about 2.9–3.1 km to link four localities. Allowing one party to bring water for two reduced that requirement to 1.8–2.1 km.** These are model distances. Neither springs nor water containers have been located by this calculation.

## Where the evidence stops

At [El Mnasra](https://doi.org/10.1371/journal.pone.0261282), amphibian diversity supports nearby freshwater in the discussion of stratigraphic unit 4. The paper gives much younger intervals there, 73–44 and 62–28 thousand years ago. That observation cannot place a spring at El Mnasra in this reconstruction. At [El Harhoura 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4574309/), a concentration of limpets in level 8 has age estimates overlapping the period of interest. Shellfish at a cave do not locate the drinking water used by collectors.

I treat the [four localities](TEMARAFAMILIES.md) as possible departure points with hypothetical water stocks. People could have collected water elsewhere or stored it beforehand. The cost of reaching those stocks is outside the model. The [meeting cells along the central reconstructed shore](SHOREWATER.md) are underwater today. A source there could remove the need for any inland supplier.

## Travel, loads and cooperation

Each party can walk five kilometres one way to a meeting within one kilometre of the reconstructed sea. Each needs one extra ration at the meeting. Water for travel is assumed separately available. A party can attend without carrying that extra ration if others bring it. Meetings on different trips can link the four places in a chain. A new trip resets supplies. Nobody needs to attend every meeting.

I compared eleven central sea levels from 105 to 95 thousand years ago, two terrain grids, two sets of site coordinates and two ways of drawing a shore through grid cells. That makes 88 related map variants. Their counts measure sensitivity to choices, not frequencies of past behaviour.

| Supply arrangement | Variants linking all four with a 3 km loaded trip limit |
|---|---:|
| Each party carries its own ration | 12 of 88 |
| Each can carry up to 1½ rations | 27 of 88 |
| Each can carry up to two rations | 80 of 88 |
| Only El Harhoura 2 supplies meetings | 27 of 88 |
| Only El Mnasra supplies meetings | 0 of 88 |
| Only Contrebandiers or only Dar es-Soltan supplies meetings | 0 of 88 for either |
| El Mnasra and El Harhoura 2 can supply | 76 of 88 |
| El Mnasra and Dar es-Soltan can supply | 76 of 88 |

A supplier must attend. Doubling a load initially carries no distance penalty. Two rations already permit every connection possible with four. A supplier at a gathering could meet each other party there separately. This equivalence depends on replenishment between trips. With 1½ rations, two suppliers can cover a third party together.

**Charging for the load changes the answer.** Give each party a budget of three ration-kilometres instead, so that taking two rations limits the loaded trip to 1.5 km. Let everyone divide the load continuously with no separate container limit. Now 45 of 88 variants connect. For k parties at positive distances d, the smallest possible maximum burden is k divided by the sum of 1/d across parties. Each supplies a fraction inversely proportional to distance. This is a transport comparison. It omits slope, heat, return loads and the cost of making vessels.

## When would controlling water matter?

El Harhoura 2 is the only departure point that works alone in any variant under the initial limits. Yet two other localities together can supply most variants without it. Inland distribution also changes the picture. Allow meetings within two kilometres of the sea and self-supply alone connects 74 of 88 variants. At 100 thousand years ago the low sea-level scenario requires 2.95–3.43 km with double loads in the narrow band, against 0.37–0.94 km at the high estimate.

A water supplier could acquire bargaining power if others expected provision and had few alternatives. Visitors could also bring news, food or labour. The calculation highlights which alternatives matter. It cannot establish ownership, contemporaneous occupation, planned encounters or political authority.

[A finite-stock follow-up](SHORESTOCK.md) removes replenishment and counts fallback plans if one supplier loses its stock.

## Replay

Run `sh replay_shorecarry.sh` here with curl, uv and Lean 4.36.0. [Replay](replay_shorecarry.sh) checks [ETOPO](https://doi.org/10.25921/fd45-gt74), [sea levels](https://doi.org/10.25921/rd66-5820) and the [site inventory](https://osf.io/download/g3x6w/) by hash. TEMARA_DATA can point to an existing directory containing m.tif, spratt2016.txt and ages.csv. [Code](shorecarry.py) uses the [terrain paths](temarashore.py) and [interpolated coastline](shoreedge.py). [Output](shorecarry.txt) includes both walking limits, both coastal bands and all six supplier pairs. C, M, H and D follow the locality names above in south-to-north order. Cases 0, 1 and 2 mean central, low and high sea levels. The last column uses ration-kilometres. [Tests](test_shorecarry.py) check connectivity by independently enumerating gatherings. [Lean](ShoreCarry.lean) checks the opposite-side guest argument and pair capacity arithmetic.
