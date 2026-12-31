import Std
namespace Wallacea

-- Within one fixed assignment, a reallocated share counts on both sides.
theorem transfer (localShare other moved : Int) :
    (other - moved < localShare + moved) ↔ other - localShare < 2*moved := by
  omega

-- Per-target upper bounds also bound every joint choice, including
-- choices constrained to use the same reference scheme in all targets.
theorem envelope (pairs : List (Int × Int)) (h : ∀ p ∈ pairs, p.1 ≤ p.2) :
    (pairs.map Prod.fst).sum ≤ (pairs.map Prod.snd).sum := by
  induction pairs with
  | nil => simp
  | cons p tail ih =>
    have step := h p (by simp)
    have rest := ih (fun q hq => h q (by simp [hq]))
    simp only [List.map_cons, List.sum_cons]
    omega
end Wallacea
