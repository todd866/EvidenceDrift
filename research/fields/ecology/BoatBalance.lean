-- All masses use a common unit. The signal is the contribution of
-- genuine ties above the background rate. Both directions have the
-- same multiplier, so the mutual share is unchanged by rescaling.
theorem boatCeiling (signal paired net background scale : Int)
    (nonneg : 0 ≤ background) (margin : 206 * scale ≤ net) (capacity : paired + net ≤ signal)
    (total : signal + background = 3111 * scale) :
    3111 * paired ≤ 2905 * signal := by omega

theorem singleContribution (source target : Int)
    (upper : source ≤ 631) (lower : 1 ≤ target) :
    source - target ≤ 630 := by omega
