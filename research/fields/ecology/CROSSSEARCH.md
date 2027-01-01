# What kept a fully connected group waiting?

> **Working model · open for review.** AI-assisted reconstruction of a published virtual innovation task. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Crossover%20search). The original implementation remains unverified.

Imagine a settlement where every crew learns about a successful hull immediately. What happens if everyone then spends most of their time refining it? Another part of the technology may remain undeveloped even when everyone is free to exchange ideas.

In a reconstruction of [Migliano and colleagues' innovation model](https://pmc.ncbi.nlm.nih.gov/articles/PMC7048420/), **the longest delay occurs when one line of work has reached its highest separate stage and the other has yet to begin.** Once both lines reach that stage, the final combination takes fewer than nine attempts on average under all four baseline rules I checked.

This distinction matters for coastal histories. Separate families could keep different methods alive by teaching selectively. A council or a loose group of crews could also encourage trials of neglected methods while sharing discoveries widely. Either arrangement could keep a successful technique from directing everyone's attention to the same task.

## What the archive tells us

The [earlier audit](CROSSSTAGE.md) located most of the delay after one line reached stage three. The two archived workbooks leave the progress of the other line hidden. For a fully connected group, however, every participant receives every discovery. Two numbers give the whole state of shared knowledge, the highest stage reached on each line. Each ranges from zero to three. A final combination ends the process.

I used the [published diagram](https://pmc-oa-opendata.s3.amazonaws.com/PMC7048420.1/aax5913-F2.jpg) to transcribe which abstract items go together. I tried all 36 assignments of initial values 10, 8 and 6 within each line. The paper describes weighted choices without repetition. It leaves room to ask what happens to an attempted repeat and when the clock advances. I treated one recorded round as N pair attempts for N participants, with discoveries shared immediately. Across all eight fully connected conditions, N times the recorded mean falls between 25,371 and 27,816 attempts.

| Sampling rule | Coastal mean rounds to first stage three | Coastal mean rounds to finish |
|---|---:|---:|
| Draw distinct items sequentially, updating weights | 3.34–4.33 | 669–710 |
| Reject the whole triple and redraw until distinct | 3.31–4.26 | 232–255 |
| One partner draws two distinct items, a repeat from the other wastes a turn | 6.26–8.16 | 684–728 |
| Three independent draws, repeats waste a turn | 8.51–11.11 | 687–733 |
| Archived 37-person condition | 11.19–11.51 | 699 |

The ranges in the first four rows reflect the assignments. The archived early range reflects ambiguity in the reported summaries. The total alone would make several rules look plausible. The early observations separate them.

For each rule I chose the single assignment minimising the largest standardised discrepancy across 20 early mean scores and eight total means. The four results in table order were 37.6, 37.6, 9.3 and 2.0 standard errors. The last rule comes closest even though its coastal early range falls a little short. These are exploratory checks on correlated summaries. The procedure cannot identify the original code. A different definition of a round, delayed updates or a different reading of the diagram could change the fit.

## Where the time goes under independent draws

Once one line reaches stage three and the other is untouched, the item weights sum to 393. Only six orders of one triple start the missing line. Its probability per attempt is 6 × 10 × 8 × 6 divided by 393³. That makes the expected wait **21,076 attempts conditional on entering that state**. Some runs have already started both lines and bypass that wait.

Once both are complete, two high-weight triples can finish the task. Their combined probability is 12 × 188² × 109 divided by 738³. The expected wait is **8.69 attempts**. Across all runs, waiting at the one-complete, one-untouched state accounts for 61–68% of the mean total. The model puts the main difficulty in maintaining exploration. Its final combination rule makes integration comparatively easy. Joining techniques in an actual boat could take years of testing.

## Can exploration help without restricting communication?

I changed only the choice among valid triples. On a fraction of valid attempts the group tries a uniformly chosen distinct triple from its current repertoire. At every state the probability of wasting an attempt on repeats stays fixed. Everyone still receives every discovery.

| Share of valid trials exploring uniformly | Expected attempts to finish |
|---|---:|
| 0% | 25,417–27,119 |
| 1% | 17,164–18,521 |
| 10% | 5,740–6,034 |

These are hypothetical interventions. No behaviour was measured here. Even the 10% scenario takes more attempts than the [archived kin-copying means](CROSSWAIT.md) scaled by their group sizes, roughly 3,215 and 3,663. The result gives reason to model both who can learn and what people decide to try. It leaves open how expertise, political authority and seasonal time pressure jointly shaped those decisions.

## Reproduce

Run `sh research/fields/ecology/replay_crosssearch.sh` with curl, uv and Lean via elan. The [runner](replay_crosssearch.sh) retrieves the two original workbooks. [Code](crosssearch.py) uses the [prior reader](crosswait.py), enumerates transitions among 16 shared states and completion, and accumulates the probability of visiting each state times its mean geometric wait. Taking the transition matrix to the Nth power gives round-level predictions including the last partial round. The fit check uses workbook rows labelled 2–11, model standard errors for mean scores over 1,000 draws and archived sample standard errors for total waits.

In the [report](crosssearch.txt), same-risk is the intervention above. Other exploration rows also allow the exploratory attempts to avoid repeats. Each column reports its own extrema across assignments. [Tests](test_crosssearch.py) check probability sums, the constant waste rate, the uniform case and agreement with a second calculation using a matrix inverse. [Lean](CrossSearch.lean) checks the conditional waiting-time inequalities given the weights. This analysis reconstructs only the fully connected treatment.
