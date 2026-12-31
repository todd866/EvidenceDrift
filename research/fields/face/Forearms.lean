import Std
namespace Forearms

-- Disjoint groups among affected women. The three right ulnae already
-- exhaust the three affected people if the two tables use the same cases.
theorem shared (both radiusOnly ulnaOnly other : Nat)
    (total : both + radiusOnly + ulnaOnly + other = 3)
    (u : both + ulnaOnly = 3) (r : both + radiusOnly = 1) :
    both = 1 ∧ radiusOnly = 0 := by omega

-- Seven observed cases over any covered denominator in the stated bounds.
theorem order (m f : Nat) (loM : 14 ≤ m) (hiM : m ≤ 17)
    (loF : 15 ≤ f) (hiF : f ≤ 21) :
    29 ≤ m + f ∧ m + f ≤ 38 ∧ 3 * (m + f) < 7 * 24 := by omega
end Forearms
