# Did carnivores have access to a shell midden at Klasies River?

[Who could use the water after people arrived?](WATERHOLE.md)

[Giant buffalo, other large ungulates and seals in the same sequence](GIANTPREY.md)

> **Working note · open for review.** AI-assisted comparison of the 2026 article, Tables 2 and 8 and Figure 5. [Suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Klasies%20denominators). Layer-level scoring denominators and excavation volumes would help resolve the remaining questions.

**The shell-rich layer contains 95 tooth-marked remains alongside 108 percussion-marked and 60 cut-marked remains.** In the middle phase of the sequence, the proportion bearing tooth marks rises toward Shell Midden One under every allocation of the 83 specimens absent from the phase denominator, assuming the scored sample is a subset of the analysed one. The marks may overlap. The figure cannot tell us whether humans and carnivores touched the same fragments.

A coastal community might return frequently to a productive shore while leaving refuse accessible overnight. Another group could visit seasonally, with carnivores using the cave during long absences. Carnivores could also bring prey into the shelter independently. These histories differ in how people organised protection and shared access. Even if inland predators pushed families toward the coast, coastal camps could still attract scavengers. No encounter rate, predator size or direct threat to people can be read from these counts.

## Place and time

The [2026 vertebrate study](https://doi.org/10.1007/s12520-026-02470-0) concerns the Witness Baulk in Cave 1, South Africa. I use stratigraphic order. [Table 1](https://link.springer.com/article/10.1007/s12520-026-02470-0/tables/1) lists several dates near 106–110 thousand years for BOSTHREE. These do not individually date the overlying midden. The [shellfish comparison](https://doi.org/10.1016/j.jasrep.2024.104667) places its highest Klasies shell density in Shell Midden One during MIS 5c–d. I link the layer names only. I have no common excavation volume for the two studies.

The [seasonal samples](SEASONS.md) use broader groupings. Both SASL and SASU here fall under MSA II Lower. Equating SASU with MSA II Upper would attach a different harvest record to these bones.

## Which differences survive the denominator choices?

[Table 2](https://link.springer.com/article/10.1007/s12520-026-02470-0/tables/2) counts analysed specimens. [Table 8](https://link.springer.com/article/10.1007/s12520-026-02470-0/tables/8) gives smaller denominators for bone surface marks. I use the latter for observed rates. For the final column, suppose all differences represent unscored specimens and let each have either outcome.

| Phase | Analysed | Surface denominator | Tooth marks | Observed | Across all analysed |
|---|---:|---:|---:|---:|---:|
| MSA I | 1,048 | 1,032 | 53 | 5.14% | 5.06–6.58% |
| SASL | 2,970 | 2,887 | 383 | 13.27% | 12.90–15.69% |
| SASU | 822 | 748 | 44 | 5.88% | 5.35–14.36% |

The middle phase exceeds the earliest even under opposite extreme assignments. The later decline could reverse if at least 63 of the 74 additional SASU specimens had tooth marks and none of the 83 additional SASL specimens did. These bounds do not address fragmentation, different excavation practices, differential survival or dependence between fragments of one bone.

The SASL tooth count adds to 383 both by specimen category and by layer. Table 8 gives 12.3% beside it. Division by 2,887 gives 13.27%. Likewise 480/4,667 gives 10.29% against 10.7% printed. The raw counts recover all four reported phase comparisons checked here. Pearson statistics round to 50.830 for tooth marks and 3.845 for percussion between MSA I and SASL, 10.522 for cuts between SASL and SASU and 1.503 for cuts between MSA I and SASL. These are arithmetic checks. The sampling design limits inference from fragment-level significance.

## Within the middle phase

I read the counts manually from [Figure 5](https://link.springer.com/article/10.1007/s12520-026-02470-0/figures/5). All four mark series sum to the corresponding phase counts. For each layer the smallest possible scoring denominator is its analysed count minus 83. The largest is its analysed count.

| Layer | Tooth marks | Analysed | Possible scored rate |
|---|---:|---:|---:|
| BOSTHREE | 160 | 1,374 | 11.64–12.39% |
| BOSONE and BOSTWO | 128 | 957 | 13.38–14.65% |
| Shell Midden One | 95 | 639 | 14.87–17.09% |

The ranges are disjoint. The ordering holds for all 3,570 nonnegative splits of 83. It describes proportions of scored fragments even as the absolute count falls.

A separate question concerns the plotted heights. I read BOSTHREE's 234 cuts between 15% and 16%, and 277 percussion marks between 20% and 21%. Those bands imply denominators 1,463–1,560 and 1,320–1,385 respectively. They cannot share one denominator and the first exceeds the analysed count. This check depends on the visual reading. The layer calculation above uses labels alone.

## Why bone density cannot settle occupancy here

The [journal PDF](https://link.springer.com/content/pdf/10.1007/s12520-026-02470-0.pdf) on pages 7 and 11 also carries the conflicting volume entries and the SASL percentage. Table 2 gives two possible volume measures. For HHH plus its base, 7,000 ml converts to 0.007 cubic metres while the separate volume column says 0.59. With 4,155 g of bone, those yield **593.57 versus 7.04 kg per cubic metre**. This changes the layer from highest to lowest of the five. The pooled alternatives are 93.05 versus 583.67.

Across every layer and the total, truncating grams divided by millilitres to two decimal places reproduces the column headed cubic metres. This numerical pattern suggests checking the source calculations. It cannot establish how the columns were produced or whether they use the same excavation boundaries. I would withhold the density ranking until the excavated volumes and recovery areas can be reconciled. The mark comparisons above do not use either volume column.

## Replay

From this directory, the [script](krmprey.py) checks hashes of the parsed tables and the figure, reads the tables and checks the manually entered figure labels against phase sums. The [aggregate output](krmprey.txt) uses zero-based phase and mark indices in table order. The PDF and plot heights were checked manually.

```sh
set -eu
python3 krmprey.py > /tmp/krmprey.out
diff -u krmprey.txt /tmp/krmprey.out
python3 -m unittest test_krmprey
lean +leanprover/lean4:v4.36.0 KrmPrey.lean
```

[Tests](test_krmprey.py) enumerate allocations and check rates, Pearson arithmetic and plot intervals. [Lean](KrmPrey.lean) checks conditional inequalities for the phase comparison, reversal threshold, layer ordering and plotted bands. It cannot determine why denominators differ or which animals made the marks.
