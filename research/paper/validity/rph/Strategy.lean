namespace Strategy

-- Counts on disjoint paths in an assigned arm, one binary event per person.
theorem compatible {direct fallback missing : Nat} (total : Nat) :
    (∃ y ≤ missing, total = direct + fallback + y) ↔
      direct + fallback ≤ total ∧ total ≤ direct + fallback + missing := by
  constructor
  · rintro ⟨y, h, e⟩
    omega
  · intro h
    exact ⟨total - (direct + fallback), by omega, by omega⟩

theorem allocation (total : Nat) (h : ∃ y ≤ 6, total = 45 + 11 + y) :
    56 ≤ total ∧ total ≤ 62 ∧ total ≠ 45 ∧ total * 111 < 65 * 109 := by
  obtain ⟨y, hy, he⟩ := h
  omega
end Strategy
