-- Proportional forces for a shared positive determinant, gap one,
-- travel four and identical series compliance s at both patches.
theorem firstLess (a b c s : Int) :
    4*(b+s)-3*c < 3*(a+s)-4*c ↔ 4*b+c+s < 3*a := by omega

theorem padBias (a b c s : Int) (h : 0 ≤ s)
    (ahead : 3*a < 4*b+c) :
    3*(a+s)-4*c < 4*(b+s)-3*c := by omega

-- Site 26 central settings, coefficients times 100000,
-- with a conservative one-unit rounding allowance.
theorem switch (a b c d e f : Int)
    (ha : 305241 ≤ a) (hb : b ≤ 223128) (hc : c ≤ -20596)
    (hd : d ≤ 192257) (he : 153261 ≤ e) (hf : 1286 ≤ f) :
    4*b-3*c < 3*a-4*c ∧ 4*e-3*f > 3*d-4*f := by omega
