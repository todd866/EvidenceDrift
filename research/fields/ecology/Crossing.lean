import Std
namespace Crossing

-- Supplementary Table 1, Sites 1 through 17. Intentional and optimal
-- transit days, then number of years used for optimal (all = 15).
def schedules : List (Nat × Nat × Nat) :=
  [(3,1,11),(3,3,6),(4,4,5),(3,3,8),(3,5,7),(2,2,7),(3,5,5),
   (2,2,15),(4,4,8),(3,3,9),(3,6,8),(3,4,8),(3,3,8),(2,2,8),
   (5,2,9),(5,7,6),(3,2,10)]

theorem schedulesChecked :
    schedules.length = 17 ∧
    schedules.all (fun (i,o,y) => 2 ≤ i && i ≤ 5 && 1 ≤ o && o ≤ 7 && 5 ≤ y && y ≤ 15) ∧
    schedules.countP (fun (_,_,y) => y < 15) = 16 ∧
    schedules.countP (fun (i,o,_) => i ≠ o) = 8 := by decide

-- Under one batch of 100 vessels per launch day, even counting both
-- endpoints of 21–28 February cannot produce the reported total.
theorem launchBudget (days years : Nat) (d : days ≤ 8) (y : years ≤ 15) :
    days * years * 100 < 45000 := by
  have := Nat.mul_le_mul d y
  omega

-- Site 8. Four days of drift with no paddling in both scenarios.
-- Allow half a tenth of a percentage point either way for rounding.
theorem timing (selected annual : Nat)
    (s : 8255 ≤ selected ∧ selected ≤ 8265)
    (a : 2505 ≤ annual ∧ annual ≤ 2515) :
    3 * annual < selected ∧ 5740 ≤ selected - annual := by omega

end Crossing
