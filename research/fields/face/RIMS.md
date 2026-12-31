# Did the whole face become more gracile together?

> **Working reconstruction · open for review.** AI-assisted comparison of archived skull measurements. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20and%20cheek%20geometry). Independent checks of restoration and landmark placement would be particularly useful.

[When does the brow take shape?](GROWTH.md)

[How does socket height change the interpretation?](APERTURE.md)

**The earlier fossils have a more projecting brow and a shorter cheek below the eye.** Ten of the twelve comparisons between an earlier and a later specimen show both differences together. The earlier face is also wider on average. A single scale from robust to gracile loses the shape of the change.

This matters for a history in which people acquired new ways of gaining standing as work at sea became more demanding. A community could come to rely on skilled navigators while retaining public fights. Another could discourage bouts while children still grew up chewing tough food. The forces on different parts of a face could change at different ages and for different reasons. The seven fossils below provide a check on the anatomical premise. They cannot place either social history at a landing.

## Above and below the same eye

I used [the seven candidate matches](LINKED.md) between a [published comparison divided at 80,000 years ago](https://doi.org/10.1086/677209) and the [Howells archive](https://volweb.utk.edu/~auerbach/HOWL.htm). The earlier three are Jebel Irhoud 1, Skhul V and Qafzeh 6. The later four are Cro Magnon 1, Předmostí 3, Chancelade and Upper Cave 101. The archive includes casts and reconstructions. I used the Skhul V original first. The comparison spans different regions and dates. These are seven of 22 entries in the published comparison, with no established ancestor–descendant sequence.

| Mean dimension in mm | Earlier three | Later four | Earlier larger / tied / smaller in twelve pairings |
|---|---:|---:|---:|
| Arch projection above eye (SOS) | 13.00 | 8.00 | 11 / 1 / 0 |
| Projection between eyes (GLS) | 8.67 | 5.50 | 12 / 0 / 0 |
| Minimum cheek height (WMH) | 24.00 | 27.25 | 0 / 1 / 11 |
| Cheekbone diagonal (XML) | 54.67 | 63.25 | 0 / 0 / 12 |
| Cheekbone convexity (MLS) | 12.33 | 13.75 | 2 / 4 / 6 |
| Face breadth across the cheekbones (ZYB) | 147.67 | 145.50 | 8 / 1 / 3 |

The [measurement guide, page 54](https://boneclones.com/media/PDF/HCIFS-DIGITIZER-SOP_Editable-version_January-2019LO.pdf#page=54) defines cheek height from the lower orbital margin to the lower maxillary edge. Convexity is the outward offset from a diagonal across the cheekbone. The arch uses its own forehead reference. The protocol favours the left side with substitutions possible. These lengths do not measure bone thickness, the position of the eyeball or resistance to fracture. A shorter cheek could still be mechanically strong.

## Which differences survive?

Drop any one specimen from each period. Across all twelve reduced comparisons the earlier arch projects 3.33–7.17 mm more and the earlier cheek is 2.17–4.50 mm shorter. Separately, allow every measurement to vary independently by half a millimetre. The full-sample mean differences still have magnitudes of at least 4 and 2.25 mm respectively. This only tests rounding. Restoration errors could be larger and systematically different between groups.

I also used the 1,368 records marked male in the main archive to fit separate linear predictions for each dimension. All seven fossils are labelled male. Subtract each prediction from the measurement and compare the two sets of residuals.

| Predictors | Earlier minus later arch, mm | Earlier minus later cheek height, mm |
|---|---:|---:|
| Intercept alone | +5.00 | −3.25 |
| Skull size | +5.13 | −1.27 |
| Add face breadth and upper facial height | +5.01 | −3.14 |
| Also add orbital breadth and height | +5.14 | −2.38 |

Skull size is the geometric mean of NOL, XCB and BBH. Three fossils exceed the reference range on at least one predictor in the last row. Even values inside every separate range can form unfamiliar combinations, as in the [earlier prediction check](BRIDGE.md). The adjustments are sensitivity checks. A growing face can change the predictors along with the brow.

**Relative cheek convexity is fragile.** Average 100 × MLS / XML across specimens and the earlier group leads by 0.87 points. Use the Skhul V cast in place of its original and the earlier group trails by 1.74 points. The arch difference stays at +5 mm and cheek height changes to −3.58 mm. The archive entries alone cannot tell us why the two versions differ.

## How much does one measurement tell us about another?

Within each collection and recorded sex I subtracted the group mean before calculating correlations across the main archive. This asks whether an unusually projecting arch for that series goes with an unusually tall or convex cheek.

| Records | Arch with cheek height | Arch with convexity | Arch with cheekbone diagonal |
|---|---:|---:|---:|
| 1,156 marked female | −0.002 | +0.063 | +0.120 |
| 1,368 marked male | +0.060 | −0.001 | +0.160 |

For a more tangible check, take two records from the same collection and sex with at least 2 mm between their arch projections. Among 11,501 such male pairs, the more projecting brow went with greater cheek convexity 4,734 times, less 4,654 times and a tie 2,113 times. The 6,762 female pairs split 2,920, 2,569 and 1,273. The pairs reuse skulls and large collections contribute disproportionately. Sex was estimated from the skull. Measurement noise, that classification and shared ancestry complicate any biological interpretation. Weak linear association leaves room for other relationships.

## What changes in the reconstruction?

I would give more weight to **local changes around the eye** than to an account requiring all these dimensions to diminish together. The [protective buttressing proposal](https://doi.org/10.1111/brv.12112) deserves a regional comparison because the [upper and lower contact simulations](JOINT.md) favour different placements depending on the direction and severity of contact. The fossil comparison gives no warrant for moving a simulated lower rim forward by the cheek height difference. It also gives no evidence that earlier people had more fights.

A developmental shift could alter the angle at which the face joins the forehead. Changes in [who prepared food for children](MILLING.md) could affect the chewing apparatus. A change in [who had to risk a blow](ESTEEM.md) could alter the value of protection near the eye. All three could occur in a family moving between the coast and the interior. Distinguishing them takes internal geometry, growth and exposure information. The outline of one part of the face is a poor substitute for the others.

Run `sh replay_rims.sh` here with curl, uv and Lean via elan. The [runner](replay_rims.sh) checks [aggregate output](rims.txt) from the [calculation](rims.py), using the [hash-checked archive reader](archshare.py) and [specimen links](linked.py). [Tests](test_rims.py) check centring, pairing, ratios and residuals. [Lean](Rims.lean) checks rounding bounds and pair overlap given the sums and counts. Output model numbers are the number of predictors beyond the intercept. NA marks breadth when used to predict itself.
