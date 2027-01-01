import Std

namespace OddsDirection

-- Positive rational estimates a/b and c/d. Compare the larger ratio
-- to the smaller at a multiplicative threshold p/q by cross products.
def factor (a b c d p q : Nat) : Prop :=
  a*d*q ≥ c*b*p ∨ c*b*q ≥ a*d*p

theorem invert (a b c d p q : Nat) :
    factor a b c d p q ↔ factor b a d c p q := by
  unfold factor
  rw [Nat.mul_comm b c, Nat.mul_comm d a, or_comm]

-- For positive denominators, |a/b - c/d| >= p/q.
def gap (a b c d p q : Nat) : Prop :=
  a*d*q ≥ c*b*q + b*d*p ∨ c*b*q ≥ a*d*q + b*d*p

theorem ssri : ¬ gap 31 100 121 100 128 100 ∧
    gap 100 31 100 121 128 100 := by
  unfold gap
  decide

#print axioms invert
#print axioms ssri
end OddsDirection
