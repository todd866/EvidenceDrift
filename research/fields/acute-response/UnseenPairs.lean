import Std

namespace UnseenPairs

-- Doubled rank credit: strict win 2, tie 1, loss 0.
-- Partition 40*52 pairs into 7*8 outside the matched discovery
-- classes, and 2024 pairs touching at least one matched record.
theorem residual (whole fresh touched : Nat)
    (partition : whole = fresh + touched)
    (ceiling : touched ≤ 2 * 2024) :
    whole ≤ fresh + 4048 := by omega

-- Half-unit endpoints included for rounding to three decimal places.
theorem rounded990 (whole fresh touched : Nat)
    (partition : whole = fresh + touched)
    (ceiling : touched ≤ 2 * 2024)
    (lower : 1979 * 4160 ≤ 2000 * whole) :
    69 ≤ fresh := by omega

theorem rounded1000 (whole fresh touched : Nat)
    (partition : whole = fresh + touched)
    (ceiling : touched ≤ 2 * 2024)
    (lower : 1999 * 4160 ≤ 2000 * whole) :
    110 ≤ fresh := by omega

-- A finite witness at the level of pair totals. The note gives a score ordering.
example : 1913 * 4160 ≤ 2000 * (0 + 3980) ∧
          2000 * (0 + 3980) ≤ 1915 * 4160 ∧ 3980 ≤ 4048 := by decide
end UnseenPairs

#print axioms UnseenPairs.rounded990
#print axioms UnseenPairs.rounded1000
