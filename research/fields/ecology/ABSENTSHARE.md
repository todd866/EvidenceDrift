# Which claims on a catch survived a day ashore?

> **Working reanalysis · open for review.** AI-assisted reconstruction of [Alvard and Nolin (2002), pp. 540–544](https://bec.ucla.edu/wp-content/uploads/sites/108/archive/papers/AlvardPaper1.pdf#page=8). [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Lamalera%20claims). The estimates describe the first division of the catch in Lamalera, Indonesia.

**People could be owed part of a catch even when they did not sail.** The authors explicitly describe corporate and craft claims that continued if the claimant's boat went out. Together these categories accounted for an estimated 14,918 kg, or 37.2% of the reported big-game harvest in the 1999 study period. The study does not say how much of that weight went to people who stayed ashore.

A sailmaker could also be a crew member and hold a hereditary share. All three claims could be paid on one catch. Staying ashore would cost that person the crew share while leaving the other two claims intact if the boat caught suitable prey. A different claim linked two clans to the use of the village site, payable from sperm whales alone. The paper describes these divisions at the beach, before [later transfers between households](BOATLEDGER.md).

## How the prey mix changed the division

Observers sampled individual portions. The authors estimated weights from animal size, the division among participating boats and the claimants for each portion. I subtracted the sperm whale estimates on pp. 542–543 from the reported totals to recover the rest, including rays and other cetaceans.

| Catch | Estimated kg | Kg due for crew service | Remaining kg | Crew service fraction |
|---|---:|---:|---:|---:|
| Three sperm whales | 20,514 | 8,345 | 12,169 | 40.7% |
| Remaining catch | 19,589 | 14,186 | 5,403 | 72.4% |
| Combined | 40,103 | 22,531 | 17,572 | 56.2% |

The published categories outside crew service are corporate (10,887 kg), craft (4,031 kg) and site rights (2,652 kg). Their sum falls 2 kg short of the residual above. The three individual whale estimates also sum to 2 kg less than the printed whale total. I used the printed totals for the fractions and the individual estimates for size sensitivity. These small differences do not establish which entries were rounded.

The paper attributes 25,104 kg to crew members across roles, including 2,573 kg beyond crew service. Footnote 17 says the aggregate estimate includes 1,304 kg under a rotating claim with unidentified owners. Using 57,722 hunter-hours, the rate is 0.390 kg/h for service alone, 0.435 including the extra claims and 0.412 if the rotating amount is removed from the aggregate. None measures what the same person would lose by sitting out one hunt. If their absence prevented the boat from launching, even a continuing right might pay nothing.

## A more productive season can reduce the crew fraction

Keep the recorded catch and give each additional sperm whale the observed pooled crew fraction of 8,345/20,514. The first whole kilogram of extra catch that puts crew service below half of all mass is **26,603 kg**. This is an arithmetic threshold in estimated quantities. Biological precision is much lower.

| Extra sperm whales | Range of crew fractions | Ordered size combinations below half |
|---:|---:|---:|
| 3 | 50.47–51.28% | 0 of 27 |
| 4 | 49.40–50.27% | 61 of 81 |
| 5 | 48.54–49.44% | 243 of 243 |

Each extra animal takes one of the three reported sizes by allocated mass, 6,178, 6,536 or 7,798 kg. The counts enumerate sequences without assigning probabilities. Four extra animals of the mean size bring crew service up from 22,531 to about 33,658 kg while its fraction falls to 49.90%. The authors also explore a much richer season based on earlier years. Here the question is which claims grow fastest.

The threshold depends on the rules. In a separate scenario, apply a changed crew fraction to **all** sperm whales at a mean size of 6,838 kg. A two percentage point reduction moves the first season below half from seven total animals to six. A two point increase moves it to nine. These exercises hold other prey fixed and ignore changes in effort, participating boats, size-dependent allocations and who takes each role. Crossing half confers no automatic political authority.

## What leaving costs

The [capuchin studies](CAPSTAY.md) ask when a listener moves away from food. In Lamalera, an asset or a recognised role can preserve a claim across a much longer absence. The evidence concerns absence from the hunt. Whether someone could walk away during division and collect later is still open. [Support for a missing crew member](CREWCALENDAR.md) through a later gift is a further possibility.

For an ancient coast, people controlling access to a landing, people maintaining boats and people going to sea could depend on each other even when a successful catch left little durable evidence of their agreements. A concentration of whale remains could occur alongside rising returns to sea work and a growing fraction owed on other grounds. Bones alone cannot distinguish payment for labour, recognised rights, discretionary generosity or who ultimately ate. Lamalera supplies a documented example of overlapping claims. Projecting its specific institutions back 100,000 years would require separate evidence.

## Reproduce

Run `sh replay_absentshare.sh` here with Python 3, uv, curl and Lean 4.36.0. The [replay](replay_absentshare.sh) verifies the manuscript hash. [Tests](test_absentshare.py) check the printed numbers on the source pages, the accounting gaps and the sequence counts by an independent combinatorial calculation. The assignment of numbers to categories was read manually. [Code](absentshare.py) and [output](absentshare.txt) give the scenarios. [Lean](AbsentShare.lean) checks the kilogram threshold and the bounds for three and five added animals under the fixed fraction.
