import Std
namespace Hmcr

-- If x is the intersection with a narrower event list, at least
-- these many questionnaire cases are absent from that list.
theorem missing (x y : Nat) (hx : x ≤ 14) (hy : y ≤ 11) :
    (17 - x) + (19 - y) ≥ 11 := by omega

-- Even the upper rounding boundaries for .76 and 1.29
-- cannot have product one. Units are thousandths.
theorem reciprocal (a b : Nat) (ha : a ≤ 765) (hb : b ≤ 1295) :
    a * b < 1000 * 1000 := by
  exact Nat.lt_of_le_of_lt (Nat.mul_le_mul ha hb) (by decide)
end Hmcr
