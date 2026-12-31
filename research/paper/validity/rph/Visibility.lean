import Std
namespace Visibility

-- A contrast among posters can have the opposite sign from the full frame.
-- Rates are compared as cross-products with positive denominators.
theorem registry :
    8 * 488 > 12 * 86 ∧ 8 * 53 < 12 * 38 ∧
    3 * 488 > 4 * 86 ∧ 3 * 11 < 4 * 19 := by decide

-- If 8 of 86 vs 12 of 488 have visible results, how many extra outcomes
-- in each group would erase the first group's strict lead?
theorem tipping (i o : Nat) :
    (8+i)*488 ≤ (12+o)*86 ↔ 1436 + 244*i ≤ 43*o := by omega

theorem minimum (o : Nat) : 8*488 ≤ (12+o)*86 ↔ 34 ≤ o := by omega
end Visibility
