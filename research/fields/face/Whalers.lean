import Std

namespace Whalers

-- Counts in the first 6, 8, 12, 13 and 16 of 19 reports.
def tail (i x : Int) : Prop := 55 ≤ 19*x-5*i ∨ 55 ≤ 5*i-19*x

theorem extremes (a b c d e : Int)
    (h : 0 ≤ a ∧ a ≤ b ∧ b ≤ c ∧ c ≤ d ∧ d ≤ e ∧ e ≤ 5)
    (last : 2 ≤ e) :
    (tail 6 a ∨ tail 8 b ∨ tail 12 c ∨ tail 13 d ∨ tail 16 e) ↔
    (b = 5 ∨ c = 0) := by
  unfold tail
  omega

end Whalers
