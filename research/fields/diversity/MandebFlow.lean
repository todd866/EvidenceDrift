namespace MandebFlow

-- A complete return requires the final landing phase plus some allowed
-- waiting time to reach an admissible homeward departure.
def Connect (outward home : Nat → Prop) (limit : Nat) : Prop :=
  ∃ arrival wait, outward arrival ∧ wait ≤ limit ∧ home (arrival + wait)

theorem more_time {outward home : Nat → Prop} {a b : Nat}
    (h : Connect outward home a) (le : a ≤ b) : Connect outward home b := by
  obtain ⟨x, y, hx, hy, hz⟩ := h
  exact ⟨x, y, hx, Nat.le_trans hy le, hz⟩

theorem separate_windows :
    (∃ x : Nat, x % 12 = 1) ∧ (∃ x : Nat, x % 12 = 5) ∧
    ¬ Connect (fun x => x % 12 = 1) (fun x => x % 12 = 5) 3 := by
  refine ⟨⟨1, rfl⟩, ⟨5, rfl⟩, ?_⟩
  rintro ⟨x, y, hx, hy, hz⟩
  omega

end MandebFlow
