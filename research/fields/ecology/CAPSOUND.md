# How did capuchins respond to recorded warnings away from feeding competition?

> **Working reanalysis · open for review.** AI-assisted check of [Wheeler and Hammerschmidt (2013)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3746121/). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Capuchin%20playbacks). A recording-to-trial key would replace the ranges below with observed values.

**Away from contested feeding, monkeys fled in seven of twelve playbacks of apparent false alarms and two of twelve playbacks of predator alarms.** A few recordings were used more than once. Even weighting each recording equally and dropping any two apparent false alarm recordings leaves a gap of at least 19.4 percentage points in these trials.

This is a robustness check on a small sample. The two sets of trials were conducted years apart. It would be premature to say that false alarms generally provoke more flight.

## What the listeners did

All trials were in noncompetitive settings. A hidden speaker played a group member's call. The researchers scored responses on video during the first ten seconds. They kept one observation per listener, retaining the apparent false alarm trial when a listener had heard both kinds. We cannot compare the same monkey's reactions from these totals.

| Recording source | Escape | Vigilance alone | Neither | Distinct recordings |
|---|---:|---:|---:|---:|
| Apparent false alarm | 7 | 4 | 1 | 11 |
| Predator alarm | 2 | 8 | 2 | 8 |

The published [Figure 2](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/613c/3746121/2833f6e8a14a/ajp0075-0715-f2.jpg) and Results agree. The Discussion gives 16.7% ignored for apparent false alarms. That matches the predator row. I used 1/12 (8.3%) for the apparent false alarms. Compared with 74/105 showing no scored response in the [feeding observations](CAPSTAY.md), the gap is 62.1 percentage points. Using 2/12 instead gives 53.8 points. Neither contrast isolates the effect of a meal. The live calls, audience selection and observation windows differed too.

The two-sided Fisher calculations reproduce 0.089 for escape and 1.000 for any response. With only 12 listeners per group the latter gives little assurance that the probabilities are equal. The authors highlight the unexpected direction of the escape comparison.

## Could a repeated recording dominate?

I allocated the observed outcomes to every possible set of recording counts consistent with the number of stimuli, requiring each stimulus to be used at least once. I averaged the fraction responding to each recording, giving each sound one vote. The ranges are possible values of the apparent false alarm rate minus the predator rate in percentage points.

| Apparent false alarm recordings removed | Escape gap | Any response gap |
|---:|---:|---:|
| 0 | +29.5 to +58.6 | −4.1 to +20.5 |
| 1 | +25.0 to +65.0 | −5.0 to +25.0 |
| 2 | +19.4 to +63.9 | −6.1 to +19.4 |

The Methods mention two aggression-related alarms in the apparent false alarm set. Allowing removal of any two sounds covers a wider choice than selecting those by origin. These are separate bounds for each outcome. They quantify missing assignments, with no allowance for sampling error.

The lower bound has a simple explanation. Eleven recordings over twelve trials means one was played twice. If both plays elicited flight, averaging them turns seven escapes into six units of response across sounds. Removing two more sounds leaves at least four units across nine sounds. Two predator escapes can contribute at most two units across eight sounds. The difference is at least 4/9 − 2/8 = 7/36. The wider outcome of looking or running has no such guaranteed direction.

## The economics of hearing a warning

An alarm first given near contested food could still draw a powerful response elsewhere. This makes a simple story in which listeners always discount that kind of sound hard to sustain. The [caller observations](CAPFOOD.md) also show why it matters whether a listener looks or leaves. Leaving can open a place for a rival, though another holder may still block entry.

The predator trials took place in 2005–06 and the apparent false alarm trials in 2010–12. Caller composition differed. Predator models may elicit distinctive calls, and timing between calls could convey urgency. The acoustic analysis found weaker classification after accounting for callers, on a smaller sample. None of these comparisons demonstrates deliberate deception.

For a landing where a catch is divided, a useful question is whether a person who answers a warning can reclaim a share. A recognised claim could lower the cost of leaving and change how much advantage a rival gains by sounding a false alarm. A direct comparison would replay the same recordings with and without a contested resource and record who retained access afterwards. These primate trials leave that joint history open.

## Reproduce

Run `sh replay_capsound.sh` here with Python 3, uv, curl and Lean 4.36.0. The [replay](replay_capsound.sh) checks the source image hash. [Tests](test_capsound.py) recover the bar heights, check both published tests and independently enumerate trial partitions. Recording counts come from the Methods. [Code](capsound.py), [exact output](capsound.txt) and [Lean arithmetic](CapSound.lean) cover the stated margins. The proof assumes the bound on losses when two sounds are removed.
