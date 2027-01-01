# What could a receiver learn from a gift to someone else?

> **Working reanalysis · open for review.** AI-assisted analysis of aggregate patterns in published experiments. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Receiver%20changes). The predictive checks are exploratory.

A crew shares its catch with another family. Should you lend that crew a boat? The first question is whether watching the distribution helps you anticipate how the crew will treat you. A second question is how much to commit yourself. The answers can come apart.

**An earlier gift to charity helped predict the partner's subsequent transfer in 10 of 12 held-out sessions under each matching rule.** Using the receiver's own contribution to predict that transfer increased overall prediction error under both rules. The visible gift carried information that a simple forecast could use. We cannot infer what the receiver expected from how much they gave.

## What was visible at the time?

In [Barclay and Barker, studies 3 and 4](https://doi.org/10.1016/j.jenvp.2020.101441), 36 receivers faced both visible random assignment and visible partner choice. They saw how much two candidates had donated to an environmental charity. In the next exchange each side could give the other up to 10 lab dollars, doubled on receipt. Participants learned the exchange outcomes only after completing their decisions. See the [instructions and design](https://osf.io/download/5ef2c3c176ebd8028dcd8e14/), pages 30–33 and article section 4.1.2. Receivers could respond to prior generosity or anticipate cooperation. They could not have been repaying a transfer they had already observed in this exchange.

For each condition, set aside one nine-person session, fit a straight line with an intercept on the other 33 receivers and predict the three unseen partner transfers. Repeat for all 12 sessions. The comparison forecast uses only the training mean. All errors are root mean squared errors pooled over 36 predictions in lab dollars before doubling. The forecasts use raw values without clipping.

| Matching rule | Mean alone | Use partner's charity gift | Use receiver's own contribution |
|---|---:|---:|---:|
| Random assignment with donations visible | 3.548 | 3.065 | 3.687 |
| Choice with donations visible | 4.028 | 3.793 | 4.119 |

These are separate one-variable forecasts. Even under random assignment, the charity gift helped. This matters because selecting unusually generous donors could itself change the observed association. Persistent generosity, shared preferences or the particular recruitment setting could explain predictive value. The comparison leaves open whether the donation was intended as a message. The sessions come from the same two studies. This is a check on prediction within that setting.

## Which receivers changed their behaviour?

Subtract visible random assignment from visible choice for each receiver, regardless of condition order. The partner changed between conditions. The first column describes the charity gift of the partner who actually entered the exchange.

| Partner's charity gift under choice | Receiver gave more | Same | Less |
|---|---:|---:|---:|
| Higher | 11 | 10 | 1 |
| Equal | 4 | 1 | 0 |
| Lower | 2 | 3 | 4 |

The average receiver gave 1.22 more, yet only 17 of 36 increased their contribution. Four increased it even when the matched partners gave identical amounts to charity. Choosing, seeing the other candidate's offer and encountering a different partner could all matter.

After subtracting each session's mean change from each variable, the correlation between the change in charity gift and the change in receiver contribution is 0.490. It ranges from 0.376 to 0.553 when omitting one session. The analogous correlation with the partner's transfer is 0.412. The changes in the two sides' transfers correlate at 0.223. Predicting the receiver's change from the gift change reduced pooled error from 2.858 to 2.570 but improved only six sessions.

For an exchangeability reference, permute the three receiver contribution changes within each session, holding gift changes fixed. Of 6¹² equally weighted permutations, 4.79% give at least as large an absolute centred cross product. The [full results](receiverchange.txt) show nine related comparisons. This is an unadjusted descriptive reference. Partner selection, interactions within sessions and shared incentives could violate exchangeability. The design did not randomly assign gift amounts.

## Why the return to attention is uncertain

When choice came before visible random assignment, the choice balance averaged 1.61 higher. In the reverse order it averaged 1.28 lower. Both halves gave more under choice. The partner transfers differed much more between halves. With six sessions per order grouping, this split could reflect chance or session composition. The pooled difference of 0.17 in [the earlier accounting](PARTNERGAIN.md) obscures this variation.

For a coastal economy, seeing whom a crew feeds might reduce uncertainty about the crew. Contributing to it could buy future access, express an obligation or help make the next trip possible. The experiment gives us evidence about information and transfers in one exchange. A history of repeated obligations would require observing the next trip and who was invited back.

## Replay

Run `sh replay_receiverchange.sh` here with curl, uv and elan. An optional absolute path to the [archived workbook](https://osf.io/download/5ef2c0936598280273cf493b/) avoids downloading it. The [analysis](receiverchange.py) imports the [source digest and session checks](partnergain.py), normalises Excel date representations, matches receiver roles within session and checks selected donation and transfer pairs against receiver records in both visible conditions. It uses no rankings of rejected candidates, so the earlier discrepancy in reported choice frequencies remains separate.

In the output, 0 denotes the partner's charity gift, 1 the receiver's contribution and 2 the partner's transfer. RK denotes visible random assignment and CK visible choice. The [tests](test_receiverchange.py) cover exact permutation counts, training separation and session centring. [Lean](ReceiverChange.lean) checks the three-person centring identity and balance inequality. [Replay script](replay_receiverchange.sh).
