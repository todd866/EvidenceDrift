import Std

namespace PicNeed

-- u: probable disorder without qualifying care. c: all qualifying care.
-- x: probable disorder with care. d: all probable disorder.
def feasible (n u c d : Nat) : Prop :=
  ∃ x y z : Nat, x + y = c ∧ u + x = d ∧ u + x + y + z = n

theorem exactRange (n u c d : Nat) :
    feasible n u c d ↔ u + c ≤ n ∧ u ≤ d ∧ d ≤ u + c := by
  constructor
  · rintro ⟨x, y, z, h₁, h₂, h₃⟩
    omega
  · intro h
    exact ⟨d - u, c - (d - u), n - (u + c), by omega, by omega, by omega⟩

-- A lower unmet-need rate can coexist with a higher disorder rate
-- exactly when the group with lower unmet need has enough treated mass.
theorem reversal (n u v c k : Nat) (hu : u + c ≤ n) (hv : v + k ≤ n)
    (order : u < v) :
    (∃ a b, feasible n u c a ∧ feasible n v k b ∧ b < a) ↔ v - u < c := by
  constructor
  · rintro ⟨a, b, ha, hb, h⟩
    rw [exactRange] at ha hb
    omega
  · intro h
    exact ⟨u + c, v, (exactRange ..).mpr (by omega),
      (exactRange ..).mpr (by omega), by omega⟩
end PicNeed
