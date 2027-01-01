import Std
namespace ChoiceAudit

/-- Contrasts are in hundredths, comparator minus focal arm.
A fractional baseline subtraction uses numerator k and denominator n.
The scaled result is a sum of endpoint and change terms. -/
theorem interpolation (e b k n : Int) :
    n*e - k*b = (n-k)*e + k*(e-b) := by
  rw [Int.sub_mul, Int.mul_sub]
  omega

theorem stable (e b k n : Int) (h₁ : 0 < e) (h₂ : 0 < e-b)
    (hk : 0 ≤ k) (hn : k ≤ n) (pos : 0 < n) : 0 < n*e-k*b := by
  rw [interpolation]
  by_cases h : k = 0
  · subst k
    simpa using Int.mul_pos pos h₁
  · exact Int.add_pos_of_nonneg_of_pos (Int.mul_nonneg (by omega) (by omega))
      (Int.mul_pos (by omega) h₂)

theorem therapyAlone (k n : Int) :
    0 < n*(-389) - k*(-395) ↔ 389*n < 395*k := by omega

theorem relaxation (k n : Int) :
    0 < n*(-440) - k*(-474) ↔ 440*n < 474*k := by omega
end ChoiceAudit
