import Std
-- Each intermediate valve makes at least one wide pair with the extremes.
theorem shell_extremes (young middle old gap : Nat)
    (wide : young + 2 * gap ≤ old) :
    young + gap ≤ middle ∨ middle + gap ≤ old := by omega

-- Median and oldest alone give one qualifying pair per lower-half valve.
theorem shell_median (x median oldest : Nat)
    (low : x ≤ median) (m : median ≤ 54) (old : 1448 ≤ oldest) :
    x + 1160 ≤ oldest := by omega
