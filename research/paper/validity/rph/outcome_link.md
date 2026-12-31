# What does the mortality plot measure?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20paper%2Fvalidity%2Frph%2Foutcome_link.md). Please use public evidence only.

Figure 5 of [Li et al., BMC Musculoskeletal Disorders (2020), page 9](https://link.springer.com/content/pdf/10.1186/s12891-020-03444-6.pdf#page=9) bears the heading and caption “Mortality”. Recomputing its rows gives the **thigh pain** results in Table 3. The paper's mortality paragraph and Table 4 describe a different analysis. A system ingesting the plot by caption could convert a pain association into a claim about deaths.

| Location | Studies | Locked / unlocked participants | Estimate (95% CI) | p | I² |
|---|---:|---:|---|---:|---:|
| Fig 5, reconstructed | 6 | 367 / 407 | OR 2.45 (1.05–5.73) | .04 | 45% |
| Table 3, thigh pain | 6 | 367 / 407 | 2.45 (1.05–5.73) | .04 | 45% |
| Table 4 and mortality paragraph | 4 | 388 / 326 | RR 1.30 (0.94–1.82) | .12 | 0% |

The mortality paragraph calls its estimate a risk ratio. We have not independently validated that measure or its underlying death counts. The apparent significance of the figure does not provide evidence of excess mortality.

## How strong is the identification?

The [checker](outcome_link.py) matches the number of studies, both denominators, estimate, both confidence limits, p and I² against every numeric row with those fields in Tables 3 and 4. The effect measure is not part of the match because the tables combine several measures in one column. All three reconstructed signatures uniquely match thigh pain among 26 comparable rows. The randomised subgroup gives 2.90 (0.97–8.68) and the other subgroup 1.62 (0.37–7.04). A match is a link candidate. These values are mathematically related and cannot be treated as independent confirmations.

There is an extra check outside the paper. The Caiaffa row shows 35/130 versus 7/136, or 26.9% versus 5.1%. A [separate review, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7407850/) describes the corresponding rates as thigh pain (26.9% versus 5%). One count still conflicts internally. The locked subgroups sum to 49 + 7 = 56, agreeing with the plot. Table 3 prints 55 in its overall row.

The analysis uses the published arm order, 0.5 added to all four cells of the single-zero row, a Mantel–Haenszel centre for Q and moment-based random effects. Omitting one study at a time leaves all six point estimates above one, but four intervals span one. The largest change is omission of Caiaffa (1.56, 0.76–3.20). These are sensitivity analyses, not instructions to discard studies.

## When did the conflict appear?

[Research Square v2, 16 April 2020, pages 12–13](https://assets-eu.researchsquare.com/files/rs-9215/v2/ca15c6b6-1788-4b57-b059-a511259ca8b1.pdf?c=1631833172#page=12) already has the mortality heading, same six rows and caption. The journal version retains them. This establishes persistence across versions. It cannot tell us who introduced the label or what reviewers saw.

The earlier [Chouhan audit](null_screen.md) raised a different concern with the same 2015 primary trial. [Li X et al.](https://pubmed.ncbi.nlm.nih.gov/25913263/) report 29 locked and 30 unlocked one-year completers. Figure 5 here uses 29 and 30 as denominators with 3 and 2 events. Chouhan uses 29 and 30 as numerators for total complications. Thigh pain is only one possible complication. This does not supply replacement total-complication counts.

## Did the figure influence care?

Europe PMC returned 17 citing records including one preprint. We retrieved eight citing XML articles and found no explicit repetition of the 2.45 estimate as a mortality claim in the inspected direct citation passages. In [one paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8420836/) reference numbers 16 and 21 designate this same review. Two bibliography entries are no proof of two independent uses. Citation ranges and inaccessible texts limit follow-up. No guideline change is established.

## Matched screening check

For the [fracture screen](null_screen.md), Gemini 4 Neon classified the 20 flagged comparisons as discordant and the 20 matched comparisons as compatible. We verified all eight five-record prompt batches against the regenerated assignment and checked response IDs. Gemini saw the printed statistics and abstract context, with screen labels withheld. Selection depended on the very arithmetic being checked. Agreement cannot estimate screening accuracy across the literature or adjudicate a clinical claim.

The separate trauma scan originally enumerated the input directory on every batch. New source XML changed the third batch. The original 116 identifiers were frozen, the affected batch was repeated against that list, and [validation](panel_audit.py) excludes the shifted batch and rejects missing or repeated identifiers within any submitted batch. Pending batches remain explicitly uncounted.
