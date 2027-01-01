import Std

namespace MrBase

-- One point = 60 ticks. The EORTC ceiling is 6000 ticks.
theorem ceiling (xs : List Nat) (h : ∀ x ∈ xs, x ≤ 6000) :
    xs.sum ≤ xs.length * 6000 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    simp at h
    have tail := ih h.2
    simp only [List.sum_cons, List.length_cons]
    omega

-- Lower rounding edges 73.95 and 76.45. Inputs supplied by the checker.
theorem sparing (rest : Nat) (cap : rest ≤ 91 * 6000) :
    361500 + rest < 221 * 4437 := by omega
theorem standard (rest : Nat) (cap : rest ≤ 104 * 6000) :
    340000 + rest < 230 * 4587 := by omega

theorem restricted :
    312500 + 109 * 6000 < 221 * 4437 ∧
    314500 + 113 * 6000 < 230 * 4587 := by decide

-- Numerical contradictions conditional on the cost and budget bounds.
theorem costs :
    492017868 > 221 * ((5377 - 4437)^2 + 1149^2) ∧
    465338400 > 230 * ((5420 - 4587)^2 + 1143^2) := by decide
end MrBase
