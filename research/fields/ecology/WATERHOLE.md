# Who could use the water after people arrived?

> **Working reconstruction · open for review.** AI-assisted comparison of published playback results and a scheduling model. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Waterhole%20access). Return times after human visits would be especially useful.

**A group could change which animals had access to a spring long before killing the last local predator.** Four households arriving together leave a long quiet interval. Those same households arriving separately can interrupt much more of the day. The difference matters if animals wait before returning.

Around 100,000 years ago a family deciding whether to leave a productive shore might have cared as much about the next dependable water source as about the distance inland. [Ga-Mohana](SPRINGS.md) makes a wet inland destination credible. A second family could make the journey safer by travelling with them. A chain of occupied water sources might also disperse the game that made the trip worthwhile. The [Klasies River remains](KRMPREY.md) give reason to keep carnivores in the coastal reconstruction too.

I would reconstruct a patchwork of places used at different hours and seasons. Even if people caused most long-run species losses, temporary displacement, coexistence and extinction would have created different opportunities for human travellers. A group that could arrange a safe hour at a spring might have political influence over a route without permanently occupying it.

## What animals did at waterholes

A [dry-season playback experiment in Greater Kruger](https://publish.uwo.ca/~lzanette/papers/Zanette_et_al_2023.pdf) compared human voices, lions, hunting sounds and birds. I joined [Supplementary Tables S1 and S3](https://ars.els-cdn.com/content/image/1-s2.0-S0960982223011697-mmc1.pdf) to compare human voices with lion sounds. The experiment measures immediate responses to cues. The camera-based time to abandonment is a proxy for departure, with no measurement here of the wait before a return.

| Categories | Ran more to people | Shorter median time after people | Both | Median of time ratios |
|---|---:|---:|---:|---:|
| All 19 | 16 | 16 | 14 | 0.48 |
| 14 outside the carnivore categories | 13 | 13 | 12 | 0.44 |
| Hyena, leopard, wild dog and lion | 2 | 2 | 1 | 0.86 |
| At least 20 time bouts per treatment, 12 categories | 11 | 11 | 10 | 0.44 |

Each ratio divides the human median by the lion median within a category. Each category gets one vote. Eight smaller carnivore species form one pooled category included in the first row. The 14 include elephants and warthogs. Counts compare directions, regardless of statistical significance. These are descriptive contrasts, distinct from the paper's fitted community effects. Running and departure have different eligibility rules. Both means both directions in the category, potentially in different bouts.

The difference in coverage is large. Of the four separately tabulated carnivores, only spotted hyena clears 20 bouts in both time conditions. Its medians were 9.4 seconds after people and 24 after lions, with 67 and 64 bouts respectively. Leopard running was 50 percentage points higher after people, yet its median time was 27.5 versus 22 seconds with just 11 and seven time bouts. Dropping one of the four carnivore categories changes the median ratio across the remaining three to anywhere from 0.48 to 1.25. For the other 14 the corresponding range is 0.39 to 0.48.

**The lion row cannot answer whether people displaced lions.** Four human and three lion sound bouts give 35 assignments of treatment labels. Even complete rank separation would give an ordinary doubled exact permutation tail of 2/35, above 0.05, assuming exchangeable bouts without ties. In fact the reported U is 6, exactly halfway across the 12 possible cross-treatment pairs, despite median times of 58.8 and 123 seconds. Hearing another lion also has a different meaning for a lion than for an impala.

A [southern Kenya field study](https://www.sciencedirect.com/science/article/pii/S0006320712004065) is more informative on sustained access. Lions shifted habitat use with seasonal movements of people and livestock. Their access to permanent water declined while access to prey persisted. The same landscape supported coexistence. Herding, contemporary persecution, alternative cover and local rules limit the comparison to ancient foragers. The finding weighs against assuming that lost water access necessarily meant loss of hunting opportunities.

## How much could the timing alone matter?

In a hypothetical repeating day, give four different hours to human use. After each occupied hour the animal waits d additional hours before returning. The wait restarts with each visit. All other hours are equally usable.

| Extra wait | Hours available after four consecutive visits | Hours available with visits six hours apart |
|---|---:|---:|
| 0 | 20 | 20 |
| 1 | 19 | 16 |
| 3 | 17 | 8 |
| 5 | 15 | 0 |

For these waits, consecutive visits exclude 4 + d hours and evenly spaced visits exclude 4(1 + d). Tests enumerate all 10,626 ways to choose four hours, including schedules crossing midnight. The two examples attain the extremes. The delay is invented. Seconds until departure cannot be converted into hours until return. A nocturnal animal, an alternative pool or habituation could change the result entirely.

The politics could run either way. Coordinating visits could preserve long uninterrupted periods for game to return. Spreading visits could deny a dangerous competitor a dependable window. If predators wait longer than prey, staggered visits might allow prey to drink while deterring their hunters. Reverse the waiting times and the same arrangement could cost people food while leaving the danger intact. This is one reason I would model the order of ecological changes before treating inland life as uniformly more dangerous or less desirable.

## Reproduce

From this directory with curl, uv and Lean installed, run

~~~sh
set -eu
uv run --python 3.13 --with pymupdf==1.28.2 python waterhole.py > /tmp/waterhole.out
diff -u waterhole.txt /tmp/waterhole.out
uv run --python 3.13 --with pymupdf==1.28.2 python -m unittest test_waterhole
lean +leanprover/lean4:v4.36.0 Waterhole.lean
~~~

[Source](waterhole.py) · [aggregate results](waterhole.txt) · [tests](test_waterhole.py) · [Lean](Waterhole.lean). The code verifies the supplement digest. The absolute departure of U divided by the product of sample sizes from one half avoids assuming which group the statistic references. The source paper offers bout data on request. I have not refitted its models. Lean checks the resolution inequality, directional overlap bound and difference between the two schedule formulas.
