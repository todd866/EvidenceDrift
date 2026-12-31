import Std
namespace Contests
-- With interior entry, protection raises the threshold by ten hundredths.
-- Twice the integrated surplus in 1/10000 units, cost = 400.
theorem advantage (p : Nat) :
    p*p + 800 < (p+10)*(p+10) ↔ 35 < p := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm p 10]
  omega

-- At outside value 0.50, link q in hundredths, x = (20+q)/200.
theorem gate (q : Nat) : 70 < 20 + q ↔ 50 < q := by omega

-- Bone leading by at most t still fails the clearance rule.
theorem clearance (old new t : Int) (forward : new ≤ old + 4)
    (gain : old ≤ t ∧ t < new) : t - 4 < old := by omega
end Contests
