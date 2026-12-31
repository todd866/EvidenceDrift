namespace Nordic

-- Highest recorded criterion only. No fallback or reassessment.
theorem partition :
    68+68+9+1+111 = 257 ∧ 257+76 = 333 ∧
    257-2 = 255 ∧ 324-(76-7) = 255 ∧ 324-76 = 248 := by decide

-- One decimal percent, both ties admitted.
def showRate (a n k : Nat) : Prop :=
  (2*k-1)*n ≤ 2000*a ∧ 2000*a ≤ (2*k+1)*n

-- If every deleted record can instead be rescued by an unrecorded rule,
-- s severe and b other net losses cannot yield the quoted 77.4%.
theorem retained (s b : Nat) (hs : s ≤ 2) (hb : b ≤ 255) :
    ¬ showRate (1462-b) (1802-b-s) 774 := by
  unfold showRate
  omega

-- With all 324 other calls removed, invert the displayed increase.
theorem all_mechanism (s : Nat) (h : s ≤ 9) :
    (showRate s 384 21 ∧ showRate 1138 (1802-324-s) 774) ↔ s = 8 := by
  unfold showRate
  omega

-- At p = 1/5, score statistic squared is (5a-n)^2/(4n).
-- Compare with z = 1.96 = 49/25. A zero count excludes that value
-- from the two-sided Wilson interval exactly from n=16 onwards.
theorem zero (n : Nat) :
    625*n > 4*2401 ↔ n ≥ 16 := by omega

theorem sparse : 625*(5*4-8)^2 > 4*8*2401 := by decide
end Nordic
