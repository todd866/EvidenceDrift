import Std
namespace VortPool
-- Contrast in hundredths of an SDS point. Negative favours higher dose.
def mix (a b : Int) := -101*a + 109*b

theorem switch (a b : Int) : mix a b < 0 ↔ 109*(a+b) < 210*a := by
  unfold mix
  omega

-- Allow one hundredth on each difference for rounding of two inputs.
theorem equalWeights (x y : Int)
    (hx : -102 ≤ x ∧ x ≤ -100) (hy : 108 ≤ y ∧ y ≤ 110) :
    6 ≤ x+y ∧ x+y ≤ 10 := by omega

theorem lowerDosePair (a b c : Nat) (h : 0 < a+b+c) :
    0 < 160*a + 43*b + 192*c := by omega

theorem upperDosePair (a b : Nat) (h : 0 < a+b) :
    0 < 68*a + 83*b := by omega
end VortPool
