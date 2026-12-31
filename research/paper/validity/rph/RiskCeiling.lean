namespace RiskCeiling

-- A difference is added to a baseline. Clipping just the difference at
-- the full scale can leave the resulting event probability above one.
theorem feasible (b d : Nat) (h : b ≤ 1000) :
    b + d ≤ 1000 ↔ d ≤ 1000 - b := by omega

theorem capSum (b d : Nat) (h : b ≤ 1000) :
    min 1000 (b+d) = b + min (1000-b) d := by omega

theorem excessive (b d : Nat) (positive : 0 < b) (large : 1000 ≤ d) :
    1000 < b + min 1000 d := by omega

theorem annexExamples : 1000 < 500 + 585 ∧ 1000 < 300 + 1000 := by decide

end RiskCeiling
