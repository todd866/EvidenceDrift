# Two audits found the same photograph

In a [vaccine study, Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC10675063/#vaccines-11-01727-f004), panels c and f label one microscope image as two different tissues. [Duped](https://rtrd.dev/duped/plain.html) lists this as `2023.PMC10675063.fig4`. Our [ST-145](../findings/ST-145.md) records the same pair. The missing photograph matters for that control group. The separate nasal vaccine panels survive this check.

Duped gives readers a way to inspect the images side by side across thousands of papers. We ask what conclusion depends on the disputed panel and whether later papers rely on it. Both questions need a source check. Two systems flagging a single figure still give us one figure.

## What happened downstream?

[How 20 rats became 25](wound_allocation.md) follows 61,670 citation links to a review that preserved five group sizes while losing the contradiction in the source. A second row changed microlitres to millilitres.

## What overlaps?

We matched the [Duped export](https://rtrd.dev/duped/plain.html) against the 233 distinct target DOIs in our [numbered index at the time of comparison](https://github.com/todd866/EvidenceDrift/blob/6139440cca90df3a62f352a84bee71958470fa92/findings/index.json). The index includes corrected and withdrawn assessments. It excludes separate investigations in this directory.

| Duped section | Findings | Unique PMC articles | Unique nonempty DOIs | DOI matches |
|---|---:|---:|---:|---:|
| Dupes | 3,677 | 3,652 | 3,623 | 1 |
| Warrants more eyes | 436 | 438 | 434 | 0 |
| Corrected, flagged, or retracted | 234 | 234 | 234 | 0 |

Of the 3,677 main findings, 28 span papers. One paper can have several findings. A paper without a DOI cannot match by this method. We do not know which papers both projects screened and cleared, so this comparison cannot estimate sensitivity or disagreement.

The [reader](duped.py) accepts the plain site's CSV or its static data file. It parses records without executing the site's scripts, checks every paper in each finding, and keeps the status of the matching assessment. A match only nominates a paper for comparison. Here we checked both panel labels.

Snapshot retrieved 29 December 2026 UTC. [Static data](https://rtrd.dev/duped/files/wall/plain.js?d79383) SHA-256 `f80a4b6ee5132231422e4475d77a60eb808b650591dfb922b2efc56f08b51a0b`. The live export can change.
