import Std
namespace HeartMix
-- D is a positive common denominator for pooled standardisation.
def D : Int := 43962912390969

-- Exact integer coefficients for the three stratum risk differences.
def contribution (a b x y : Int) : Int :=
  ((a+b)*D/(748*a))*x - ((a+b)*D/(748*b))*y

theorem exactWeights :
    ∀ p ∈ ([(137,79),(117,163),(51,201)] : List (Int × Int)),
    (p.1+p.2)*D % (748*p.1) = 0 ∧ (p.1+p.2)*D % (748*p.2) = 0 := by
  simp [D]
  <;> decide

def score (k x y : Int) : Int :=
  contribution 137 79 (45-k-x) (21+k-y) +
  contribution 117 163 x y +
  contribution 51 201 k (11-k)

theorem uniqueNonpositive (k x y : Int)
    (hk : 0 ≤ k ∧ k ≤ 11) (hx : 0 ≤ x ∧ x ≤ 45-k)
    (hy : 0 ≤ y ∧ y ≤ 21+k) :
    score k x y ≤ 0 ↔ k = 0 ∧ x = 0 ∧ y = 0 := by
  simp only [score, contribution, D]
  simp +arith
  omega
#print axioms exactWeights
#print axioms uniqueNonpositive
end HeartMix
