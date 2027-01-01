import Std
namespace PfsMix

-- Synthetic completions of the review's four margins, using integer counts.
-- Columns are statin and comparison. Denominators in stratum A are
-- 143 and 286, and in B are 77 and 462, throughout the family.
def a (k : Int) := 114 + k
def b (k : Int) := 228 + 4*k
def c (k : Int) := 33 - k
def d (k : Int) := 198 - 4*k

theorem feasible (k : Int) (h : -6 ≤ k ∧ k ≤ 6) :
    0 < a k ∧ a k < 143 ∧ 0 < b k ∧ b k < 286 ∧
    0 < c k ∧ c k < 77 ∧ 0 < d k ∧ d k < 462 := by
  unfold a b c d
  omega

theorem sameMargins (k : Int) :
    a k + c k = 147 ∧ b k + d k = 426 ∧
    143 + 77 = (220 : Int) ∧ 286 + 462 = (748 : Int) ∧
    147 * 748 > (426 : Int) * 220 := by
  unfold a b c d
  omega

-- Scale differences in response rates to the comparison denominators.
-- Both stratum differences have the opposite sign to k.
theorem conditional (k : Int) :
    2*a k - b k = -2*k ∧ 6*c k - d k = -2*k := by
  unfold a b c d
  omega

-- Any positive common standardisation weights preserve the conditional sign.
-- u and v here already absorb the two positive denominators.
theorem negative (k u v : Int) (hk : 0 < k) (hu : 0 < u) (hv : 0 < v) :
    u * (2*a k - b k) + v * (6*c k - d k) < 0 := by
  rw [(conditional k).1, (conditional k).2, ← Int.add_mul]
  exact Int.mul_neg_of_pos_of_neg (by omega) (by omega)
#print axioms feasible
#print axioms sameMargins
#print axioms conditional
#print axioms negative
end PfsMix
