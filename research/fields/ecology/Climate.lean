import Std
namespace ClimateRanks

-- Integer half-points. Each of five replacements changes at most
-- 59 comparisons by two half-points each. The midpoint is 6254.
theorem direction (old newScore : Int)
    (lo : old - 2*5*59 ≤ newScore) (hi : newScore ≤ old + 2*5*59)
    (cases : old ≤ 2*2689 ∨ 2*4423 ≤ old) :
    (old < 6254 ∧ newScore < 6254) ∨ (6254 < old ∧ 6254 < newScore) := by
  omega
end ClimateRanks
