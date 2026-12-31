import Std
namespace Frontal

-- Undo C = Z - size in hundredths. Each input mean rounded to 0.01
-- contributes up to half a hundredth, four means per restored contrast.
theorem restore (s y c d : Int) :
    (c-s)-(d-y)+(s-y) = c-d := by omega

theorem bounds (male female : Int) (hm : -2 ≤ male ∧ male ≤ 2)
    (hf : -2 ≤ female ∧ female ≤ 2) :
    -10 ≤ -43+35+male ∧ -43+35+male ≤ -6 ∧
    -4 ≤ -56+54+female ∧ -56+54+female ≤ 0 := by omega
end Frontal
