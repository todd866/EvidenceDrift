import Std
namespace CTIReturn
-- With no additional control events, nine more cases in the programme
-- among those with incomplete histories suffice for a crude reversal.
theorem tipping (a b : Nat) (ha : a ≤ 19) (hb : b ≤ 14) :
    (3+a)*73 > (11+b)*77 ↔ a ≥ b+9 ∧ (b ≤ 7 ∨ a ≥ b+10) := by omega

-- Summed squares for fixed total fall when two positive counts differing
-- by at least two are moved one night toward one another.
theorem balance (x y : Nat) (h : y ≥ x+2) :
    (x+1)*(x+1)+(y-1)*(y-1) < x*x+y*y := by
  obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le h
  rw [hk, show x+2+k-1 = x+1+k by omega]
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  omega

theorem impossible : 28 < 78 ∧ 78 < 102 := by decide
end CTIReturn
