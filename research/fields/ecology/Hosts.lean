import Std
namespace Hosts

-- a counts wide to narrow and b narrow to wide.
-- The expansion from pair counting is checked separately in Python.
def score (a b : Int) := 93 - 11*a - 23*b + a*b

theorem bounds : ∀ i : Fin 10, ∀ j : Fin 4,
    let s := score i.val j.val;
    -48 ≤ s ∧ s ≤ 93 ∧ (i.val+j.val ≤ 5 → 0 < s) ∧
    (i.val+j.val ≤ 6 → 0 ≤ s) := by decide

theorem witnesses : score 0 0 = 93 ∧ score 9 3 = -48 ∧
    score 3 3 = 0 ∧ score 4 3 < 0 := by decide
end Hosts
