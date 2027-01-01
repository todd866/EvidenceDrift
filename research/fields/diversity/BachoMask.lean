namespace BachoMask

-- A high overlap conditional on the mask can coexist with a low
-- overlap conditional on all visible marks. Counts are plot columns.
theorem asymmetry (mask marks both : Nat) (m : mask = 537)
    (b : marks = 2025) (i : both = 520) :
    96 * mask < 100 * both ∧ 100 * both < 26 * marks := by omega

-- If two alternative graphs both have maximum absolute residuals
-- rounding to 2.6, a threshold of 3 cannot distinguish them.
-- Scale here is hundredths, allowing either endpoint at a rounding tie.
theorem residuals (a b : Nat)
    (lo : 255 ≤ a) (hi : a ≤ 265) (lo' : 255 ≤ b) (hi' : b ≤ 265) :
    a < 300 ∧ b < 300 ∧ a ≤ b + 10 ∧ b ≤ a + 10 := by omega

end BachoMask
