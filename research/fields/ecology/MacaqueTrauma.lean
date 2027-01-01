-- Each term is an unknown number of excluded injuries in young males.
-- Leaving all female records in is the easiest case for erasing the excess.
theorem allSixCost (a b c d e f : Nat)
    (ha : (43-a)*1902 ≤ 144*257)
    (hb : (107-b)*2819 ≤ 203*595)
    (hc : (107-c)*2184 ≤ 195*685)
    (hd : (49-d)*1207 ≤ 79*187)
    (he : (148-e)*2576 ≤ 190*883)
    (hf : (65-f)*3197 ≤ 267*526) :
    277 ≤ a+b+c+d+e+f := by omega

theorem pooledCutoff (n : Nat) :
    (519-n)*13885 ≤ 1078*3133 ↔ 276 ≤ n := by omega
