import Std
namespace Margin
-- A true decision rejects the null that device excess risk is at least 10 points.
def MonotoneTest (reject : Nat → Nat → Bool) : Prop :=
  ∀ d s i j, i ≤ d → s ≤ j → reject d s = true → reject i j = true

-- Binomial coefficients via the multiplicative recurrence, for k ≤ n.
def coeff (n : Nat) : Nat → Nat
  | 0 => 1
  | k+1 => coeff n k * (n-k) / (k+1)

-- Numerator at null probabilities 11/100 and 1/100, denominator 100^215.
def mass (d s : Nat) : Nat :=
  coeff 145 d * 11^d * 89^(145-d) * coeff 70 s * 99^(70-s)

def four (reject : Nat → Nat → Bool) : Nat :=
  (if reject 11 1 then mass 11 1 else 0) +
  (if reject 11 2 then mass 11 2 else 0) +
  (if reject 12 1 then mass 12 1 else 0) +
  (if reject 12 2 then mass 12 2 else 0)

theorem fourCells :
    100^215 < 20 * (mass 11 1 + mass 11 2 + mass 12 1 + mass 12 2) := by
  decide

-- Any test with total boundary size ≤ 5% must satisfy this weaker four-cell cap.
theorem cannotReject (reject : Nat → Nat → Bool) (mono : MonotoneTest reject)
    (cap : 20 * four reject ≤ 100^215) (d : Nat) (h : 12 ≤ d) :
    reject d 1 ≠ true := by
  intro r
  have a := mono d 1 11 1 (by omega) (by omega) r
  have b := mono d 1 11 2 (by omega) (by omega) r
  have c := mono d 1 12 1 h (by omega) r
  have e := mono d 1 12 2 h (by omega) r
  simp only [four,a,b,c,e,ite_true] at cap
  exact (Nat.not_lt.mpr cap) fourCells

#print axioms fourCells
#print axioms cannotReject
end Margin
