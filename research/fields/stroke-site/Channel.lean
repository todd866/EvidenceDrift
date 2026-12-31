import Std

namespace StrokeSite

-- x,y are positive-screen counts and u,v negative-screen counts in A,B.
-- a,b are common integer weights for recording a diagnosis given +,-.
-- c,d are corresponding weights for no diagnosis. No division required.
theorem channel_bound (x y u v a b c d : Nat) (h : y*u ≤ x*v) :
    ((a*x+b*u)*(c*y+d*v))*(y*u) ≤ ((a*y+b*v)*(c*x+d*u))*(x*v) := by
  have pos : (a*x+b*u)*y ≤ (a*y+b*v)*x := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_assoc b, Nat.mul_assoc b,
        Nat.mul_comm u y, Nat.mul_comm v x]
    apply Nat.add_le_add _ (Nat.mul_le_mul_left b h)
    apply Nat.le_of_eq; ac_rfl
  have neg : (c*y+d*v)*u ≤ (c*x+d*u)*v := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_assoc c, Nat.mul_assoc c]
    apply Nat.add_le_add (Nat.mul_le_mul_left c h)
    apply Nat.le_of_eq; ac_rfl
  calc
    _ = ((a*x+b*u)*y)*((c*y+d*v)*u) := by ac_rfl
    _ ≤ ((a*y+b*v)*x)*((c*x+d*u)*v) := Nat.mul_le_mul pos neg
    _ = _ := by ac_rfl

example : 196 < (626 : Nat) := by decide
example : 9 ≤ (9 : Nat) ∧ 9 ≥ (9 : Nat) := by decide
end StrokeSite
