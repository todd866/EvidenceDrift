import Std

namespace BrowGrowth

-- Adults exceeding every first-molar observation in three collections.
theorem spread (a b c : Nat) (ha : a ≤ 4) (hb : b ≤ 3) (hc : c ≤ 2)
    (h : 5 ≤ a + b + c) :
    ((0 < a ∧ 0 < b) ∨ (0 < a ∧ 0 < c) ∨ (0 < b ∧ 0 < c)) ∧
    (4 < 2*a ∨ 3 < 2*b ∨ 2 < 2*c) := by
  omega

-- Conditional arithmetic only, units of hundredths squared.
theorem budget :
    (3500-1515)^2 + (8000-1515)^2 + (4500-1515)^2 + (2800-1515)^2 +
    7*(1505-720)^2 > (46*1135^2 : Nat) := by decide

end BrowGrowth
