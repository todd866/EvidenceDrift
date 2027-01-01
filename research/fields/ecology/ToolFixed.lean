-- Each supplier has at most 12 opportunities in the first half.
-- For any category the later count covers the excess.
theorem laterCapacity (total early late : Nat)
    (partition : total = early + late) (cap : early ≤ 12) :
    total - 12 ≤ late := by omega

theorem laterRequested (a b c d e f : Nat)
    (ha : 17 - 12 ≤ a) (hb : 9 - 12 ≤ b) (hc : 16 - 12 ≤ c)
    (hd : 17 - 12 ≤ d) (he : 21 - 12 ≤ e) (hf : 18 - 12 ≤ f) :
    29 ≤ a + b + c + d + e + f := by omega
