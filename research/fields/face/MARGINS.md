# How much of the twin map does the brow model need?

> **Working simulation · open for review.** AI-assisted comparison using published aggregate maps and two reconstructed surfaces. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Brow%20map%20controls). All displacements and compression scores are in model units.

**Keeping only the approximate location of the selected area usually improved the result.** A compact patch around that location reduced simulated eye compression more than the detailed pattern in 23 of 27 alignments on the atlas and all 27 on the reference CT. This weakens the case for a special connection between the fine detail of the inherited trait and the mechanics of protection.

## Keep the location and replace the outline

The [earlier comparison](CURVATURE.md) used [a twin study](https://doi.org/10.1038/srep45885) of the visible face. Of four [heritability maps](https://heritabilitymaps.info/sihm.html), the one for shape index looked most promising. It measures the extent to which inherited differences account for variation in a local measure of surface shape in that cohort. It supplies no estimate of the genetic contribution to bone thickness or eye clearance.

For each eye I took the fifth of the candidate brow area with the highest mapped values. I calculated its average position and chose the nearest fifth of the available area to that point. This rounds off the patch. Edges of the available region can shift its final centre. I also tried 45 centres specified relative to the eye alone. They span 20 units either side of the eye axis and heights 10 to 30 in steps of five. Each choice gets the same total forward displacement, with a one-unit limit at each point. Boundary ties share the last fraction.

Here are the summed reductions in peak model eye compression across the same 252 diagonal paths at the original alignment. Higher gives more relief.

| Surface | Detailed pattern | Compact patch using its centre | Median of 45 fixed centres | Fixed centres beating pattern |
|---|---:|---:|---:|---:|
| Atlas | 4.62 | 4.92 | 4.26 | 20 |
| CT, threshold 1500 | 4.93 | 5.40 | 1.44 | 5 |

Only four fixed centres beat the detailed pattern on **both** surfaces. So location still offers a useful lead. The extra relief from rounding the patch is small. It amounts to about 0.06% and 0.08% of the respective unedited sums, 480.51 and 556.38.

I repeated the full one-unit comparison across the [27 alternative registrations](CURVATURE.md#reproduce). The median gain from rounding was 0.68 on the atlas and 0.97 on the CT. On the atlas it ranged from a loss of 0.59 to a gain of 2.99. On the CT it ranged from a gain of 0.15 to 2.38. Rounding won 27 times at CT threshold 1300 and 26 times at 1700. These are repeated analyses of the same anatomy. The grid was explored after the original result and the counts have no probability interpretation.

## Keep both the height and the horizontal distribution

The previous controls spread each row or each column separately. Here I kept every row total **and** every column total simultaneously. Think of shifting material between the four corners of a rectangle. Moving some from two opposite corners to the other two preserves all the sums, provided there is room.

I used the [contact model's derivative](CONTACTMAP.md) for this second question. It measures the initial benefit of a tiny advance. A linear program finds the least and greatest possible benefit among all allowed redistributions. The bounds apply to the derivative only.

| Reference alignment | Minimum | Map | Maximum | Even spread for comparison |
|---|---:|---:|---:|---:|
| Atlas | 4.958 | 5.177 | 5.393 | 3.055 |
| CT | 3.687 | 3.687 | 3.687 | 1.317 |

Even the least effective redistribution beat the even spread in 19 of 27 atlas alignments and 23 of 27 CT alignments. But that test can be too restrictive. At the reference alignment a maximum of 10.45% of the advance could move on the atlas, averaging the two eyes equally. On the CT **nothing could move**. In seven atlas and fourteen CT alignments both eyes had only one feasible pattern. Equal bounds in those cases tell us nothing about the biological importance of the outline.

## What this changes historically

A person with a prominent brow might benefit in some encounters even if the shape arose through ordinary growth of the face and the socket. A history of selection for protection could also concentrate material in a mechanically useful region. The simulation makes both histories credible as geometric possibilities. The overlap gives me little reason to prefer one origin over the other.

A more informative comparison would measure the front of the eye, the bony rim and the skin in the same heads. It would ask whether an inherited shift in one also moves the others and whether that joint change alters exposure across postures. Even then, how often a navigator, hunter or visitor faced such encounters would be a separate historical question. [Posture](PITCH.md) · [Visibility of public contests](BOUTS.md) · [Dependence on a skilled fisher](../ecology/ADVICE.md)

## Reproduce

Follow the [atlas instructions](ATLAS.md#replay) and run `sh replay_margins.sh /tmp/bp3d.zip` here on Linux with curl, uv and Lean via elan. [Runner](replay_margins.sh) · [analysis](margins.py) · [output](margins.txt) · [tests](test_margins.py) · [Lean](Margins.lean).

The solver checks row and column sums and compares each objective with a bound computed from its dual multipliers. To measure how much can move, it maximises the increase on initially empty cells, then repeats with the one possible fractional cell included and takes the larger result. An independent directed graph check looks for cycles along which displacement can move. Each cell links a row and a column. It allows one direction when the cell can gain and the reverse when it can lose. With at most one fractional cell, a strongly connected component larger than two nodes identifies a genuine alternative. Tests enumerate all nonempty binary patterns on a two-by-three grid and check fractional examples. Lean checks the local redistribution arithmetic. It does not certify the numerical optimisations.

[BodyParts3D, © The Database Center for Life Science](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [UNC CT courtesy of North Carolina Memorial Hospital](https://graphics.stanford.edu/data/voldata/). Only aggregate simulations and code are distributed.
