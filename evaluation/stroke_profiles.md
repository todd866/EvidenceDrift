# Thirty signs can change. A simple rule still got 31 right.

We used [19,435 stroke trial records](https://hehta.github.io/RESIDE/reference/IST.html). In the aspirin arm 872/9,720 died by day 14, against 909/9,715 in the comparison arm. Those totals and every reported input below are held fixed across the alternatives.

For each combination of age, sex, consciousness, blood pressure and delay to randomisation, which arm recorded a higher proportion of deaths? We kept the denominator of each combination in both arms and all five four-characteristic breakdowns of deaths in each arm. This is a deliberately generous information budget.

**Two compatible completions disagree on 30 of 32 signs.** Yet a rule giving every compatible count table equal weight got 31 of the 32 observed signs right. These findings can coexist. Uniqueness asks whether the answer is forced. Prediction asks whether a particular guess works on the records we have.

## What does an extra dimension cost?

Add characteristics from left to right. The top row uses age at least 75 and female sex. Then add less than fully alert, systolic pressure at least 160 and delay at least 12 hours. The last two were follow-up choices after the three-characteristic analysis.

| Characteristics | Profiles | Fewest records per arm and profile | Compatible table pairs given all but the highest interaction | Profiles permitting either sign | Median range, percentage points |
|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 1,821 | 111,112 | 4 | 29.84 |
| 3 | 8 | 430 | 16,592 | 8 | 25.47 |
| 4 | 16 | 205 | 1,872 | 16 | 16.21 |
| 5 | 32 | 69 | 252 | 30 | 14.67 |

More characteristics shrink cells and this experiment also releases more information at every step. The number of completions **falls**. There is no general law here that higher dimension always makes recovery harder.

For a cleaner comparison, hold the 32 target profiles and all their denominators fixed. Release successively more event information.

| Event counts made available per arm | Median width of the possible difference, percentage points | Can go either way |
|---|---:|---:|
| Overall only | 200.00 | 32 |
| Every single characteristic | 200.00 | 32 |
| Every pair | 136.60 | 32 |
| Every triple | 67.77 | 32 |
| Every group of four | 14.67 | 30 |
| Full five-way cell counts | 0 | 0 |

An interval extending from −100 to +100 percentage points has width 200. These are feasibility ranges for the realised data. They are unrelated to the precision with which a population effect is estimated.

## The information needed to settle the last question

When every table leaving one bit out is known, changing the event count at a single vertex by one forces the opposite change at each neighbouring vertex. Repeating this through the cube fixes all remaining changes. [Lean checks this for any dimension](../lean/Profile.lean#L78). The non-negativity and denominator restrictions leave 14 possible shifts in the comparator and 18 in the aspirin arm.

* The 14 × 18 = 252 possible pairs of tables require **eight bits** to index with a fixed-length code.
* They produce 41 distinct strings of higher, lower or tied event proportions. **Six bits** suffice to index those strings. Nine of the 252 table pairs reproduce the observed string.
* A simpler disclosure is one five-way event count in a specified cell of each arm. All the rest follow by subtraction. This is also a warning about privacy when a custodian suppresses only a few cells.

Both bit counts assume the reader already has all the stated margins, exact denominators and a shared ordering of the possibilities. They measure residual information for a narrow question. They say nothing about the number of bits needed to represent a person.

## How plausible are the alternatives?

We explored two ways to guess missing signs after seeing the bounds. One assigns equal mass to each compatible pair of count tables. The other gives each way of assigning events to individual records equal mass conditional on the retained counts. A table with y events among n records in a cell has binomial(n,y) assignments there. Multiply across cells and both arms. Both rules choose the most heavily weighted sign for each profile separately.

| Outcome and profile count | Wrong signs, equal tables | Wrong signs, equal assignments | Weight given to the entire observed sign pattern, respectively |
|---|---:|---:|---:|
| 14-day death, 8 | 0 | 0 | 6.6% / 73.8% |
| 14-day death, 32 | 1 | 2 | 3.6% / 16.6% |
| Six-month death or dependency, 8 | 4 | 2 | 6.7% / 20.9% |
| Six-month death or dependency, 32 | 2 | 2 | 4.0% / 23.0% |

The weights are modelling choices. These retrospective reconstructions have no external validation. The second endpoint uses 6,000 events among 9,639 known outcomes versus 6,125 among 9,646. It omits 81 and 69 unknown outcomes respectively. With all four-way margins it admits 252 table pairs, 33 sign strings and 24/32 reversible signs.

Two further checks help put the striking numbers in context.

1. Limit the absolute change from each recorded arm-specific proportion to two percentage points everywhere. Seven of eight three-characteristic signs can reverse, versus six of 32 five-characteristic signs. At five characteristics an alternating step changes one event count in all 32 cells of an arm. A one-point cap forbids even one step because the smallest cells contain 69 and 78 people. A five-point cap permits 21 signs to reverse. These caps use the original records, unavailable to a reader of the summaries.
2. Four of the eight observed three-characteristic differences run against the aggregate at each endpoint. We reassigned events uniformly within each arm 10,000 times, keeping its overall count and group sizes. Four or more opposite signs occurred in 2,591 draws for early death and 610 for the later outcome. This deliberately removes baseline prognosis. It is a chance benchmark, not a test of treatment interaction.

No sign here tells us which treatment an individual should receive. The clinical question also depends on uncertainty, competing outcomes, harms and what can reasonably be transported from this historical cohort.

[Eight-dataset comparison](profiles.md) · [Source definitions](profile_sources.md) · [Dimension analysis](stroke_depth.py) · [Enumeration](profile_code.py) · [Weighting](profile_weights.py)
