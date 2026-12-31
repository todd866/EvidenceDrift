import Std

namespace Scope

-- x events inside the subgroup, y outside. All cells are nonnegative.
def Fits (n k e x : Nat) : Prop :=
  ∃ y : Nat, x + y = e ∧ x ≤ k ∧ y + k ≤ n

theorem bounds (n k e x : Nat) :
    Fits n k e x ↔ x ≤ e ∧ x ≤ k ∧ e + k ≤ n + x := by
  unfold Fits
  constructor
  · rintro ⟨y, h⟩
    omega
  · intro h
    exact ⟨e - x, by omega⟩

-- Same published margins, same control allocation, opposite subgroup order.
theorem opposite :
    Fits 39 15 12 4 ∧ Fits 39 15 12 5 ∧ Fits 40 13 14 4 ∧
    4 * 13 < 4 * 15 ∧ 5 * 13 > 4 * 15 := by
  simp only [bounds]
  omega

-- A positive subgroup contrast requires an interaction of at least
-- 7/15 - 6/13 - (5/24 - 8/27) = 1307/14040.
-- Common denominator 14040. Complement counts use separate variables.
theorem minimum (a b c d : Nat) (ha : a + c = 12) (hb : b + d = 14)
    (h : 13*a > 15*b) :
    936*a + 520*d ≥ 1080*b + 585*c + 1307 := by
  by_cases h₂ : a ≥ b + 2
  · omega
  have eq : a = b + 1 := by omega
  have small : b ≤ 6 := by omega
  omega
end Scope
