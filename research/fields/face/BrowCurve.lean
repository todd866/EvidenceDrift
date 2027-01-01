-- Product-limit survival after blocks of 14, 4 and 4 failures,
-- with a single withdrawal between adjacent blocks.
theorem remainingFraction :
    (14 * 9 * 4 : Nat) * 52 = 9 * (28 * 13 * 8) := by decide

theorem finalRisk : (52 - 9 : Nat) = 43 := by decide
