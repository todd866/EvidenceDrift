import Std
namespace Paired

-- Integer probability units. If shifts in the two endpoint shares are
-- bounded, they cannot erase a larger signed contrast.
theorem retention (a b x y ca cb : Nat)
    (left : a ≤ x + ca) (right : y ≤ b + cb) (same : x ≤ y) :
    a ≤ b + ca + cb := by omega

-- One reference branch with nonnegative contribution difference.
-- The two descendant groups can each depart by at most e from the
-- representative share h. The coefficient p-q multiplies the floor.
theorem positive_weight (p q h lo x y e : Nat) (pq : q ≤ p)
    (base : lo ≤ h) (hx : h ≤ x + e) (hy : y ≤ h + e) :
    (p-q)*lo + q*y ≤ p*x + (p+q)*e := by
  have a := Nat.mul_le_mul_left (p-q) base
  have b := Nat.mul_le_mul_left p hx
  have c := Nat.mul_le_mul_left q hy
  have d := Nat.mul_le_mul_right h pq
  rw [Nat.sub_mul p q h] at a
  rw [Nat.mul_add] at b c
  rw [Nat.add_mul]
  omega

-- Per branch, attributing an identical share to all histories removes
-- the difference exactly. The common share itself is unrestricted.
theorem arbitrary_common (p q total share : Nat) (same : p+q=total) :
    p*share + q*share = total*share := by rw [← Nat.add_mul, same]
end Paired
