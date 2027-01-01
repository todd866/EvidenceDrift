# Does a stiffer brow spare the bone behind it?

> **Working simulation · open for review.** AI-assisted static analysis of one CT. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20rear%20strain). The model measures local bone deformation. It cannot predict fracture or injury.

**In the larger skull section, reinforcement distributed across the brow reduced tensile strain farther back in all 24 contact settings.** The reduction from the unmodified model ranged from 0.26% to 4.21% using a root mean square across 86 rear elements. None of those elements was directly reinforced. Concentrating the same change toward the centre did less for this measure in every setting.

This extends the [contact experiment](BROWPADS.md) beyond how far the loading device moves. The two outcomes agreed on which pattern performed better in the larger section. In a thin strip of the same skull the ranking depended strongly on how the cut faces were held.

## Which result travels across models?

The table counts settings in which distributed reinforcement gave the lower value, out of twelve in each row. Ties did not occur. Both reinforcement patterns were chosen earlier for displacement under prescribed forces, without using the rear strains.

| Section and supports | Device travel | Front strain | Rear strain | Rear strain with original forces held fixed |
|---|---:|---:|---:|---:|
| 4,483 bricks, ends | 11 | 12 | 12 | 0 |
| 4,483 bricks, four faces | 9 | 12 | 0 | 5 |
| 19,478 bricks, ends | 12 | 12 | 12 | 12 |
| 19,478 bricks, four faces | 12 | 12 | 12 | 12 |

Three findings qualify the larger result.

* In the small strip with ends fixed, letting the contact forces redistribute reversed the rear ranking in every setting. Distributed reinforcement still **increased** rear strain over the original in five settings, even though concentrating the reinforcement increased it more.
* In the small strip with four faces fixed, the front and rear favoured opposite patterns in all twelve settings. A very short distance to a fixed support could influence this comparison. The larger model also has artificial supports.
* Sampling strain at eight points in each brick instead of its centre preserved all 48 rear rankings. Switching from root mean square to the 90th percentile changed four, including two in the larger section. With four faces fixed, zero pad compliance and zero depth variation within each pad, distributed reinforcement led at the rear by 0.26 percentage points on the root mean square. Central reinforcement led by 0.21 points on the percentile.

A simple example shows why movement alone cannot settle the question. Put one spring beside a second path with front and rear springs in series. Initially all have unit stiffness. Apply 15 units of force across the two paths. Doubling just the front stiffness reduces overall travel from 10 to 9, while the rear spring stretches from 5 to 6 because its path takes more load. [Lean](BrowRear.lean) checks equilibrium and the opposite changes in this example only.

For a history involving organised contests, the more interesting possibility is that reinforcement useful at one contact site might help transmit force around a cavity elsewhere. The larger model makes distributed support worth examining in other skulls. The small model shows how a missing piece of surrounding anatomy could change that inference. These comparisons change stiffness at fixed shape and mass. They cannot establish that a projecting ridge evolved through fighting.

## What counts as rear bone?

I used the [same two CT crops, forces and material changes](BROWPADS.md). The three pads each touch up to nine by five nodes over eight by four columns of bricks. In each of the 96 columns I checked for at least one missing brick between the first and last occupied positions along the scanner depth axis. There were 32 such columns under the lower-numbered side patch, 32 under the middle and 22 under the other side. I compared the first and last bricks on those same 86 rays. None of the last bricks was stiffened by either pattern.

This geometric rule makes a repeatable comparison across crops. Missing bone at this threshold could reflect segmentation or an anatomical space. The last occupied brick need not be the back wall of a sinus. The calculation does not locate brain, eye or other soft tissue.

I measured the largest principal strain at each brick centre, counting compression in every direction as zero tensile extension. The main summary is the root mean square across the 86 values. I also used the root mean square over eight integration points per brick and the 90th percentile across brick centres. The percentile can change because different locations enter the upper tail.

## What moved the load?

Each test starts with 25%, 50%, 25% of total force at the three patches before reinforcement. The baseline contact forces can differ at individual nodes. In the main comparison all nodes are free to lose or gain contact under the same total force. In the control I apply the original 135 individual forces to both modified skulls, even if a linked pad would no longer deliver them. The control isolates how a given load travels through the changed structure. Comparing it with free redistribution includes the extra effect of changing the forces themselves.

Each reinforcement raises elastic modulus by 20% in 323 bricks. I use both end supports alone and end supports plus fixed upper and lower cut faces. Each of the four crop and support combinations has three added pad compliances (0, 5, 50) crossed with four depth scales (0, 1, 4, 16) in arbitrary units before pad height matching. The grid was inherited from the earlier contact calculation. The scenarios share one CT, and the imposed loads have no calibration to injury or a particular behaviour.

## Replay

Run `sh research/fields/face/replay_browrear.sh` with curl, uv and elan. The [runner](replay_browrear.sh) uses the [hash-checked loader](browframe.py) for the [UNC CT archived at Stanford](https://graphics.stanford.edu/data/voldata/), courtesy of North Carolina Memorial Hospital. [Python](browrear.py) solves equilibrium again at the actual contact forces. [Tests](test_browrear.py) check known affine strains, ray selection and agreement with the previous travel results. The [report](browrear.txt) gives centre-pattern advantage in percentage points for each comparison. The last two columns instead give percentage changes from baseline, positive for increased rear extension.
