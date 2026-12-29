# LeanScience

A review can cite a paper with a duplicated photograph, describe an unrelated experiment from that paper and pool a third result. A citation alone cannot tell those uses apart.

We followed [Duped](duped.md) into PubMed and the full text of reviews. The [compiler](lean_science.py) stores the links as compact records that [Lean reads directly](../lean/LeanScience.lean). It generates a theorem when there is a specific claim to check.

The [multi-paper interval audit](interval_audit.md) extends the compiler to 66 papers and 21 checked inequalities.

## What survived the translation?

In [the allocation case](wound_allocation.md), the source says the experiment had 20 rats. It lists five groups of five. The review gives 25 for that experiment. Here is the entire 110-byte Lean file generated from the two articles.

```lean
theorem allocation_32054526_36185607 :
    ([5, 5, 5, 5, 5] : List Nat).sum = 25 ∧
    20 < 25 := by decide
```

The two numbers in the name are the source and review PMIDs. The [adapter](citation_claim.py) checks edition hashes, article IDs and the bibliography anchor. It reads the set size from paragraph 14, counts from paragraph 15 and the third cell in the linked row of Table 2. Changed editions require a fresh check. Lean rejected a negative control in which 25 animals were available.

**Lean proves the arithmetic.** The interpretation of the paragraphs and the choice of comparison still need source review. This adapter covers one pair of editions. The graph reader works across the batch.

## Measured on the 29 December 2026 UTC snapshot

| Step | Result |
|---|---:|
| PubMed links from 3,651 articles in the Duped snapshot | 61,670 |
| Additional reference links carrying retraction notices in the 50 retrieved full texts | 20 |
| Source PMIDs after extension | 3,670 |
| Unique source and citing pairs | 61,690 |
| Pairs located by ID in the article XML | 123 |
| Pairs located in table rows, including five with notice links | 44 |
| Pairs located in captions | 5 |
| Unresolved identifiers in the full-text pass | 2 |
| Binary graph | 260,950 bytes |
| Compressed evidence index | 23,448 bytes |
| Median Lean read and decode, five runs | 355 ms |

The graph averages 4.23 bytes per pair, including the source directory. With the evidence index the average is 4.61 bytes. The original compact PubMed adjacency JSON was 602,641 bytes or 268,788 bytes gzipped. Those sizes exclude the article files and the catalogue. Compressed JSON remains competitive for storage.

The [replay](verify_science.py) compared all source IDs, including those without links, and all 61,690 pairs and flags across Python and Lean. Two kernel-checked certificates took 354 bytes together. The second checks that two distinct citing papers share the same source and notice IDs in table-linked records. The replay took 1.57 seconds on one Linux x86-64 worker with Lean 4.36.0. This includes process startup and both proofs. It excludes discovery, downloading, graph compilation and human reading. The decoder timing excludes Lean startup. These are measurements on one batch.

Only 60 of the 2,210 multi-source citing records passed the [screen](duped_forward.py). Fifty yielded matched full text. The twenty notice links describe the editions we read. They do not date what authors knew at publication. The [formal counterexample](../lean/LeanScience.lean#L42) models two readings with identical metadata and different uses of the disputed result.

## Record format

`LSC1` starts with four ASCII bytes and a count of sources. Each sorted source stores its positive 32-bit PMID and degree, then sorted citing PMIDs as positive differences from the preceding ID, starting at zero. Integers use unsigned canonical LEB128. One edge word stores 64 times the difference plus a six-bit mask.

| Bit value | Recorded observation |
|---:|---|
| 1 | PubMed reference list confirms the link in the screened record |
| 2 | Unique source anchor in matched XML |
| 4 | Table row |
| 8 | Caption |
| 16 | Retraction notice linked inside the reference |
| 32 | Added from XML outside the original PubMed link set |

An unset bit means unrecorded. Bits 4, 8 and 16 require bit 2. The [packing proof](../lean/LeanScience.lean#L15) checks recovery of the ID and mask given ordered IDs. [`tableHasAnchor`](../lean/LeanScience.lean#L32) checks a flag invariant. Byte parsing is tested against the independent Python reader, including malformed inputs.

The evidence index links source and citing PMIDs to reference anchors, notice PMC IDs, location types, excerpt hashes and article hashes. The catalogue hash fixes the source of the Duped finding IDs. The two unresolved matches stay visible in the index. A reference without a link to the disputed outcome stays a lead.

Graph SHA-256 `bec5f0279d1d8bec65143ab1fe939cabf4a883765fb252ae354a7ae440bfb919`. The public repository contains code, synthetic tests and aggregate results. Source documents and the working graph stay outside Git.
