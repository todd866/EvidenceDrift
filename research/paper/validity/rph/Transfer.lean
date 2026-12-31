namespace Transfer

-- Totals, never individual data. A shared partition must add up.
theorem incompatible (n a b : Nat) (h : n = a+b) :
    ¬ (n = 211504 ∧ a = 141494 ∧ b = 79123) := by omega

theorem unaccounted (other : Nat) (h : 55638 + 14086 + other = 79123) :
    other = 9399 := by omega

-- One discharge and one admission are unallocated. Each provider lacks one outcome.
theorem disposition (s e : Nat) (hs : 26 ≤ s) (he : 72 ≤ e)
    (total : s + e = 99) :
    (s = 26 ∧ e = 73) ∨ (s = 27 ∧ e = 72) := by omega

-- Exact crude RR bounds in hundredths, comparing ED with surgery.
theorem robust (s e : Nat) (hs : 26 ≤ s) (he : 72 ≤ e)
    (total : s + e = 99) :
    231 * (130*s) < 100 * (113*e) ∧ 100 * (113*e) < 245 * (130*s) := by
  omega

-- At 40% baseline, multiplying a probability by 3.641 exceeds one.
theorem probabilityCeiling : 3641 * 40 > 1000 * 100 := by decide

end Transfer
