import Std

namespace OfBounds

/-- Per-score feasibility. p and c are baseline counts, f is total followed,
    x is the number followed in the programme arm. -/
theorem cell (p c f x : Nat) :
    (∃ y, x + y = f ∧ x ≤ p ∧ y ≤ c) ↔
    f - c ≤ x ∧ x ≤ min p f := by
  constructor
  · rintro ⟨y, hy⟩
    omega
  · intro h
    exact ⟨f - x, by omega⟩

/-- Sums of integer intervals have no gaps. -/
theorem joinIntervals (a b c d z : Nat) (h : a ≤ b) (k : c ≤ d) :
    (∃ x y, a ≤ x ∧ x ≤ b ∧ c ≤ y ∧ y ≤ d ∧ x + y = z) ↔
    a + c ≤ z ∧ z ≤ b + d := by
  constructor
  · rintro ⟨x, y, hx⟩
    omega
  · intro hz
    exact ⟨max a (z-d), z - max a (z-d), by omega⟩

/-- Conditional on the four bounds computed by the independent score check. -/
def feasible (x : Nat) : Prop :=
  52 ≤ x ∧ x ≤ 96 ∧ ∃ low, 220 ≤ low ∧ low ≤ 359 ∧ x + low = 351

theorem exactRange (x : Nat) : feasible x ↔ 52 ≤ x ∧ x ≤ 96 := by
  unfold feasible
  constructor
  · intro h
    exact ⟨h.1, h.2.1⟩
  · intro h
    exact ⟨h.1, h.2, 351-x, by omega⟩

theorem bothDirections :
    (∃ x, feasible x ∧ 99 * x < 103 * (151 - x)) ∧
    (∃ x, feasible x ∧ 99 * x > 103 * (151 - x)) := by

  exact ⟨⟨52, (exactRange 52).mpr (by decide), by decide⟩,
         ⟨96, (exactRange 96).mpr (by decide), by decide⟩⟩

end OfBounds
