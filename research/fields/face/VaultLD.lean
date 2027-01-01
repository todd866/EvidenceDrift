namespace VaultLD
-- One missing pair of markers, then 32 panels with zero variance.
theorem coverage : 19*26 - 26 - 32 = 436 ∧ 436 - 213 = 223 := by decide
-- Across the measured pairs a missing panel cannot change the comparison.
theorem high (missing : Nat) (h : missing ≤ 1) :
    18 + missing < 26 := by omega
-- Minimum and maximum r² in millionths from the direct counts.
theorem separation : 196162 < 200000 ∧ 900000 < 917643 ∧ 809310 < 917643 := by decide
end VaultLD
