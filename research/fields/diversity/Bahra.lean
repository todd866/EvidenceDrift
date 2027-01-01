namespace Bahra

-- Relative proximity and being outside a typical radius are compatible.
-- Distances scaled by 1000, with one unit allowed for rounding.
theorem distinct (red ubaid radius : Nat)
    (r : 3442 ≤ red ∧ red ≤ 3444)
    (u : 4241 ≤ ubaid) (h : radius ≤ 3400) :
    radius < red ∧ red < ubaid := by omega

-- Changing distance conventions can reverse the nearest reference.
theorem reversal (a b c d : Nat)
    (h : a ≤ 2993 ∧ 5469 ≤ b ∧ 1793 ≤ c ∧ d ≤ 1585) :
    a < b ∧ d < c := by omega

end Bahra
