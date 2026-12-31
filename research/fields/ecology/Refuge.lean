import Std
namespace Refuge

-- p and q are chances on a common integer scale. Counts doubled to
-- represent averaging over a single east or west contact exactly.
theorem access (p q : Nat) (positive : 0 < q)
    (floor : 78 * q ≤ 100 * p) (ceiling : p ≤ q) :
    58*p > 43*q ∧ 34*p < 37*q ∧ 48*p > 37*q ∧ 18*p < 32*q := by
  omega

theorem halfAccess (p q : Nat) (positive : 0 < q) (half : 2*p ≤ q) :
    58*p < 43*q ∧ 48*p < 37*q := by
  omega

end Refuge
