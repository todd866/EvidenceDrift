-- Strain scaled by 100000. Inputs bound rank 9 (base ever),
-- 8 (projected ever) and 5 (both concurrent readings).
theorem extent_window (base9 proj8 base5 proj5 threshold : Nat)
    (a : base9 ≥ 1201) (b : proj8 ≤ 1169) (c : base5 ≤ 1169)
    (d : proj5 ≥ 1201) (lo : 1170 ≤ threshold) (hi : threshold ≤ 1200) :
    threshold < base9 ∧ proj8 ≤ threshold ∧ base5 ≤ threshold ∧
    threshold < proj5 := by omega
