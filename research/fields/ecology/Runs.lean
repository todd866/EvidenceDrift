import Std
namespace Runs

-- A share p/q on kin rank, the remainder on the specified local office.
-- Counts are multiplied through by the two sample sizes and q.
theorem choice (p q : Int) (_hp : 0 ≤ p) (_hq : p ≤ q) :
    (15 * (29*p + 5*(q-p)) > 34 * (p + 10*(q-p)) ↔ 666*p > 265*q) ∧
    (7 * (26*p + 5*(q-p)) > 31 * (p + 4*(q-p)) ↔ 240*p > 89*q) := by
  omega

-- Changing the leadership measure to any code other than dispersed authority.
theorem leadership : 5 * 15 < 10 * 34 ∧ 28 * 15 < 13 * 34 ∧
    26 * 7 > 1 * 31 ∧ 25 * 7 > 5 * 31 := by decide
end Runs
