import Std
namespace Worlds

-- x = C + S + P - E - H - L. A target row has x = 3.
theorem perRow (x : Int) (target : Bool) (h : target = true → x = 3) :
    6 * (if target then 1 else 0 : Int) ≤ x * (x - 1) := by
  cases target with
  | true => rw [h rfl]; decide
  | false =>
    simp only [Bool.false_eq_true, ite_false, Int.mul_zero]
    by_cases hx : x ≤ 0
    · exact Int.mul_nonneg_of_nonpos_of_nonpos hx (by omega)
    · exact Int.mul_nonneg (by omega) (by omega)

theorem ceilingCount (n total : Int) (h : 6*n ≤ total)
    (margin : total = 2*((30+28+43+47+40+66+14+16+18) -
                         (19+18+20+27+27+37+22+26+37))) : n ≤ 23 := by
  omega
end Worlds
